"""Offline experiment: Jev vs a candidate categorizer, judged by Hermes.

Takes the N most recently discovered items that Jev has already categorized, re-runs Jev
live and runs the candidate on the same text and taxonomy, has Hermes judge every
disagreement, and writes:

  evals/categorizers/<run>.jsonl       one record per item (appended as it goes, resumable)
  evals/categorizers/<run>.meta.json   models, endpoints, taxonomy snapshot, settings
  evals/categorizers/<run>.csv         flat per-item table
  docs/experiments/<run>.md            the report: agreement, judge verdicts, per-category
                                       breakdown, confusion matrix, latency, every item

Nothing here touches the ingest path; production categorization stays on Jev.

Usage:
    # candidate on an OpenAI-compatible server (vLLM / llama.cpp / Ollama):
    uv run python -m backend.scripts.eval_categorizers --n 1000 \\
        --candidate-api chat --candidate-url http://fiddynix:8000/v1 --candidate-model <model>
    # candidate on a Jev-style decisions endpoint:
    uv run python -m backend.scripts.eval_categorizers --candidate-api decisions \\
        --candidate-url http://fiddynix:8000/decisions --candidate-model <model>
    # resume an interrupted run (skips items already in the JSONL):
    uv run python -m backend.scripts.eval_categorizers --resume evals/categorizers/<run>.jsonl ...
    # rebuild the report from an existing run without calling any model:
    uv run python -m backend.scripts.eval_categorizers --report-only evals/categorizers/<run>.jsonl

CANDIDATE_CLASSIFIER_{API,URL,MODEL,API_KEY} in .env are the defaults for the flags.
Hermes must be enabled (HERMES_ENABLED=true) for judging.
"""

import argparse
import asyncio
import csv
import json
import logging
import re
import statistics
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from backend.app.config import settings
from backend.app.services import content_classifier
from backend.app.services.category_eval import CandidateClassifier, compare_item
from backend.app.services.elasticsearch import CONTENT_ITEMS_INDEX, close_es_client, get_es_client

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
for noisy in ("httpx", "elastic_transport.transport"):
    logging.getLogger(noisy).setLevel(logging.WARNING)
logger = logging.getLogger("eval_categorizers")

_SOURCE_FIELDS = ["title", "summary", "metadata.description", "category", "subcategory", "type", "discovered_at"]


# ---- sampling + run ---------------------------------------------------------


async def sample_items(n: int) -> list[dict[str, Any]]:
    """The n most recently discovered items that already carry a Jev category."""
    es = get_es_client()
    resp = await es.search(
        index=CONTENT_ITEMS_INDEX,
        query={"exists": {"field": "category"}},
        sort=[{"discovered_at": {"order": "desc"}}],
        source=_SOURCE_FIELDS,
        size=n,
    )
    return [{**h["_source"], "_id": h["_id"]} for h in resp["hits"]["hits"]]


async def items_by_id(ids: list[str]) -> list[dict[str, Any]]:
    """Exactly these items (e.g. an earlier run's), in the given order, for runs that must
    compare on identical items. Items deleted since are skipped."""
    es = get_es_client()
    found: dict[str, dict[str, Any]] = {}
    for i in range(0, len(ids), 500):
        resp = await es.mget(index=CONTENT_ITEMS_INDEX, ids=ids[i:i + 500], source=_SOURCE_FIELDS)
        found.update({d["_id"]: {**d["_source"], "_id": d["_id"]} for d in resp["docs"] if d.get("found")})
    return [found[i] for i in ids if i in found]


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


