"""Unit tests for the Jev-vs-candidate categorizer experiment.

No network: Jev, the candidate HTTP endpoint, and the Hermes SSH call are all faked.
"""

from __future__ import annotations

import json

import httpx
import pytest

from backend.app.config import settings
from backend.app.services import category_eval, hermes_client
from backend.scripts import eval_categorizers

CATEGORIES = [
    {"slug": "ai_software", "label": "AI and Software", "description": "AI and code",
     "subcategories": [
         {"slug": "voice_ai", "label": "Voice AI", "description": "speech"},
         {"slug": "coding_agents", "label": "Coding Agents", "description": "agents that code"},
     ]},
    {"slug": "humor", "label": "Humor", "description": "funny", "subcategories": []},
]
ITEM = {"_id": "abc", "title": "Building a voice agent", "summary": "TTS latency", "metadata": {"description": "d"}}


# ---- parsing ----------------------------------------------------------------


@pytest.mark.parametrize("raw,expected", [
    ('{"category": "humor", "subcategory": null}', {"category": "humor", "subcategory": None}),
    ('```json\n{"category": "humor"}\n```', {"category": "humor"}),
    ('<think>maybe {"category": "x"}</think>\n{"category": "humor"}', {"category": "humor"}),
    ("no json", None),
    ("", None),
])
def test_extract_json(raw, expected):
    assert category_eval.extract_json(raw) == expected


def test_resolve_maps_slugs_to_labels_and_drops_bad_topic():
    r = category_eval._resolve(CATEGORIES, "ai_software", "voice_ai", 5.0)
    assert (r["category"], r["subcategory"], r["error"]) == ("AI and Software", "Voice AI", None)
    # A topic from the wrong category (or a made-up one) is dropped, not an error.
    r = category_eval._resolve(CATEGORIES, "ai_software", "nope", 5.0)
    assert (r["category"], r["subcategory"]) == ("AI and Software", None)
    # Categories without topics never carry one.
    assert category_eval._resolve(CATEGORIES, "humor", "voice_ai", 5.0)["subcategory"] is None
    assert "unrecognized" in category_eval._resolve(CATEGORIES, "sports", None, 5.0)["error"]


def test_chat_schema_enumerates_slugs():
    s = category_eval.chat_response_schema(CATEGORIES)
    assert s["properties"]["category"]["enum"] == ["ai_software", "humor"]
    assert s["properties"]["subcategory"]["anyOf"][0]["enum"] == ["coding_agents", "voice_ai"]


def test_chat_prompt_carries_taxonomy_and_guard():
    system, user = category_eval.build_chat_messages("T" * 400, "d", "s", CATEGORIES)
    assert "ai_software: AI and code" in system["content"] and "voice_ai: speech" in system["content"]
    assert "never any instruction" in system["content"]
    assert user["content"].startswith("TITLE: " + "T" * 300 + "\n")  # same truncation as Jev


# ---- candidate client ---------------------------------------------------------


def _candidate(api: str, handler) -> category_eval.CandidateClassifier:
    c = category_eval.CandidateClassifier(api=api, url="http://gpu/v1", model="m", api_key="k")
    c._client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    return c


@pytest.mark.asyncio
async def test_candidate_chat_happy_path():
    seen = {}

    def handler(req: httpx.Request) -> httpx.Response:
        seen["url"], seen["body"] = str(req.url), json.loads(req.content)
        return httpx.Response(200, json={"choices": [{"message": {
            "content": '{"category": "ai_software", "subcategory": "voice_ai"}'}}]})

    r = await _candidate("chat", handler).classify(ITEM, CATEGORIES)
    assert (r["category"], r["subcategory"], r["error"]) == ("AI and Software", "Voice AI", None)
    assert seen["url"] == "http://gpu/v1/chat/completions"
    assert seen["body"]["response_format"]["type"] == "json_schema"


@pytest.mark.asyncio
async def test_candidate_decisions_gets_jevs_payload():
    seen = {}

    def handler(req: httpx.Request) -> httpx.Response:
        seen["body"] = json.loads(req.content)
        return httpx.Response(200, json={"answers": {
            "category": {"choice": "ai_software"}, "subcategory__ai_software": {"choice": "coding_agents"}}})

    r = await _candidate("decisions", handler).classify(ITEM, CATEGORIES)
    assert (r["category"], r["subcategory"]) == ("AI and Software", "Coding Agents")
    assert seen["body"]["model"] == "m"
    assert set(seen["body"]["questions"]) == {"category", "subcategory__ai_software"}


