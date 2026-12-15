"""Production categorization engine: Jina Decision on Elastic EIS, with Jev as fallback.

No network: the ES client and OpenRouter are faked.
"""

from __future__ import annotations

import json

import httpx
import pytest

from backend.app.config import settings
from backend.app.services import content_classifier

TAXONOMY = [
    {"slug": "ai_software", "label": "AI and Software", "description": "AI",
     "subcategories": [{"slug": "voice_ai", "label": "Voice AI", "description": "speech"},
                       {"slug": "coding_agents", "label": "Coding Agents", "description": "code"}]},
    {"slug": "tabletop_rpg", "label": "Tabletop RPG", "description": "RPGs", "subcategories": []},
]


class _FakeResp:
    def __init__(self, body):
        self.body = body


class _FakeES:
    def __init__(self, body=None, exc=None):
        self._body, self._exc, self.calls = body, exc, []

    def options(self, **kw):
        return self

    async def perform_request(self, method, path, headers=None, body=None):
        self.calls.append((method, path, body))
        if self._exc:
            raise self._exc
        return _FakeResp(self._body)


@pytest.fixture
def setup(monkeypatch):
    async def fake_categories(force_refresh: bool = False):
        return TAXONOMY

    monkeypatch.setattr(content_classifier, "get_categories", fake_categories)
    monkeypatch.setattr(settings, "category_engine", "eis")
    monkeypatch.setattr(settings, "openrouter_api_key", "test-key")

    jev_calls = []

    def install(es: _FakeES, jev_answers: dict | None = None):
        monkeypatch.setattr(content_classifier, "get_es_client", lambda: es)

        def handler(req: httpx.Request) -> httpx.Response:
            jev_calls.append(json.loads(req.content))
            if jev_answers is None:
                return httpx.Response(503, text="down")
            return httpx.Response(200, json={"answers": jev_answers})

        real = httpx.AsyncClient
        monkeypatch.setattr(content_classifier.httpx, "AsyncClient",
                            lambda **kw: real(transport=httpx.MockTransport(handler), **kw))
        return jev_calls

    return install


EIS_BODY = {"decision": {"answers": {
    "category": {"type": "choice", "choice": "ai_software", "confidence": 0.99,
                 "probabilities": [{"value": "ai_software", "probability": 0.99}]},
    "subcategory__ai_software": {"type": "choice", "choice": "voice_ai",
                                 "probabilities": [{"value": "voice_ai", "probability": 0.9}]},
}}}


@pytest.mark.asyncio
async def test_eis_is_the_default_engine(setup):
    es = _FakeES(EIS_BODY)
    jev_calls = setup(es)
    fields, error = await content_classifier.classify_content("Voice agents in prod")
    assert error is None
    assert fields == {"category": "AI and Software", "subcategory": "Voice AI", "category_engine": "eis"}
    assert jev_calls == []
    method, path, body = es.calls[0]
    assert path == "/_inference/decision/.jina-decision-v1_decision"
    # Same questions as Jev, translated to Elastic's request shape.
    assert json.loads(body["input"])["title"] == "Voice agents in prod"
    q = body["task_settings"]["questions"]
    assert set(q) == {"category", "subcategory__ai_software"}
    assert set(q["category"]["choices"]) == {"ai_software", "tabletop_rpg"}
    assert "criteria" not in q["category"]


@pytest.mark.asyncio
async def test_eis_failure_falls_back_to_jev(setup):
    jev_calls = setup(_FakeES(exc=RuntimeError("503 from EIS")),
                      jev_answers={"category": {"choice": "tabletop_rpg"}})
    fields, error = await content_classifier.classify_content("Critical Role ep 12")
    assert error is None
    assert fields == {"category": "Tabletop RPG", "subcategory": None, "category_engine": "jev"}
    assert len(jev_calls) == 1


@pytest.mark.asyncio
async def test_eis_empty_answer_falls_back_to_jev(setup):
    setup(_FakeES({"decision": {"answers": {}}}), jev_answers={"category": {"choice": "tabletop_rpg"}})
    fields, _ = await content_classifier.classify_content("Critical Role ep 12")
    assert fields["category_engine"] == "jev"


@pytest.mark.asyncio
async def test_both_engines_failing_returns_both_errors(setup):
    setup(_FakeES(exc=RuntimeError("eis down")), jev_answers=None)
    fields, error = await content_classifier.classify_content("Anything")
    assert fields is None
    assert "eis" in error and "fallback jev" in error


@pytest.mark.asyncio
async def test_explicit_jev_engine_skips_eis(setup):
    es = _FakeES(EIS_BODY)
    setup(es, jev_answers={"category": {"choice": "tabletop_rpg"}})
    fields, _ = await content_classifier.classify_content("x", engine="jev")
    assert fields["category_engine"] == "jev" and es.calls == []


@pytest.mark.asyncio
async def test_unknown_engine_is_an_error(setup):
    setup(_FakeES(EIS_BODY))
    fields, error = await content_classifier.classify_content("x", engine="gpt")
    assert fields is None and "unknown category engine" in error