async def run(args: argparse.Namespace, out: Path) -> None:
    if not settings.hermes_enabled:
        raise SystemExit("HERMES_ENABLED is false: the judge can't run. Set HERMES_ENABLED=true.")
    if not settings.openrouter_api_key:
        raise SystemExit("OPENROUTER_API_KEY is not set: Jev can't run.")

    candidate = CandidateClassifier(
        api=args.candidate_api, url=args.candidate_url, model=args.candidate_model,
        api_key=args.candidate_api_key, use_schema=not args.no_schema, max_tokens=args.max_tokens,
    )
    try:
        categories = await content_classifier.get_categories(force_refresh=True)
        if args.items_from:
            ids = [r["item_id"] for r in _read_jsonl(Path(args.items_from))]
            items = await items_by_id(ids)
            logger.info("Loaded %d of %d items from %s", len(items), len(ids), args.items_from)
        else:
            items = await sample_items(args.n)
            logger.info("Sampled %d categorized items (requested %d)", len(items), args.n)
        if not items:
            return

        # Fail fast on a dead/misconfigured candidate rather than recording 1,000 errors.
        probe = await candidate.classify(items[0], categories)
        if probe["error"]:
            raise SystemExit(f"Candidate pre-flight failed: {probe['error']}")
        logger.info("Candidate pre-flight OK: %s / %s (%.0f ms)",
                    probe["category"], probe["subcategory"], probe["latency_ms"])

        done = {r["item_id"] for r in _read_jsonl(out)}
        todo = [it for it in items if it["_id"] not in done]
        if done:
            logger.info("Resuming: %d already done, %d to go", len(done), len(todo))

        out.parent.mkdir(parents=True, exist_ok=True)
        meta_path = out.with_suffix(".meta.json")
        if not meta_path.exists():
            meta_path.write_text(json.dumps({
                "run": out.stem,
                "started_at": datetime.now(timezone.utc).isoformat(),
                "requested_n": args.n,
                "items_from": args.items_from,
                "concurrency": args.concurrency,
                "judge_identical": args.judge_identical,
                "jev": {"model": settings.jev_model, "timeout_s": settings.jev_timeout_seconds},
                "candidate": {**candidate.describe(), "label": args.label or candidate.model,
                              "endpoint_label": args.endpoint_label},
                "judge": {"engine": "hermes -z", "profile": settings.hermes_profile,
                          "model": args.judge_model or "profile default"},
                "taxonomy": categories,
            }, indent=2))

        sem = asyncio.Semaphore(args.concurrency)
        lock = asyncio.Lock()
        progress = Counter()

        with out.open("a") as f:
            async def one(item: dict[str, Any]) -> None:
                async with sem:
                    try:
                        rec = await compare_item(item, categories, candidate,
                                                 judge_identical=args.judge_identical,
                                                 judge_model=args.judge_model)
                    except Exception as e:
                        logger.warning("Item %s crashed: %s", item["_id"], e)
                        return
                async with lock:
                    f.write(json.dumps(rec) + "\n")
                    f.flush()
                    progress["done"] += 1
                    j = rec["judge"]
                    outcome = j.get("skipped") or j.get("winner") or "judge-error"
                    progress[outcome] += 1
                    if progress["done"] % 25 == 0 or progress["done"] == len(todo):
                        logger.info("%d/%d  %s", progress["done"], len(todo),
                                    "  ".join(f"{k}={v}" for k, v in progress.items() if k != "done"))

            await asyncio.gather(*[one(it) for it in todo])
    finally:
        await candidate.aclose()
        await close_es_client()


# ---- report -----------------------------------------------------------------


def _pct(num: int, den: int) -> str:
    return f"{100 * num / den:.1f}%" if den else "n/a"


def _quantile(vals: list[float], q: float) -> float:
    s = sorted(vals)
    return s[min(len(s) - 1, int(q * len(s)))] if s else 0.0


def _latency_row(name: str, vals: list[float]) -> str:
    if not vals:
        return f"| {name} | 0 | – | – | – | – | – |"
    return (f"| {name} | {len(vals)} | {statistics.mean(vals):,.0f} | {_quantile(vals, .5):,.0f} | "
            f"{_quantile(vals, .9):,.0f} | {_quantile(vals, .99):,.0f} | {max(vals):,.0f} |")


def _cell(v: Any) -> str:
    s = "–" if v is None or v == "" else str(v)
    return re.sub(r"\s+", " ", s).replace("|", "\\|")


def _labeling(r: dict[str, Any]) -> str:
    if r.get("error"):
        return f"error: {r['error'][:60]}"
    return r["category"] + (f" / {r['subcategory']}" if r.get("subcategory") else "")


def _verdict(j: dict[str, Any]) -> str:
    if j.get("skipped") == "identical":
        return "same"
    if j.get("skipped"):
        return j["skipped"]
    return j.get("winner") or "judge error"


