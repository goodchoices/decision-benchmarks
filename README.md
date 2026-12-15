# decision-benchmarks

Public benchmark protocol specifications, evidence scorecards, and the **10-Database Public Decision Discovery Challenge** from GoodChoices.ai.

## Quickstart (Zero External Dependencies)

```bash
python -I -m unittest discover -s tests -v
python -I decision_bench_cli.py replicate --out replication_attestation.json
pip install . && decision-bench replicate --out replication_attestation.json
```

Generate all 10 zero-constraint synthetic DuckDB challenge databases (requires `duckdb`, `numpy`, `pyarrow`):

```bash
python public_challenge_10db/generate_challenge.py --output-dir challenge_dbs --seed 2027
decision-bench score --submission my_submission.json
```

## Benchmark Scope

```mermaid
flowchart LR
    Gen["10 Synthetic Databases (Zero Foreign Keys)"] --> Eval["Your Discovery System or Agent"]
    Eval --> Score["decision-bench score (Stdlib Only)"]
    Score --> Attest["decision-bench replicate (Zero-PII Attestation)"]
```

## Disclosure and Independent Replication

All GoodChoices benchmark scorecards under `evidence/` report self-reported reproducible offline evaluations (tracked as `independent_replication: false` in GoodChoices' claims registry). Run `decision-bench replicate --out replication_attestation.json` to verify protocol hashes and scorer behavior offline.

Try the interactive browser tools at https://goodchoices.ai/tools or explore live benchmark scenarios at https://goodchoices.ai/playground.

License: Apache-2.0.