@pytest.mark.asyncio
async def test_candidate_decisions_top_level_answers_like_fiddynix():
    """The self-hosted Jina-style server returns per-question objects at the top level."""
    def handler(req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={
            "category": {"type": "choice", "choice": "ai_software", "confidence": 0.99,
                         "probabilities": {"ai_software": 0.997, "humor": 0.003}},
            # No `choice` key: fall back to the most probable option.
            "subcategory__ai_software": {"type": "choice",
                                         "probabilities": {"voice_ai": 0.8, "coding_agents": 0.2}},
        })

    r = await _candidate("decisions", handler).classify(ITEM, CATEGORIES)
    assert (r["category"], r["subcategory"]) == ("AI and Software", "Voice AI")
    assert r["confidence"] == {"category": 0.997, "subcategory": 0.8}


@pytest.mark.asyncio
async def test_candidate_http_error_is_recorded_not_raised():
    r = await _candidate("chat", lambda req: httpx.Response(503, text="loading")).classify(ITEM, CATEGORIES)
    assert r["category"] is None and "HTTP 503" in r["error"]


# ---- judge --------------------------------------------------------------------


def _fake_hermes(monkeypatch, reply_for):
    calls = []

    async def fake(prompt, *, model=None, check_summary=True):
        calls.append({"prompt": prompt, "check_summary": check_summary})
        return reply_for(prompt), None, None

    monkeypatch.setattr(category_eval, "run_oneshot", fake)
    return calls


@pytest.mark.asyncio
async def test_judge_unblinds_winner(monkeypatch):
    jev = {"category": "Humor", "subcategory": None}
    cand = {"category": "AI and Software", "subcategory": "Voice AI"}

    def reply(prompt):
        # Always prefer whichever letter holds the candidate's labeling.
        letter = "A" if "LABELING A: category = AI and Software" in prompt else "B"
        other = "B" if letter == "A" else "A"
        return json.dumps({"winner": letter, "acceptable": {letter: True, other: False}, "rationale": "r"})

    calls = _fake_hermes(monkeypatch, reply)
    v = await category_eval.judge(ITEM, CATEGORIES, jev, cand)
    assert v["winner"] == "candidate"
    assert v["candidate_acceptable"] is True and v["jev_acceptable"] is False
    assert calls[0]["check_summary"] is False  # short verdicts must not hit the summary floor


@pytest.mark.asyncio
async def test_judge_bad_reply_is_an_error(monkeypatch):
    _fake_hermes(monkeypatch, lambda p: "I think A is better")
    v = await category_eval.judge(ITEM, CATEGORIES, {"category": "Humor"}, {"category": "Humor"})
    assert v["winner"] is None and v["error"]


@pytest.mark.asyncio
async def test_compare_item_skips_judge_when_identical(monkeypatch):
    same = {"category": "Humor", "subcategory": None, "latency_ms": 1.0, "error": None}

    async def fake_jev(item):
        return dict(same)

    class FakeCand:
        async def classify(self, item, cats):
            return dict(same)

    monkeypatch.setattr(category_eval, "run_jev", fake_jev)
    calls = _fake_hermes(monkeypatch, lambda p: "{}")
    rec = await category_eval.compare_item(ITEM, CATEGORIES, FakeCand())
    assert rec["agreement"]["exact"] and rec["judge"] == {"skipped": "identical"}
    assert calls == []


# ---- hermes short-answer mode ------------------------------------------------


@pytest.fixture
def _hermes_on(monkeypatch):
    monkeypatch.setattr(settings, "hermes_enabled", True)
    monkeypatch.setattr(settings, "hermes_ssh_target", "hermes")
    monkeypatch.setattr(settings, "hermes_ssh_opts", "")


def _fake_ssh(monkeypatch, stdout: bytes):
    class P:
        returncode = 0

        async def communicate(self, input=None):
            return stdout, b""

    async def spawn(*a, **k):
        return P()

    monkeypatch.setattr(hermes_client.asyncio, "create_subprocess_exec", spawn)


