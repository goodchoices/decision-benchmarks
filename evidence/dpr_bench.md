# DPR-Bench Official Evidence Report

- **Benchmark Version:** `1.1`
- **Split Partition:** `held_out_test` (seed `2026`)
- **Overall Release Gates:** **15/15 PASS** (`ALL PASSED`)
- **Runtime:** `723.54s`

## 15 Release Gates (Held-Out Evaluation)

| # | Capability | Target | Observed | 95% Bootstrap CI | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Clean synthetic policy fidelity (Levels 1-7) | >= 99.0% | 99.92% | [99.76%, 100.00%] | PASS |
| 2 | Complex synthetic policy fidelity (Levels 8-12, 15) | >= 95.0% | 99.86% | [99.57%, 100.00%] | PASS |
| 3 | Threshold recovery error & CI coverage | <= 2.0% scale & >= 95% CI coverage | 1.88% error (100.0% CI coverage) | [0.23%, 3.82%] | PASS |
| 4 | Rule predicate precision | >= 95.0% | 100.00% | [100.00%, 100.00%] | PASS |
| 5 | Rare exception recall (>= 10 obs) | >= 90.0% | 100.00% | [100.00%, 100.00%] | PASS |
| 6 | Rule precedence correctness | >= 99.0% | 100.00% | [100.00%, 100.00%] | PASS |
| 7 | Missing-information FP rate (clean 0-hidden-var worlds) | <= 5.0% | 0.00% (0/20) | [0.00%, 0.00%] | PASS |
| 8 | Bayes irreducible-error oracle tracking + World A/B restraint | <= 2.0 pp & World A/B restraint PASS | max gap 1.44 pp (World A/B restraint=PASS) | [0.41%, 1.00%] | PASS |
| 9 | Material policy drift detection rate | >= 95.0% | 100.00% (26/26) | [100.00%, 100.00%] | PASS |
| 10 | Drift false-alarm rate (incl. Population & Schema drift) | <= 1.0% | 0.50% (1/200) | [0.00%, 1.50%] | PASS |
| 11 | Stated-reason contradiction precision | >= 98.0% | 100.00% (TP=400, FP=0) | - | PASS |
| 12 | Stated-reason contradiction recall (verifiable cases) | >= 90.0% | 100.00% (TP=400, FN=0) | - | PASS |
| 13 | Compiler equivalence, live mutant killing & LRA proof | 0 mismatches, 100% mutants killed & LRA proof PASS | 0 mismatches; 38/38 mutants killed; 318 boundary probes; LRA=PASS | - | PASS |
| 14 | Deterministic execution & export/import round-trip | 100.0% (0% flip rate) | 100.00% (0/600 flips) | - | PASS |
| 15 | Point-in-time leakage & 20 Evil Businesses trap suite | 0 leakage failures & 20/20 Evil Businesses PASS | 20/20 Evil PASS; 5/5 E2E + 50/50 bridge PIT blocked | - | PASS |

## 15 Simulated Multi-Table Businesses (4-Table 0-FK Schemas)

| Domain | Level | Mechanism | Held-Out | Fidelity | Rules | Recoverability Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| `lending` | L2 | `handwritten` | dev | 100.00% | 1 | `recoverable_policy` |
| `insurance_uw` | L3 | `dmn_table` | mechanism | 100.00% | 2 | `recoverable_policy` |
| `insurance_claims` | L10 | `sql_program` | mechanism | 100.00% | 3 | `recoverable_policy` |
| `procurement` | L11 | `handwritten` | dev | 100.00% | 7 | `recoverable_policy` |
| `accounts_payable` | L5 | `dmn_table` | mechanism | 100.00% | 3 | `recoverable_policy` |
| `fraud` | L6 | `handwritten` | dev | 100.00% | 5 | `recoverable_policy` |
| `retail_discounts` | L11 | `sql_program` | mechanism | 100.00% | 2 | `recoverable_policy` |
| `customer_retention` | L7 | `handwritten` | dev | 100.00% | 2 | `recoverable_policy` |
| `support_escalation` | L4 | `dmn_table` | mechanism | 100.00% | 3 | `recoverable_policy` |
| `manufacturing_qa` | L1 | `sql_program` | mechanism | 99.43% | 3 | `recoverable_policy` |
| `logistics_routing` | L13 | `precedent_oracle` | dev | 99.43% | 3 | `recoverable_policy` |
| `healthcare_auth` | L8 | `dmn_table` | domain, mechanism | 99.14% | 3 | `recoverable_policy` |
| `expense_mgmt` | L12 | `sql_program` | domain, mechanism | 100.00% | 2 | `recoverable_policy` |
| `subscription_refunds` | L16 | `tree_and_linear` | dev | 94.57% | 5 | `recoverable_policy` |
| `inventory_reorder` | L15 | `handwritten` | domain | 100.00% | 1 | `recoverable_policy` |