def _abbreviations(labels: list[str]) -> dict[str, str]:
    """Initials (\"AI and Software\" -> AAS); on a clash, the first word's first three letters."""
    initials = {c: "".join(w[0] for w in re.findall(r"[A-Za-z]+", c)).upper() for c in labels}
    clashes = {a for a in initials.values() if list(initials.values()).count(a) > 1}
    return {c: (re.findall(r"[A-Za-z]+", c)[0][:3].title() if a in clashes else a) for c, a in initials.items()}


def build_report(records: list[dict[str, Any]], meta: dict[str, Any]) -> str:
    cand_name = meta["candidate"]["label"]
    cat_order = [c["label"] for c in meta["taxonomy"]]
    n = len(records)
    ok = [r for r in records if r["agreement"] is not None]
    same_cat = [r for r in ok if r["agreement"]["category"]]
    exact = [r for r in ok if r["agreement"]["exact"]]
    judged = [r for r in records if not r["judge"].get("skipped")]
    judged_ok = [r for r in judged if r["judge"].get("winner")]
    # Win/loss only means something where the labelings differ; with --judge-identical
    # the identical items are judged too (for the acceptability numbers) but not tallied.
    decided = [r for r in judged_ok if not r["agreement"]["exact"]]
    wins = Counter(r["judge"]["winner"] for r in decided)
    cat_judged = [r for r in decided if not r["agreement"]["category"]]
    cat_wins = Counter(r["judge"]["winner"] for r in cat_judged)
    topic_judged = [r for r in decided if r["agreement"]["category"]]
    topic_wins = Counter(r["judge"]["winner"] for r in topic_judged)
    at_least_as_good = len(exact) + wins["candidate"] + wins["tie"]

    L: list[str] = []
    L.append(f"# Categorizer experiment: Jev vs {cand_name}\n")
    L.append(f"Run `{meta['run']}`, started {meta['started_at'][:16].replace('T', ' ')} UTC. "
             f"Offline only: AI Tube's ingest path still categorizes with Jev.\n")

    L.append("## Setup\n")
    L.append("| | |\n|---|---|")
    L.append(f"| Items | {n} " + (f"items from the earlier run `{Path(meta['items_from']).stem}`, so both runs cover identical items |"
                                  if meta.get("items_from") else "most recently discovered items Jev had already categorized |"))
    L.append(f"| Jev | `{meta['jev']['model']}` via OpenRouter decisions API, re-run live through production `classify_content` |")
    c = meta["candidate"]
    where = c.get("endpoint_label") or f"`{c['url']}`"
    L.append(f"| Candidate | `{c['model']}` via {c['api']} API at {where}"
             + (" (JSON-schema constrained)" if c['api'] == "chat" and c.get("json_schema") else "") + " |")
    L.append(f"| Judge | Hermes `{meta['judge']['model']}`, profile `{meta['judge']['profile']}`, blind, A/B order randomized per item |")
    L.append(f"| Judged | {'every item' if meta['judge_identical'] else 'only items where the two labelings differ'} |")
    L.append(f"| Concurrency | {meta['concurrency']} items in flight (latencies are under that load) |")
    L.append(f"| Taxonomy | {len(cat_order)} categories, "
             f"{sum(len(c.get('subcategories') or []) for c in meta['taxonomy'])} topics |\n")
    for note in meta.get("notes") or []:
        L.append(f"> {note}\n")

    L.append("## Headline\n")
    L.append(f"- **Both models answered** on {len(ok)} of {n} items "
             f"(Jev failed {sum(1 for r in records if r['jev']['error'])}, "
             f"{cand_name} failed {sum(1 for r in records if r['candidate']['error'])}).")
    L.append(f"- **Same category:** {len(same_cat)} / {len(ok)} ({_pct(len(same_cat), len(ok))}). "
             f"**Same category and topic:** {len(exact)} ({_pct(len(exact), len(ok))}).")
    L.append(f"- **Judge on the {len(decided)} disagreements it ruled on:** "
             f"{cand_name} better {wins['candidate']} ({_pct(wins['candidate'], len(decided))}), "
             f"Jev better {wins['jev']} ({_pct(wins['jev'], len(decided))}), "
             f"tie {wins['tie']} ({_pct(wins['tie'], len(decided))}).")
    L.append(f"  - Different category: {cand_name} {cat_wins['candidate']}, Jev {cat_wins['jev']}, tie {cat_wins['tie']} "
             f"(of {len(cat_judged)}).")
    L.append(f"  - Same category, different topic: {cand_name} {topic_wins['candidate']}, Jev {topic_wins['jev']}, "
             f"tie {topic_wins['tie']} (of {len(topic_judged)}).")
    L.append(f"- **{cand_name} at least as good as Jev** (identical, judged better, or tie): "
             f"{at_least_as_good} / {len(exact) + len(decided)} ({_pct(at_least_as_good, len(exact) + len(decided))}).")
    for label, pool in (("disputed items", decided),
                        ("every judged item", judged_ok if meta["judge_identical"] else [])):
        if not pool:
            continue
        acc_j = [r["judge"]["jev_acceptable"] for r in pool if r["judge"].get("jev_acceptable") is not None]
        acc_c = [r["judge"]["candidate_acceptable"] for r in pool
                 if r["judge"].get("candidate_acceptable") is not None]
        L.append(f"- **Judged acceptable** on {label} ({len(pool)}): Jev {_pct(sum(acc_j), len(acc_j))}, "
                 f"{cand_name} {_pct(sum(acc_c), len(acc_c))}.")
    judge_err = [r for r in judged if not r["judge"].get("winner")]
    if judge_err:
        L.append(f"- Judge failed or gave no verdict on {len(judge_err)} item(s); they're excluded above.")
    L.append("")

    L.append("## Latency (ms)\n")
    L.append("| | n | mean | p50 | p90 | p99 | max |\n|---|---|---|---|---|---|---|")
    jl = [r["jev"]["latency_ms"] for r in records if not r["jev"]["error"]]
    cl = [r["candidate"]["latency_ms"] for r in records if not r["candidate"]["error"]]
    hl = [r["judge"]["latency_ms"] for r in judged if r["judge"].get("latency_ms") is not None]
    L.append(_latency_row("Jev", jl))
    L.append(_latency_row(cand_name, cl))
    L.append(_latency_row("Hermes judge", hl))
    diffs = [r["candidate"]["latency_ms"] - r["jev"]["latency_ms"] for r in ok]
    if diffs:
        faster = sum(1 for d in diffs if d < 0)
        L.append(f"\nPer item, {cand_name} minus Jev: median {statistics.median(diffs):+,.0f} ms; "
                 f"{cand_name} was faster on {faster} of {len(diffs)} items ({_pct(faster, len(diffs))}).\n")

    L.append("## By Jev's category\n")
    L.append(f"| Jev category | items | same category | same cat + topic | {cand_name} better | Jev better | tie |")
    L.append("|---|---|---|---|---|---|---|")
    by_cat: dict[str, list] = defaultdict(list)
    for r in ok:
        by_cat[r["jev"]["category"]].append(r)
    for cat in cat_order + sorted(set(by_cat) - set(cat_order)):
        rs = by_cat.get(cat, [])
        if not rs:
            continue
        w = Counter(r["judge"]["winner"] for r in rs
                    if r["judge"].get("winner") and not r["agreement"]["exact"])
        L.append(f"| {cat} | {len(rs)} | {_pct(sum(r['agreement']['category'] for r in rs), len(rs))} | "
                 f"{_pct(sum(r['agreement']['exact'] for r in rs), len(rs))} | "
                 f"{w['candidate']} | {w['jev']} | {w['tie']} |")
    L.append("")

    L.append(f"## Confusion matrix\n\nRows: Jev's category. Columns: {cand_name}'s category.\n")
    cols = [c for c in cat_order if any(r["candidate"]["category"] == c for r in ok)]
    cols += sorted({r["candidate"]["category"] for r in ok} - set(cols))
    abbrev = _abbreviations(cols)
    L.append("| Jev \\ cand | " + " | ".join(f"{abbrev[c]}" for c in cols) + " |")
    L.append("|---|" + "---|" * len(cols))
    for row in [c for c in cat_order if c in by_cat] + sorted(set(by_cat) - set(cat_order)):
        counts = Counter(r["candidate"]["category"] for r in by_cat[row])
        L.append(f"| {row} | " + " | ".join(
            (f"**{counts[c]}**" if c == row else str(counts[c] or "·")) for c in cols) + " |")
    L.append("\n" + ", ".join(f"{abbrev[c]} = {c}" for c in cols) + "\n")

    topic_rows = [r for r in same_cat if r["agreement"]["subcategory"] is not None
                  and (r["jev"]["subcategory"] or r["candidate"]["subcategory"])]
    if topic_rows:
        L.append("## Topics\n")
        agree = sum(r["agreement"]["subcategory"] for r in topic_rows)
        L.append(f"Where both picked a category that has topics ({len(topic_rows)} items), they chose the "
                 f"same topic {agree} times ({_pct(agree, len(topic_rows))}).\n")
        pairs = Counter((r["jev"]["subcategory"] or "none", r["candidate"]["subcategory"] or "none")
                        for r in topic_rows if not r["agreement"]["subcategory"])
        if pairs:
            L.append(f"Most common topic disagreements:\n\n| Jev topic | {cand_name} topic | items |\n|---|---|---|")
            for (a, b), k in pairs.most_common(15):
                L.append(f"| {a} | {b} | {k} |")
            L.append("")

    conf_rows = [r for r in ok if (r["candidate"].get("confidence") or {}).get("category") is not None]
    if conf_rows:
        L.append(f"## {cand_name} confidence\n")
        L.append("Its probability for the category it chose. If wins against Jev concentrate in the high "
                 "buckets, the confidence could be used to choose between the two models per item.\n")
        L.append(f"| Confidence | items | same category as Jev | {cand_name} better | Jev better | tie |")
        L.append("|---|---|---|---|---|---|")
        for lo, hi in ((0.95, 1.01), (0.8, 0.95), (0.5, 0.8), (0.0, 0.5)):
            rs = [r for r in conf_rows if lo <= r["candidate"]["confidence"]["category"] < hi]
            if not rs:
                continue
            w = Counter(r["judge"]["winner"] for r in rs
                        if r["judge"].get("winner") and not r["agreement"]["exact"])
            L.append(f"| {lo:.2f}–{min(hi, 1):.2f} | {len(rs)} | "
                     f"{_pct(sum(r['agreement']['category'] for r in rs), len(rs))} | "
                     f"{w['candidate']} | {w['jev']} | {w['tie']} |")
        L.append("")

    stored = [r for r in records if not r["jev"]["error"] and r["stored"].get("category")]
    if stored:
        same = sum(1 for r in stored if r["stored"]["category"] == r["jev"]["category"])
        L.append("## Jev stability\n")
        L.append(f"Jev's live answer matched the category already stored on the item {same} / {len(stored)} times "
                 f"({_pct(same, len(stored))}). Differences come from Jev not being fully deterministic or from "
                 f"taxonomy edits since the item was first categorized.\n")

    fails = [(who, r[who]["error"]) for r in records for who in ("jev", "candidate") if r[who]["error"]]
    if fails or judge_err:
        L.append("## Failures\n")
        for (who, err), k in Counter((w, e[:120]) for w, e in fails).most_common(10):
            L.append(f"- {who}: {k}× `{_cell(err)}`")
        for r in judge_err[:10]:
            L.append(f"- judge: `{_cell(r['judge'].get('error'))[:160]}` ({_cell(r['title'][:60])})")
        L.append("")

    L.append("## Disagreements\n")
    L.append(f"| # | Title | Jev | {cand_name} | Verdict | Judge's rationale |\n|---|---|---|---|---|---|")
    for i, r in enumerate([r for r in records if r["judge"].get("skipped") != "identical"], 1):
        L.append(f"| {i} | {_cell(r['title'][:90])} | {_cell(_labeling(r['jev']))} | "
                 f"{_cell(_labeling(r['candidate']))} | {_verdict(r['judge'])} | {_cell(r['judge'].get('rationale'))} |")
    L.append("")

    L.append("## Every item\n")
    L.append(f"<details><summary>All {n} items (Jev and {cand_name} labelings, verdict, latency)</summary>\n")
    L.append(f"| # | Title | Type | Jev | {cand_name} | Verdict | Jev ms | {cand_name} ms |")
    L.append("|---|---|---|---|---|---|---|---|")
    for i, r in enumerate(records, 1):
        L.append(f"| {i} | {_cell(r['title'][:90])} | {_cell(r.get('type'))} | {_cell(_labeling(r['jev']))} | "
                 f"{_cell(_labeling(r['candidate']))} | {_verdict(r['judge'])} | "
                 f"{r['jev']['latency_ms']:,.0f} | {r['candidate']['latency_ms']:,.0f} |")
    L.append("\n</details>\n")
    return "\n".join(L)