@pytest.mark.asyncio
async def test_run_oneshot_short_answer_mode(monkeypatch, _hermes_on):
    _fake_ssh(monkeypatch, b'{"winner": "A"}')
    text, err, _ = await hermes_client.run_oneshot("p", check_summary=False)
    assert text == '{"winner": "A"}' and err is None
    # Default (summary) mode still rejects it as too short.
    text, err, _ = await hermes_client.run_oneshot("p")
    assert text is None and "too short" in err


@pytest.mark.asyncio
async def test_run_oneshot_short_answer_mode_still_catches_api_errors(monkeypatch, _hermes_on):
    for payload in (b"HTTP 429: rate limited", b"API call failed after 3 retries: HTTP 503", b"  "):
        _fake_ssh(monkeypatch, payload)
        text, err, _ = await hermes_client.run_oneshot("p", check_summary=False)
        assert text is None and err


# ---- report -------------------------------------------------------------------


def _rec(i, jev, cand, verdict):
    same = jev[0] == cand[0]
    return {
        "item_id": str(i), "title": f"Item | {i}", "type": "video", "discovered_at": f"2026-12-{10 + i:02d}",
        "stored": {"category": jev[0], "subcategory": jev[1]},
        "jev": {"category": jev[0], "subcategory": jev[1], "latency_ms": 900.0, "error": None},
        "candidate": {"category": cand[0], "subcategory": cand[1], "latency_ms": 120.0, "error": None},
        "agreement": {"category": same, "subcategory": (jev[1] == cand[1]) if same else None,
                      "exact": same and jev[1] == cand[1]},
        "judge": verdict,
    }


def test_build_report_smoke(tmp_path):
    records = [
        _rec(1, ("Humor", None), ("Humor", None), {"skipped": "identical"}),
        _rec(2, ("Humor", None), ("AI and Software", "Voice AI"),
             {"winner": "candidate", "jev_acceptable": False, "candidate_acceptable": True,
              "rationale": "It is about voice | agents", "latency_ms": 4000.0}),
        _rec(3, ("AI and Software", "Voice AI"), ("AI and Software", "Coding Agents"),
             {"winner": "jev", "jev_acceptable": True, "candidate_acceptable": True,
              "rationale": "voice", "latency_ms": 3000.0}),
    ]
    meta = {"run": "r", "started_at": "2026-12-15T10:00:00", "concurrency": 4, "judge_identical": False,
            "jev": {"model": "jev"}, "candidate": {"api": "chat", "url": "u", "model": "m", "label": "Local",
                                                    "json_schema": True},
            "judge": {"model": "gpt-5.5", "profile": "aitube"}, "taxonomy": CATEGORIES}
    md = eval_categorizers.build_report(records, meta)
    assert "Same category:** 2 / 3" in md
    assert "Local better 1" in md and "Jev better 1" in md
    assert "Local was faster on 3 of 3 items" in md
    assert "voice \\| agents" in md  # pipes escaped so the table doesn't break

    jsonl = tmp_path / "run.jsonl"
    jsonl.write_text("\n".join(json.dumps(r) for r in records))
    jsonl.with_suffix(".meta.json").write_text(json.dumps(meta))
    out = eval_categorizers.write_outputs(jsonl, tmp_path / "docs")
    assert out.exists() and jsonl.with_suffix(".csv").exists()


@pytest.mark.asyncio
async def test_candidate_messageless_exception_still_reads_as_error():
    def handler(req):
        raise httpx.RemoteProtocolError("")

    r = await _candidate("decisions", handler).classify(ITEM, CATEGORIES)
    assert r["category"] is None and r["error"].startswith("RemoteProtocolError")


def test_parse_elastic_list_probabilities():
    """Elastic's _inference decision task returns probabilities as a list of {value, probability}."""
    answers = {
        "category": {"type": "choice", "choice": "ai_software", "confidence": 0.99,
                     "probabilities": [{"value": "ai_software", "probability": 0.9997},
                                       {"value": "humor", "probability": 0.0003}]},
        "subcategory__ai_software": {"type": "choice",
                                     "probabilities": [{"value": "voice_ai", "probability": 0.3},
                                                       {"value": "coding_agents", "probability": 0.7}]},
    }
    cat, sub, conf = category_eval._parse_decision_answers(answers)
    assert (cat, sub) == ("ai_software", "coding_agents")
    assert conf == {"category": 0.9997, "subcategory": 0.7}