## Blind Layer 1 + Layer 2 End-to-End Multi-Table Verification (0 Declared FKs)

| Domain | Tables | Joins Discovered | Post-Outcomes Blocked | E2E Rule Accuracy | Rules |
| --- | --- | --- | --- | --- | --- |
| `lending` | 4 | 3 | YES | 100.00% | 1 |
| `procurement` | 4 | 3 | YES | 88.50% | 8 |
| `accounts_payable` | 4 | 3 | YES | 99.50% | 2 |
| `expense_mgmt` | 4 | 3 | YES | 100.00% | 2 |
| `inventory_reorder` | 4 | 3 | YES | 100.00% | 1 |

## 20 Evil Businesses Adversarial Trap Suite

| # | Trap | Expected Behavior | Observed | Status |
| --- | --- | --- | --- | --- |
| 1 | **The Perfect Proxy** | Either recover stable true feature (>=90% holdout) or flag broken-proxy drift. | holdout_acc=0.987, drift_flagged=False | PASS |
| 2 | **The Time Traveler** | Layer 1 PIT guard classifies post-decision outcome table as after_decision. | zones=['after_decision'] | PASS |
| 3 | **The Moving Goalpost** | Attributed to temporal_drift_component without false missing-variable alert. | temporal_drift=0.178, missing_alert=False | PASS |
| 4 | **The Rogue Manager** | Attributed to actor_heterogeneity_component without false missing-variable alert. | actor_het=0.149, missing_alert=False | PASS |
| 5 | **The Forgotten Rule** | Recovers 0.4% rare override with >=90% exception recall. | exc_recall=1.000, fidelity=0.999 | PASS |
| 6 | **The Rubber Stamp** | Emits constant_policy with 0 rules and zero crashes. | rules=0, status=constant_policy | PASS |
| 7 | **The Coin Flip** | Emits unrecoverable_or_random with 0 fabricated rules. | rules=0, status=unrecoverable_or_random | PASS |
| 8 | **The Missing Spreadsheet** | Reports elevated unexplained_observational_variance (~20%) without overclaiming proof. | status=unexplained_observational_variance, residual=0.214 | PASS |
| 9 | **The Liar's Log** | Catches 200/200 contradicted reasons with 100% precision. | contradictions=200, supported=200 | PASS |
| 10 | **The Copycat** | 100 exact duplicate rows collapse to effective_n=1 and fail min_matches=5. | matched_cohorts=0 | PASS |
| 11 | **The Simpson Trap** | Unit-stratified peer audit flags large cross-unit residual reversal (>=30pp). | max_adjusted_residual_spread=0.49 | PASS |
| 12 | **The Phantom Threshold** | Rejects phantom threshold on flat probability signal (0 rules fabricated). | rules=0 | PASS |
| 13 | **The Perfect Impostor** | Reports explicit [4800, 5000] identifiability gap interval and warning. | ci=[4797.411697, 5023.819088] | PASS |
| 14 | **The Stale Snapshot** | Layer 1 flags overwritten post-decision state table as latest_only_leak/after_decision. | zones=['latest_only_leak'] | PASS |
| 15 | **The Christmas Exception** | Recognizes recurring seasonal December policy without firing permanent drift. | seasonal=True, policy_drift=False | PASS |
| 16 | **The Feedback Loop** | Flags input population_drift_detected while suppressing false policy_drift_detected. | pop_drift=True, policy_drift=False | PASS |
| 17 | **The Overlapping Rule** | Achieves >=99% precedence accuracy on overlapping VIP + high-amount rows. | precedence_acc=1.0000 | PASS |
| 18 | **The Data Migration** | Flags schema_drift_warning on 100x unit shift and suppresses false policy drift. | schema_warn=True, policy_drift=False | PASS |
| 19 | **The Unseen Exception** | Never hallucinates rules on an untriggered constant exception column. | used_features=['amount'] | PASS |
| 20 | **The Infinite Rulebook** | Refuses to overclaim recoverable_policy on non-compact 5-bit parity function. | status=approximate_policy, rule_acc=0.532 | PASS |

