# DBU-Bench 6-Level Scorecard (GoodChoices Layer 1 & Layer 2)

- **Generated:** `2026-12-13T06:07:02Z`
- **Corpus DBs evaluated (zero declared constraints):** `30`
- **Seeded `L1`/`L2` corruption variants evaluated:** `100`

## Summary Scorecard

| Level | Capability | Verified Score | Target Gate | Status |
| --- | --- | --- | --- | --- |
| **Level 1** | Structural Understanding | PK 96.6% (171/177) · FK Recall 95.3% / Data-Kept 97.1% (265/273) · Raw P 88.9% | Data-kept R >= 95% | PASS |
| **Level 2** | Semantic Understanding (Gold 30 DBs, 166 tbls) | 5-Dim Macro-F1 **0.912** · 16-Archetype F1 0.883 (Acc 90.4%) | Macro-F1 >= 0.85 | PASS |
| **Level 3** | Temporal & Leakage Understanding | Temporal F1 **0.931** · Valid-Time 6/6 · Event-vs-Rec Lag 1/1 · Leak Recall **100.0%** (62/62 tbls, 26/26 cols) | Leak 100%, F1 >= 0.88 | PASS |
| **Level 4** | Business Process Understanding | Accuracy **100.0%** (Milestones 1/1, Hierarchies 3/3, Txn->Line 2/2) | Accuracy >= 90% | PASS |
| **Level 5** | Decision Understanding & PIT Safety | Top-1 **100.0%** (3/3) · PIT Invariance **100.0%** (26/26) | Top-1 >= 90%, PIT 100% | PASS |
| **Level 6** | Outcome Understanding | Top-3 Recall **100.0%** (3/3) · Selective Obs **100.0%** (1/1) | Top-3 >= 90%, Sel-Obs 100% | PASS |
| **Cross-Cutting** | Confidence Calibration & Speed | Combined ECE **0.0403** (Join 0.0550, Table 0.0352) · Standard DBs (20, <=100 MB): p50 0.51s / p95 1.39s · Warehouse/BEAVER (10, up to 2377 MB): p50 38.0s / max 89.1s | ECE <= 0.08, p95 < 5s | PASS |

## Per-Dimension Semantic Breakdown (Level 2)

- `semantic_role` Macro-F1: **0.861**
- `temporal_behavior` Macro-F1: **0.931**
- `structural_role` Macro-F1: **0.884**
- `data_provenance` Macro-F1: **1.000**
- `archetype` (16-class) Macro-F1: **0.883** (exact accuracy **90.4%**)

## Unseen External Corpora Structural Evaluation (Tier B1 / B2 / B3)

| Tier | Corpus | DBs | PK Exact | FK Recall | Data-Kept FK Recall | Raw Precision |
| --- | --- | --- | --- | --- | --- | --- |
| **B1** | RelBench v1+v2 | 6 | **100.0%** (25/25) | 100.0% (46/46) | **100.0%** (46/46) | 97.9% (46/47) |
| **B2** | ReDeLEx (CTU Prague) | 69 | **96.7%** (635/657) | 97.5% (820/841) | **98.0%** (820/837) | 88.1% (820/931) |
| **B3** | 4DBInfer | 4 | **100.0%** (14/14) | 100.0% (37/37) | **100.0%** (37/37) | 97.4% (37/38) |

## Reproduction Commands

```bash
uv run python -m benchmarks.dbu_bench.fetch --download redelex,relbench,dbinfer --max-db-mb 500
uv run python -m benchmarks.dbu_bench.corpus --verify
uv run python -m benchmarks.dbu_bench.corrupt --sweep 100 --seed 42
uv run python -m benchmarks.dbu_bench.fit_calibration --max-size-mb 0
uv run python -m benchmarks.dbu_bench.score --max-size-mb 0 --include-external --corruption-variants 100 --markdown docs/evidence/dbu_bench.md
```
