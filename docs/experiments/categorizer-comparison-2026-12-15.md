# Categorizer comparison: Jev vs Jina Decision v1 (three deployments)

2026-12-15. Offline experiment; AI Tube's ingest path still categorizes with Jev (`~typesafe/jev-latest`
on OpenRouter). Every model answered the same category and topic questions (the live taxonomy: 10
categories, 16 AI and Software topics) on the **same 1,000 items**, the most recently discovered items Jev
had already categorized. In each run Jev was re-run live, and a Hermes judge (the `aitube` profile's default
model) ruled on every disagreement with Jev, blind and A/B-randomized.

Full reports, with every item, the judge's rationale on each disagreement, per-category breakdowns and
confusion matrices:

- [Jina Decision v1, local 5090](jev-vs-Jina-decision-v1-local-5090--20261215T2142.md)
- [Jina Decision v1, Elastic EIS](jev-vs-Jina-decision-v1-Elastic-EIS--20261215T2112.md)
- [Jina Decision v1, Jina API](jev-vs-Jina-decision-v1-Jina-API--20261215T2123.md)
- [Jina Decision v1, local 5090 before the server fix](jev-vs-Jina-decision-v1-local-5090-before-fix--20261215T2043.md) (superseded)

## Contenders

| | Where | Weights |
|---|---|---|
| Jev | OpenRouter decisions API | TypeSafe, closed |
| local 5090 | Self-hosted on a local RTX 5090, `POST /v1/decisions` | `jinaai/jina-decision-v1` (Gemma 4 26B-A4B fine-tune), NVFP4 on the MoE experts, 17.5 GB |
| Elastic EIS | AI Tube's own cluster, `_inference/decision/.jina-decision-v1_decision` | `jina-decision-v1`, hosted by Elastic |
| Jina API | `POST https://api.jina.ai/v1/decisions`, `model: jina-decision-v1` | `jina-decision-v1`, hosted by Jina |

## Quality against Jev

| Metric | local 5090 | Elastic EIS | Jina API | local 5090, before fix |
|---|---|---|---|---|
| Failed requests | 0 | 0 | 0 | 0 |
| Same category as Jev | 91.3% | 90.4% | 92.0% | 91.8% |
| Same category and topic as Jev | 83.0% | 82.2% | 84.0% | 84.1% |
| Disagreements judged | 170 | 178 | 160 | 159 |
| Judge: Jina / Jev / tie | 60 / 108 / 2 | 61 / 114 / 3 | 44 / 115 / 1 | 57 / 101 / 1 |
| Jina's share of judged disputes | 35.3% | 34.3% | 27.5% | 35.8% |
| …different category: Jina / Jev / tie | 24 / 61 / 2 | 31 / 62 / 3 | 15 / 64 / 1 | 26 / 55 / 1 |
| …same category, different topic: Jina / Jev / tie | 36 / 47 / 0 | 30 / 52 / 0 | 29 / 51 / 0 | 31 / 46 / 0 |
| Judged acceptable on disputes: Jina vs Jev | 68.8% vs 84.7% | 63.5% vs 82.0% | 61.2% vs 91.9% | 66.7% vs 84.9% |
| Disputes where Jina was ≥ 0.95 confident: won / lost | 34 / 40 | 23 / 43 | 26 / 39 | 31 / 35 |

## Latency (ms)

| Model | One request at a time (50 items): p50 / p90 / max | During the run (4 in flight): p50 / p90 / max |
|---|---|---|
| Elastic EIS | **104 / 112 / 191** | 106 / 159 / 400 |
| Jev | 151 / 197 / 304 | 154–163 p50 across runs |
| Jina API | 164 / 236 / 309 | 164 / 256 / 3,691 |
| local 5090 | 204 / 222 / 245 | 212 / 407 / 705 |
| local 5090, before fix | 1,413 / 1,431 / 1,450 | 4,022 / 5,363 / 5,417 |

## Agreement between models (same 1,000 items)

| Pair | Same category | Same category and topic |
|---|---|---|
| Jev vs Jev, four live runs (noise floor) | 99.2–99.6% | 98.1–98.6% |
| local 5090 vs local 5090 before fix | 97.9% | 96.6% |
| local 5090 vs Jina API | 97.5% | 96.5% |
| local 5090 vs Elastic EIS | 94.7% | 90.9% |
| Elastic EIS vs Jina API | 94.1% | 90.2% |

## How reliable is the judge?

Where two runs produced an identical dispute (same Jev labeling, same Jina labeling), the judge saw it twice.
It gave the same verdict 81–83% of the time (107–128 such disputes per pair of runs). So differences of a few
points in Jina's win share between deployments are within the judge's own noise; the gap to Jev is not.

## Conclusions

- **Jev is the better categorizer for this taxonomy.** Every Jina deployment loses disagreements to Jev by
  roughly 2 to 1 or worse, on category and topic alike, and is judged acceptable far less often.
- **The local 5090 is now practical.** The server fix cut its latency about 7× (p50 1,413 → 204 ms one at a
  time, 4,022 → 212 ms under load), close to Jev and the Jina API, without changing its answers much (97.9%
  same categories as before the fix).
- **The NVFP4 quantization costs essentially nothing here.** The local 5090 agrees with Jina's own
  full-precision API on 97.5% of categories (96.5% including topic).
- **Elastic's deployment is the odd one out**, differing from both others on ~5–6% of categories. The likely
  cause is the input format rather than the weights: Elastic's API takes the state as one JSON string, while
  Jina's API and the local server take a JSON object.
- **Jina's confidence doesn't tell you when to trust it over Jev.** Even at ≥0.95 confidence it loses more
  disputes than it wins in every deployment.
- **Many disagreements come from gaps in the taxonomy**, not model error: there is no category for video
  games, sports or music, so items like Star Citizen guides, F1 race analysis and music performances get
  forced into neighbours, and the models guess differently. Jina models also tend to file science-fiction
  video games under Tabletop RPG.

## Reproduce

```bash
RUN=evals/categorizers/jev-vs-Jina-decision-v1-local-5090-before-fix--20261215T2043.jsonl   # the shared 1,000 items
uv run python -m backend.scripts.eval_categorizers --label "Jina decision v1 (local 5090)" \
  --endpoint-label "a local RTX 5090 (\`/v1/decisions\`)" --items-from $RUN   # candidate from CANDIDATE_CLASSIFIER_* in .env
uv run python -m backend.scripts.eval_categorizers --candidate-api elastic --label "Jina decision v1 (Elastic EIS)" --items-from $RUN
uv run python -m backend.scripts.eval_categorizers --candidate-api decisions --candidate-url https://api.jina.ai/v1/decisions \
  --candidate-model jina-decision-v1 --candidate-api-key "$JINA_API_KEY" --label "Jina decision v1 (Jina API)" --items-from $RUN
```
