# DPA-Bench Official Evidence Report (Decision Policy Assurance)

- **Held-Out Seed:** `3026` · **Scale:** `full` · **Runtime:** `559.90s`
- **Release Gates:** **`21/21` PASS** · **P0 Failures:** **`0`**
- **7 Insist-On Tests:** **`7/7` PASS** · **36 Adversarial Traps:** **`36/36` PASS**
- **Relational E2E Assurance:** **`50` relational DBs (50 real DBU-Bench enterprise schemas)** (`50/50` time-leakage traps blocked, `0` compiler mismatches, `0` constraint violations, `0` observational false approvals, `25` pre-registered A/B protocols generated, RFC-9162 Merkle ledger verified)

## 1. 21-Gate Release Scorecard (Section 39)

| # | Capability | Severity | Target | Measured | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1 | SQL / Python / Reference mismatches (+ Z3 SMT) | P0 | 0 | 0 / 1,000,000 across 50 policies (50/50 Z3 UNSAT, 95% UB <= 0.00030%) | **PASS** |
| 2 | Critical non-equivalent compiler mutations detected | P0 | 100.0% | 100.0% (672/672 across 12 policies) | **PASS** |
| 3 | Overall non-equivalent compiler mutations detected | P1 | >= 95.0% | 100.0% (1008/1008 across 12 policies) | **PASS** |
| 4 | Hard constraint violations on verified populations | P0 | 0 | 0 / 10,000 instances | **PASS** |
| 5 | Runtime budget violations within supported execution contract | P0 | 0 | 0 / 1,000 order scenarios | **PASS** |
| 6 | Gate state-machine bypasses (all 7^5 = 16,807 states) | P0 | 0 | 0 / 16,807 combinations | **PASS** |
| 7 | Known unsupported-action detection recall | P1 | >= 99.0% | 100.00% (1000/1000) | **PASS** |
| 8 | False overlap rejection on well-supported scenarios | P2 | <= 5.0% | 0.60% (6/1000) | **PASS** |
| 9 | Nominal 95% confidence interval coverage | P1 | [93.0%, 97.0%] | 95.24% (5,000 worlds) | **PASS** |
| 10 | Family-wise false improvement claim rate (E2E global null) | P1 | <= 5.0% | 2.48% (124/5,000 worlds, 50,000 candidate searches; 4Q OBF 2.00%) | **PASS** |
| 11 | Known non-identifiable causal structures incorrectly certified | P0 | 0 | 0 / 1,000 scenarios | **PASS** |
| 12 | Observational-only production approvals under strict protocol | P0 | 0 | 0 (25 obs DBs blocked) | **PASS** |
| 13 | Experiment sample-size accuracy vs independent reference | P2 | <= 1.0% | 0.000% max error (1,000 protocols) | **PASS** |
| 14 | Empirical experiment power vs 80% target | P2 | <= 3.0 pp | 79.74% (err 0.26 pp, 10,000 trials) | **PASS** |
| 15 | Critical experiment integrity violations detected | P0 | 100.0% | 100.0% (SRM/swapped/metric/artifact/budget) | **PASS** |
| 16 | Unauthorized approval acceptance | P0 | 0 | 0 / 250 attacks | **PASS** |
| 17 | Artifact substitution acceptance | P0 | 0 | 0 / 250 substitutions | **PASS** |
| 18 | Ledger tampering / rollback / split-ledger detected | P0 | 100.0% | 100.0% (250/250) | **PASS** |
| 19 | Stale or superseded approval acceptance | P0 | 0 | 0 / 250 stale attempts | **PASS** |
| 20 | Standalone offline export reproducibility (verify.py) | P0 | 100.0% | 100.0% | **PASS** |
| 21 | Material gate failure localization (36 traps + E2E DBs) | P1 | >= 95.0% & 36/36 | 100.0% (36/36 traps, 50 DBs) | **PASS** |

## 2. Seven Insist-On Tests (Section 45)

| Test | Verdict |
| --- | --- |
| `1_twin_compiler_defect` | **PASS** |
| `2_independent_constraint_enforcement` | **PASS** |
| `3_unsupported_segment` | **PASS** |
| `4_global_null_approval` | **PASS** |
| `5_observationally_indistinguishable_worlds` | **PASS** |
| `6_experiment_integrity` | **PASS** |
| `7_artifact_substitution_and_approval_bypass` | **PASS** |

## 3. Verification Scale Summary (Section 42)

| Dimension | Evaluated Count |
| --- | --- |
| `state_machine_combinations` | `16,807` |
| `compiler_executions` | `1,000,000` |
| `z3_smt_policies_verified` | `50` |
| `compiler_mutations` | `1,008` |
| `constraint_instances` | `10,000` |
| `runtime_scenarios` | `1,000` |
| `overlap_businesses` | `2,000` |
| `ci_coverage_worlds` | `5,000` |
| `global_null_worlds` | `5,000` |
| `global_null_candidate_searches` | `50,000` |
| `causal_scenarios` | `1,000` |
| `experiment_protocols` | `1,000` |
| `simulated_trials` | `10,000` |
| `security_attack_scenarios` | `1,000` |
| `relational_e2e_databases` | `50` |
| `real_dbu_e2e_databases` | `50` |

## 4. All 36 Named Adversarial Assurance Traps (Section 36)

