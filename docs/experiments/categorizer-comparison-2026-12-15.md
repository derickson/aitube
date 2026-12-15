# Categorizer comparison: Jev vs Jina Decision v1 (self-hosted and Elastic-hosted)

2026-12-15. Offline experiment; AI Tube's ingest path still categorizes with Jev
(`~typesafe/jev-latest` on OpenRouter). All three models answered the same category and topic questions
(the live taxonomy: 10 categories, 16 AI and Software topics) on the **same 1,000 items**, the most
recently discovered items Jev had already categorized. A Hermes judge (the `aitube` profile's default
model) ruled on every disagreement with Jev, blind and A/B-randomized.

Full reports, with every item, the judge's rationale on each disagreement, per-category breakdowns and
confusion matrices:

- [Jev vs Jina Decision v1, NVFP4 on fiddynix](jev-vs-Jina-decision-v1-fiddynix--20261215T2043.md)
- [Jev vs Jina Decision v1, Elastic EIS](jev-vs-Jina-decision-v1-Elastic-EIS--20261215T2112.md)

## Contenders

| | Where | Weights |
|---|---|---|
| Jev | OpenRouter decisions API | TypeSafe, closed |
| Jina Decision v1, fiddynix | Self-hosted on an RTX 5090, `POST http://fiddynix:8008/v1/decisions` | `jinaai/jina-decision-v1` (Gemma 4 26B-A4B fine-tune), NVFP4 on the MoE experts, 17.5 GB |
| Jina Decision v1, Elastic | AI Tube's own cluster, `_inference/decision/.jina-decision-v1_decision` (EIS) | `jina-decision-v1`, hosted by Elastic |

## Results

| | Jina v1, fiddynix | Jina v1, Elastic |
|---|---|---|
| Same category as Jev | 91.8% | 90.4% |
| Same category and topic as Jev | 84.1% | 82.2% |
| Judge on disagreements with Jev | Jev 101, Jina 57, tie 1 | Jev 114, Jina 61, tie 3 |
| Jina's share of decided disagreements | 36% | 35% |
| Judged acceptable on disputed items (Jev / Jina) | 85% / 67% | 82% / 64% |
| Latency p50, one request at a time | 1,400 ms | ~100 ms |
| Latency p50 during the run (4 in flight) | 4,022 ms | 106 ms |

Jev's own p50 was 153–163 ms.

## Agreement between the models (same 1,000 items)

| Pair | Same category | Same category and topic |
|---|---|---|
| Jev, run 1 vs Jev, run 2 (noise floor) | 99.2% | 98.1% |
| Jina fiddynix vs Jina Elastic | 94.8% | 91.2% |
| Jev vs Jina fiddynix | 91.8% | 84.1% |
| Jev vs Jina Elastic | 90.4% | 82.2% |

## Conclusions

- **Jev is the better categorizer for this taxonomy.** Both Jina deployments lose disagreements to Jev by
  about 2 to 1, on category and on topic alike, and are judged acceptable less often.
- **Quantization isn't what holds the local model back.** The 4-bit fiddynix build did as well against Jev as
  Elastic's hosted model (36% vs 35% of decided disagreements). The two Jina deployments still disagree with
  each other on 5.2% of categories, far above Jev's 0.8% run-to-run noise, mostly on borderline items where
  both are near 50% confident. Part of that may be input formatting rather than weights: Elastic's API takes
  the state as a JSON string, the fiddynix server as a JSON object.
- **The Jina model's confidence doesn't tell you when to trust it over Jev.** Even at ≥0.95 confidence it loses
  as many disputes as it wins (fiddynix 31–35, Elastic 23–43).
- **Speed:** Elastic-hosted Jina is the fastest of the three (~100 ms). fiddynix takes a nearly constant
  ~1.4 s per request regardless of input length and queues requests on its single GPU, which points to a
  fixed per-request cost in the server rather than the model.
- **Many disagreements come from gaps in the taxonomy**, not model error: there is no category for video
  games, sports or music, so items like Star Citizen guides, F1 race analysis and music performances get
  forced into neighbours, and the models guess differently. Jina models also tend to file science-fiction
  video games under Tabletop RPG.

## Reproduce

```bash
uv run python -m backend.scripts.eval_categorizers --n 1000 --label "Jina decision v1 (fiddynix)"   # candidate from CANDIDATE_CLASSIFIER_* in .env
uv run python -m backend.scripts.eval_categorizers --candidate-api elastic --label "Jina decision v1 (Elastic EIS)" \
  --items-from evals/categorizers/jev-vs-Jina-decision-v1-fiddynix--20261215T2043.jsonl
```