def write_csv(records: list[dict[str, Any]], path: Path) -> None:
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item_id", "title", "type", "discovered_at", "stored_category", "stored_subcategory",
                    "jev_category", "jev_subcategory", "jev_ms", "jev_error",
                    "cand_category", "cand_subcategory", "cand_ms", "cand_error",
                    "same_category", "same_exact", "verdict", "jev_acceptable", "cand_acceptable",
                    "judge_ms", "rationale"])
        for r in records:
            a, j = r["agreement"] or {}, r["judge"]
            w.writerow([r["item_id"], r["title"], r.get("type"), r.get("discovered_at"),
                        r["stored"].get("category"), r["stored"].get("subcategory"),
                        r["jev"]["category"], r["jev"]["subcategory"], r["jev"]["latency_ms"], r["jev"]["error"],
                        r["candidate"]["category"], r["candidate"]["subcategory"], r["candidate"]["latency_ms"],
                        r["candidate"]["error"], a.get("category"), a.get("exact"), _verdict(j),
                        j.get("jev_acceptable"), j.get("candidate_acceptable"), j.get("latency_ms"),
                        j.get("rationale")])


def write_outputs(jsonl: Path, report_dir: Path) -> Path:
    records = _read_jsonl(jsonl)
    meta = json.loads(jsonl.with_suffix(".meta.json").read_text())
    # Report in recency order regardless of completion order.
    records.sort(key=lambda r: r.get("discovered_at") or "", reverse=True)
    write_csv(records, jsonl.with_suffix(".csv"))
    report_dir.mkdir(parents=True, exist_ok=True)
    md = report_dir / f"{jsonl.stem}.md"
    md.write_text(build_report(records, meta))
    return md


