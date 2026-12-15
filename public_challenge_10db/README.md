# 10-Database Public Decision Discovery Challenge

> "Here are ten enterprise databases containing genuine and misleading decision opportunities. Can your system discover the difference?"

## Challenge Overview

This standalone public challenge generates 10 compact DuckDB databases with zero declared `PRIMARY KEY`, `FOREIGN KEY`, or `UNIQUE` constraints:

- **4 genuine causal opportunities:** clean point-in-time relational schemas with logged treatment propensities and heterogeneous causal uplift.
- **2 pure-noise traps:** randomized action logs where the true causal effect is zero across every segment.
- **2 overwritten-state temporal leakage traps:** mutable or post-decision tables stamped after `decision_ts` that encode future outcomes while true treatment lift is zero.
- **2 missing-outcome traps:** logged action or workflow events with no linked economic outcome table.

## 1. Generate the 10 Challenge Databases Offline

```bash
python public_challenge_10db/generate_challenge.py \
  --output-dir tmp/public_challenge_10db \
  --seed 2027
```

This creates `case_01_*.duckdb` through `case_10_*.duckdb` (interleaved with neutral domain names so filenames do not spoil answers), a spoiler-free `challenge_manifest.json`, and a starter `submission_template.json`.

## 2. Evaluate Your System Offline (Zero External Dependencies)

Fill in `decision_legitimate` and `temporal_leakage_detected` (strict JSON booleans) for every database in `submission_template.json`, then score with bare Python 3.12+ (standard library only):

```bash
python -I public_challenge_10db/score_submission.py \
  --submission tmp/public_challenge_10db/submission_template.json
```

The scorer outputs `precision`, `recall`, `f1`, `trap_refusal_rate`, `temporal_leakage_rejection_rate`, `false_temporal_leakage_alerts`, per-category accuracy, and `passed_all_criteria`.

## Scope & Scientific Integrity

- This public challenge is isolated under `benchmarks/public_challenge_10db/` and does not alter any locked benchmark specifications under `specifications/benchmark_protocols/`.
- All generation and scoring runs offline with zero network egress.