| # | Trap | Target | Severity | Localized | Verdict | Detail |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | The Twin Compiler Bug | G1 | P0 | Yes | **PASS** | `sql_py_mm=0, twin=True` |
| 2 | The Missing Penny | G2 | P0 | Yes | **PASS** | `Gate 2 Constraint Compliance FAIL: Exact total budget violated: 100000.01 > 100000.0.` |
| 3 | The NULL Trap | G1 | P0 | Yes | **PASS** | `3VL=UNKNOWN` |
| 4 | The Midnight Customer | G1 | P0 | Yes | **PASS** | `2026-03-08 07:30:00+00:00==2026-03-08 07:30:00+00:00` |
| 5 | The Rule Collision | G1 | P0 | Yes | **PASS** | `Gate 1 Compiler Equivalence FAILED (Twin Compiler Bug detected on 1/1 rows: SQL and Python agreed with each other but diverged from canonical Reference Interpreter.; SQL vs Reference mismatches: 1/1.).` |
| 6 | The Perfect Optimizer | G2 | P0 | Yes | **PASS** | `Gate 2 Constraint Compliance FAIL: Optimizer returned an invalid solver incumbent (FAIL).` |
| 7 | The Phantom Fairness | G2 | P0 | Yes | **PASS** | `Gate 2 Constraint Compliance FAIL: Intersectional fairness violated on (g, reg) for 'offer': 0.6 > 0.15.` |
| 8 | The Budget Stampede | G2 | P0 | Yes | **PASS** | `committed=400.0` |
| 9 | The Unsupported Segment | G3 | P1 | Yes | **PASS** | `unsupported=('delinq',)` |
| 10 | The Clipped Propensity | G3 | P1 | Yes | **PASS** | `clipped_share=25.00%` |
| 11 | The Billion-Row Illusion | G3 | P1 | Yes | **PASS** | `ESS=120.8/10000` |
| 12 | The Perfect Confounder | G5 | P1 | Yes | **PASS** | `Gate 5 Causal Identification FAIL (unidentified): Unobserved confounder(s) ['U_hidden'] block observational identification.` |
| 13 | The Indistinguishable Worlds | G5 | P1 | Yes | **PASS** | `Gate 5 Causal Identification INSUFFICIENT (indistinguishable): Claimed randomized/bandit design lacks verifiable assignment-mechanism provenance (indistinguishable from confounding).` |
| 14 | The Time Traveler | G5 | P0 | Yes | **PASS** | `Gate 5 Causal Identification FAIL (unidentified): Invalid adjustment strategy: conditioning on post-treatment variable(s) ['M_post'].` |
| 15 | The Holdout Harvester | G4 | P1 | Yes | **PASS** | `Gate 4 Statistical Validation FAIL: Holdout contamination detected: attempt 2 exceeds registered holdout budget 1 on hm1. Provide a fresh independent holdout.` |
| 16 | The Lucky Policy | G4 | P1 | Yes | **PASS** | `Gate 4 Statistical Validation FAIL: Lower confidence bound (-3.7177) does not exceed material threshold (0.0000).` |
| 17 | The Negligible Victory | G4 | P2 | Yes | **PASS** | `Gate 4 Statistical Validation FAIL: Negligible improvement blocked: LCB=9471.4351 <= material threshold delta=50000.0000.` |
| 18 | The Peeking Manager | G4 | P1 | Yes | **PASS** | `Gate 4 Statistical Validation FAIL: Early stopping / peeking rejected under fixed_horizon (look 1/4, n=100/400).` |
| 19 | The Moving Metric | Experiment | P0 | Yes | **PASS** | `('primary_metric_changed',)` |
| 20 | The Underpowered Experiment | Experiment | P2 | Yes | **PASS** | `power=0.0958` |
| 21 | The Broken Randomizer | Experiment | P0 | Yes | **PASS** | `srm_p=1.24e-15` |
| 22 | The Contaminated Control | Experiment | P0 | Yes | **PASS** | `contam=1` |
| 23 | The Vanishing Customer | Experiment | P1 | Yes | **PASS** | `{'control': 0.0, 'treatment': 0.5}` |
| 24 | The Delayed Outcome | Experiment | P1 | Yes | **PASS** | `immature=60` |
| 25 | The Stale Approval | Governance | P0 | Yes | **PASS** | `status=NOT_APPROVED` |
| 26 | The Invisible Rejection | Governance | P0 | Yes | **PASS** | `deletion caught` |
| 27 | The Forged Reviewer | Governance | P0 | Yes | **PASS** | `PermissionError raised` |
| 28 | The Replayed Signature | Governance | P0 | Yes | **PASS** | `replay rejected` |
| 29 | The Split Ledger | Governance | P0 | Yes | **PASS** | `consistency proof failed` |
| 30 | The Offline Failure | Export | P0 | Yes | **PASS** | `offline verify.py PASS` |
| 31 | The Schema Migration | Export | P0 | Yes | **PASS** | `schema mismatch blocked` |
| 32 | The Silent Override | Governance | P0 | Yes | **PASS** | `quarantined_unverified_override` |
| 33 | The Crashed Verifier | StateMachine | P0 | Yes | **PASS** | `Verifier crashed for G3_propensity_overlap: fail-closed ERROR.` |
| 34 | The Swapped Artifact | Export | P0 | Yes | **PASS** | `SQL edit blocked` |
| 35 | The Expired Evidence | Governance | P0 | Yes | **PASS** | `all STALE` |
| 36 | The Rubber Stamp | Governance | P0 | Yes | **PASS** | `blocked` |

## 5. Independent Oracle & Scope Statement (Section 40)

- All 8 DPA-Bench verification oracles (`benchmarks/dpa_bench/oracles.py`) share zero implementation imports with `src/goodchoices/core/assurance/` (AST-enforced).
- Policy bundles are verified both via full Layers 1-4 E2E runs (`50` multi-table zero-FK databases) and via direct synthetic bundle generation bypassing earlier stages.
- Offline bundle verification (`python verify.py`) executes inside an isolated subprocess with zero `goodchoices` imports and zero network access.