def main() -> None:
    ap = argparse.ArgumentParser(description="Jev vs candidate categorizer, judged by Hermes")
    ap.add_argument("--n", type=int, default=1000, help="most recent categorized items to evaluate")
    ap.add_argument("--concurrency", type=int, default=4, help="items in flight at once")
    ap.add_argument("--candidate-api", choices=["chat", "decisions", "elastic"], default=None,
                    help="elastic: an _inference decision endpoint on AI Tube's own cluster")
    ap.add_argument("--candidate-url", default=None,
                    help="chat: base URL ending in /v1; decisions: full endpoint URL; "
                         "elastic: inference id (default .jina-decision-v1_decision)")
    ap.add_argument("--candidate-model", default=None)
    ap.add_argument("--candidate-api-key", default=None)
    ap.add_argument("--label", default=None, help="name for the candidate in the report (default: model)")
    ap.add_argument("--endpoint-label", default=None,
                    help="how the report names the candidate's endpoint instead of its URL (e.g. 'local RTX 5090')")
    ap.add_argument("--no-schema", action="store_true", help="chat API: don't send a JSON-schema response_format")
    ap.add_argument("--max-tokens", type=int, default=1024, help="chat API: room for reasoning models to think")
    ap.add_argument("--judge-model", default="",
                    help="Hermes -m for the judge; default '' = the aitube profile's own model")
    ap.add_argument("--judge-identical", action="store_true", help="also judge items where both agree exactly")
    ap.add_argument("--items-from", default=None,
                    help="JSONL of an earlier run: evaluate exactly its items (overrides --n)")
    ap.add_argument("--resume", default=None, help="JSONL of an interrupted run to continue")
    ap.add_argument("--report-only", default=None, help="JSONL of a finished run: rebuild the report only")
    ap.add_argument("--report-dir", default="docs/experiments")
    args = ap.parse_args()

    if args.report_only:
        jsonl = Path(args.report_only)
    else:
        jsonl = Path(args.resume) if args.resume else (
            Path("evals/categorizers")
            / f"jev-vs-{re.sub(r'[^A-Za-z0-9.-]+', '-', args.label or args.candidate_model or settings.candidate_classifier_model or 'candidate')}"
              f"-{datetime.now(timezone.utc):%Y%m%dT%H%M}.jsonl"
        )
        asyncio.run(run(args, jsonl))
    md = write_outputs(jsonl, Path(args.report_dir))
    logger.info("Report: %s   (records: %s, csv: %s)", md, jsonl, jsonl.with_suffix(".csv"))


if __name__ == "__main__":
    main()
