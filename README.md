# decision-benchmarks

Public benchmark protocol specifications, evidence scorecards, and the **10-Database Public Decision Discovery Challenge** from GoodChoices.ai.

## ELI5: The problem in plain English

Every week a new AI agent, SQL copilot, or analytics tool claims it can read your warehouse and optimize pricing or retention. Real company databases are full of traps: missing foreign keys, overwritten timestamps that leak future outcomes, stale legacy rules, and KPI tables that look like controllable actions when they are only results.

`decision-benchmarks` is an open obstacle course of 10 realistic synthetic databases (plus full protocol specs and scorecards). Engineers and researchers use it to test whether a discovery system or AI agent catches those traps before trusting it on production data.

## Concrete gains for your team

- **Pressure-test AI agents, SQL copilots, and discovery pipelines:** Generate 10 synthetic DuckDB databases with zero declared foreign keys and known ground-truth traps (future leakage, non-controllable KPIs, missing eligibility logs), then score your system with one command.
- **Audit GoodChoices' benchmark claims offline:** Every protocol specification under `protocols/manifest.json` and scorecard under `evidence/` is open and hash-verified. Run `decision-bench replicate` to verify protocol hashes and scorer behavior with zero network calls.
- **Compare approaches on identical ground truth:** A standard JSON submission schema (`public_challenge_10db/starter_pack.json`) and a standard-library Python scorer let you compare schema mapping, trap refusal, and decision-readiness accuracy apples to apples.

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

## Included Artifacts

- `public_challenge_10db/`: Synthetic database generator (`generate_challenge.py`), submission starter pack (`starter_pack.json`), and zero-dependency scorer (`score_submission.py`).
- `protocols/manifest.json`: Locked protocol hashes and evaluation criteria across benchmark suites.
- `evidence/`: Reproducible benchmark scorecards (`DBU`, `DDD`, `DPR`, `DPI`, `DPA`, `DCL`, and `GCQ`).
- `decision_bench_cli.py`: Standard-library CLI for offline scoring (`score`) and zero-PII protocol replication (`replicate`).

## Disclosure and Independent Replication

All GoodChoices benchmark scorecards under `evidence/` report self-reported reproducible offline evaluations (tracked as `independent_replication: false` in GoodChoices' claims registry). Run `decision-bench replicate --out replication_attestation.json` to verify protocol hashes and scorer behavior offline.

Try the interactive browser tools at https://goodchoices.ai/tools or explore live benchmark scenarios at https://goodchoices.ai/playground.

License: Apache-2.0.