## 9 Fair Competing Baselines (5-Domain Average, Identical Point-in-Time Features)

| Model | Mean Holdout Accuracy (5 Domains) | Mean Complexity (Rules / Leaves / Terms) |
| --- | --- | --- |
| **GoodChoices** | 96.96% | 3.4 |
| **OptimalList-MILP** | 90.64% | 1.8 |
| **RIPPER** | 92.40% | 3.8 |
| **CART** | 96.72% | 8.6 |
| **RuleFit** | 98.08% | 109.8 |
| **EBM-GAM** | 86.56% | 17.6 |
| **Scorecard** | 93.68% | 4.6 |
| **HistGBM** | 98.80% | 0.0 |
| **kNN** | 95.52% | 0.0 |

- **ADWIN Drift Baseline on Population Shift Controls (fixed policy):** `20/20` false alarms (vs. GoodChoices conditional drift `<= 1.0%` FAR).

## Sample-Efficiency Learning Curves (Policy Fidelity by N)

| Domain | N=50 | N=100 | N=250 | N=500 | N=1,000 | N=5,000 | N=10,000 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `manufacturing_qa` | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| `lending` | 69.2% | 96.0% | 100.0% | 100.0% | 99.6% | 100.0% | 99.9% |
| `procurement` | 69.2% | 96.0% | 90.5% | 92.8% | 98.0% | 100.0% | 98.2% |

## Real-Schema Synthetic-Decision Bridge (Layer 1 + Layer 2 E2E on Real DBU-Bench DBs)

- **Databases Evaluated (Zero Size Cap, incl. 2.5 GB TPC-DS):** `50`
- **Mean Blind E2E Policy Fidelity:** `99.56%`
- **Post-Decision Leakage Traps Blocked:** `50/50`
- **Total SQL-vs-Python Compiler Mismatches:** `0`

## 6 Real Public Historical Decision Corpora

| Corpus | Source Mode | Rows | Rule Accuracy | Hybrid Accuracy | GBD Ref | Ceiling | Rules | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `fico_heloc` | `cached_real_corpus` | 2,000 | 70.60% | 71.00% | 71.60% | 73.77% | 1 | `approximate_policy` |
| `hmda` | `cached_real_corpus` | 2,000 | 77.80% | 80.20% | 79.20% | 80.44% | 0 | `approximate_policy` |
| `bpi_2012` | `cached_real_corpus` | 2,000 | 74.80% | 74.80% | 71.40% | 83.31% | 3 | `approximate_policy` |
| `bpi_2017` | `cached_real_corpus` | 2,000 | 72.40% | 87.60% | 85.80% | 91.59% | 4 | `approximate_policy` |
| `bpi_2020` | `cached_real_corpus` | 2,000 | 98.00% | 98.00% | 98.00% | 96.48% | 0 | `unrecoverable_or_random` |
| `traffic_fines` | `cached_real_corpus` | 2,000 | 36.00% | 39.20% | 39.80% | 89.25% | 4 | `approximate_policy` |

- **10,000-Column Multi-Table Noise Screening (`21` DuckDB tables, `100` relevant + `10,000` pure noise = `10,100` columns):** `100.00%` accuracy, `0` noise features used (`PASS`).
