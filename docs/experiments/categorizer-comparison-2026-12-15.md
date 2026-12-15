# Categorizer comparison: Jev vs Jina Decision v1 (three deployments)

2026-12-15. Offline experiment; AI Tube's ingest path still categorizes with Jev (`~typesafe/jev-latest`
on OpenRouter). Every model answered the same category and topic questions (the live taxonomy: 10
categories, 16 AI and Software topics) on the **same 1,000 items**, the most recently discovered items Jev
had already categorized. In each run Jev was re-run live, and a Hermes judge (the `aitube` profile's default
model) ruled on every disagreement with Jev, blind and A/B-randomized.

Full reports, with every item, the judge's rationale on each disagreement, per-category breakdowns and
confusion matrices:

- [Jina Decision v1, NVFP4 on fiddynix](jev-vs-Jina-decision-v1-fiddynix--20261215T2043.md)
- [Jina Decision v1, Elastic EIS](jev-vs-Jina-decision-v1-Elastic-EIS--20261215T2112.md)
- [Jina Decision v1, Jina API](jev-vs-Jina-decision-v1-Jina-API--20261215T2123.md)

## Contenders

| | Where | Weights |
|---|---|---|
| Jev | OpenRouter decisions API | TypeSafe, closed |
| fiddynix | Self-hosted on an RTX 5090, `POST http://fiddynix:8008/v1/decisions` | `jinaai/jina-decision-v1` (Gemma 4 26B-A4B fine-tune), NVFP4 on the MoE experts, 17.5 GB |
| Elastic EIS | AI Tube's own cluster, `_inference/decision/.jina-decision-v1_decision` | `jina-decision-v1`, hosted by Elastic |
| Jina API | `POST https://api.jina.ai/v1/decisions`, `model: jina-decision-v1` | `jina-decision-v1`, hosted by Jina |

## Quality against Jev

| Metric | fiddynix | Elastic EIS | Jina API |
|---|---|---|---|
| Failed requests | 0 | 0 | 0 |
| Same category as Jev | 91.8% | 90.4% | 92.0% |
| Same category and topic as Jev | 84.1% | 82.2% | 84.0% |
| Disagreements judged | 159 | 178 | 160 |
| Judge: Jina / Jev / tie | 57 / 101 / 1 | 61 / 114 / 3 | 44 / 115 / 1 |
| Jina's share of judged disputes | 35.8% | 34.3% | 27.5% |
| …different category: Jina / Jev / tie | 26 / 55 / 1 | 31 / 62 / 3 | 15 / 64 / 1 |
| …same category, different topic: Jina / Jev / tie | 31 / 46 / 0 | 30 / 52 / 0 | 29 / 51 / 0 |
| Judged acceptable on disputes: Jina vs Jev | 66.7% vs 84.9% | 63.5% vs 82.0% | 61.2% vs 91.9% |
| Disputes where Jina was ≥ 0.95 confident: won / lost | 31 / 35 | 23 / 43 | 26 / 39 |

## Latency (ms)

| Model | One request at a time (50 items): p50 / p90 / max | During the run (4 in flight): p50 / p90 / max |
|---|---|---|
| Jev | 161 / 219 / 949 | 157–163 p50 across runs |
| fiddynix | 1,413 / 1,431 / 1,450 | 4,022 / 5,363 / 5,417 |
| Elastic EIS | **106 / 118 / 152** | 106 / 159 / 400 |
| Jina API | 180 / 228 / 623 | 164 / 256 / 3,691 |

## Agreement between models (same 1,000 items)

| Pair | Same category | Same category and topic |
|---|---|---|
| Jev vs Jev, three live runs (noise floor) | 99.2–99.4% | 98.1–98.6% |
| fiddynix vs Jina API | 97.5% | 95.8% |
| fiddynix vs Elastic EIS | 94.8% | 91.2% |
| Elastic EIS vs Jina API | 94.1% | 90.2% |

## How reliable is the judge?

Where two runs produced an identical dispute (same Jev labeling, same Jina labeling), the judge saw it twice.
It gave the same verdict 81–83% of the time (111, 128 and 107 such disputes per pair of runs). So differences
of a few points in Jina's win share between deployments are within the judge's own noise; the gap to Jev is
not.

## Conclusions

- **Jev is the better categorizer for this taxonomy.** All three Jina deployments lose disagreements to Jev
  by roughly 2 to 1 or worse, on category and topic alike, and are judged acceptable far less often.
- **The NVFP4 quantization costs essentially nothing here.** fiddynix agrees with Jina's own full-precision
  API on 97.5% of categories, the closest pair of any two different deployments.
- **Elastic's deployment is the odd one out**, differing from both others on ~5–6% of categories. The likely
  cause is the input format rather than the weights: Elastic's API takes the state as one JSON string, while
  Jina's API and the fiddynix server take a JSON object.
- **Jina's confidence doesn't tell you when to trust it over Jev.** Even at ≥0.95 confidence it loses more
  disputes than it wins in every deployment.
- **Speed:** Elastic EIS is the fastest (~106 ms p50), then Jev (~161 ms) and the Jina API (~180 ms).
  fiddynix takes a nearly constant ~1.4 s per request regardless of input length and queues requests on its
  single GPU, which points to a fixed per-request cost in the server rather than the model.
- **Many disagreements come from gaps in the taxonomy**, not model error: there is no category for video
  games, sports or music, so items like Star Citizen guides, F1 race analysis and music performances get
  forced into neighbours, and the models guess differently. Jina models also tend to file science-fiction
  video games under Tabletop RPG.

## Reproduce

```bash
uv run python -m backend.scripts.eval_categorizers --n 1000 --label "Jina decision v1 (fiddynix)"   # candidate from CANDIDATE_CLASSIFIER_* in .env
RUN=evals/categorizers/jev-vs-Jina-decision-v1-fiddynix--20261215T2043.jsonl
uv run python -m backend.scripts.eval_categorizers --candidate-api elastic --label "Jina decision v1 (Elastic EIS)" --items-from $RUN
uv run python -m backend.scripts.eval_categorizers --candidate-api decisions --candidate-url https://api.jina.ai/v1/decisions \
  --candidate-model jina-decision-v1 --candidate-api-key "$JINA_API_KEY" --label "Jina decision v1 (Jina API)" --items-from $RUN
```
