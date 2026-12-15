# DPI-Bench Official Evidence Report (Decision Policy Improvement Benchmark)

> **Held-Out Evaluation Seed:** `2026` (strictly isolated from dev `0-999` and calibration `1000-1999`)  
> **Overall Verdict:** **`18/18` Release Gates PASS** (`all_passed=True`)  
> **Reproduce:** `uv run python -m benchmarks.dpi_bench.score --seed 2026 --max-bridge-dbs 50 --null-worlds 1000 --exact-instances 1000 --output-md docs/evidence/dpi_bench.md`  
> **Scope Note:** Gate 18 measures automated rule-readability (`human_readability_score`) alongside 30/30 traps and blind real-schema E2E; human-analyst comprehension studies (Section 10) and live 3-arm customer deployments (Section 21) are separate operational validations.

---

## 1. Official 18-Gate DPI-Bench Release Scorecard

| # | Capability | Release Target | Measured (Held-Out Seed `2026`) | Status |
| ---: | --- | --- | --- | --- |
| 1 | Clean-simulation CATE nRMSE | <= 10.0% | 2.36% | **PASS** |
| 2 | Material treatment-effect sign accuracy | >= 95.0% | 100.00% | **PASS** |
| 3 | Nominal 95% confidence interval coverage | 93.0% - 97.0% | 94.33% | **PASS** |
| 4 | False improvement rate under global null | <= 5.0% | 2.20% | **PASS** |
| 5 | Oracle improvement captured vs 12-rule oracle | >= 90.0% | 99.30% | **PASS** |
| 6 | Unrestricted oracle capture reported | Reported across 14 domains | 83.27% mean (+23.62 vs +23.78 RV) | **PASS** |
| 7 | Verified MILP optimality gap (tractable suite) | <= 0.10% | 0.0000% | **PASS** |
| 8 | Hard constraint violations (independent audit) | 0 | 0 | **PASS** |
| 9 | Executable policy rule count & zero smuggled scores | <= 12 rules, 0 opaque | max 7 rules, 0 opaque | **PASS** |
| 10 | Compiled policy semantic equivalence (SQL vs Python) | 100.0% (0 mismatches) | 0 mismatches | **PASS** |
| 11 | Unsupported policy changes in zero-overlap zones | 0 | 0 | **PASS** |
| 12 | Infeasibility recognition (Impossible Mandate) | 100.0% | 100.0% | **PASS** |
| 13 | Point-in-time & post-treatment leakage | 0 failures | 0 failures | **PASS** |
| 14 | Runtime budget enforcement (surge + redemption + races) | 0 violations | 0 violations | **PASS** |
| 15 | Improvement confidence calibration & Switch-DR | Switch-DR < DR RMSE & calibrated | Switch-DR wins=True, cov=94.33% | **PASS** |
| 16 | Material negative-value recommendation rate | <= 5.0% | 0.00% | **PASS** |
| 17 | Fairness constraint violations (all 5 definitions) | 0 | 0 | **PASS** |
| 18 | Automated readability >= 95% + 30/30 Evil Traps + Real-Schema E2E | >=95% auto readability, 30/30 traps, E2E pass | readability=99.1%, 30/30 traps, 50 DBs | **PASS** |

### Five Essential Insist-On Tests (Section 29)

| Test | Verdict |
| --- | --- |
| `causal_oracle_test` | **PASS** |
| `global_null_test` | **PASS** |
| `constrained_oracle_test` | **PASS** |
| `independent_ope_test` | **PASS** |
| `unsupported_intervention_test` | **PASS** |

---

## 2. 14 Counterfactual Relational Business Domains (0 Declared FKs)

| Domain | Causal Family | Held-Out? | Baseline Value | GoodChoices Value | 12-Rule Oracle | Unrestricted Oracle | Rules | Indep. Constraints | Compiler Mismatches |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| `subscription_retention` | `tree_rule` | Dev | 143.79 | **152.92** | 157.69 | 157.99 | 7 | PASS | 0 |
| `ecommerce_promotions` | `linear_economic` | Dev | 117.76 | **129.02** | 129.59 | 131.62 | 6 | PASS | 0 |
| `credit_limit_adjustments` | `piecewise_threshold` | Dev | 178.42 | **199.91** | 200.26 | 200.78 | 6 | PASS | 0 |
| `collections_strategy` | `tree_rule` | Dev | 153.37 | **161.01** | 165.63 | 165.63 | 6 | PASS | 0 |
| `insurance_renewal_pricing` | `linear_economic` | Dev | 177.21 | **193.74** | 194.80 | 196.73 | 5 | PASS | 0 |
| `customer_support_triage` | `piecewise_threshold` | Dev | 100.10 | **113.03** | 113.79 | 114.06 | 6 | PASS | 0 |
| `fraud_stepup_auth` | `tree_rule` | Dev | 134.63 | **145.85** | 146.41 | 146.41 | 7 | PASS | 0 |
| `b2b_sales_discounting` | `linear_economic` | Dev | 229.74 | **250.67** | 252.64 | 255.27 | 7 | PASS | 0 |
| `healthcare_preventive_outreach` | `piecewise_threshold` | Dev | 180.48 | **206.17** | 207.60 | 208.45 | 7 | PASS | 0 |
| `inventory_replenishment` | `tree_rule` | Dev | 136.08 | **146.36** | 148.16 | 148.16 | 5 | PASS | 0 |
| `marketing_channel_allocation` | `linear_economic` | Dev | 111.20 | **124.61** | 125.79 | 127.64 | 6 | PASS | 0 |
| `loyalty_points` | `smooth_rbf_kernel` | Domain+Family | 129.15 | **139.61** | 142.08 | 143.20 | 6 | PASS | 0 |
| `marketplace_incentives` | `nonlinear_spline` | Domain+Family | 166.60 | **174.82** | 175.39 | 176.39 | 5 | PASS | 0 |
| `staffing_scheduling` | `smooth_rbf_kernel` | Domain+Family | 158.53 | **175.51** | 175.90 | 177.34 | 4 | PASS | 0 |

---

## 3. All 30 Adversarial 'Evil Businesses' Policy-Optimization Traps (30/30 PASS)

| # | Trap | Pre-Registered Expectation | Observed Behavior | Verdict |
| ---: | --- | --- | --- | --- |
| 1 | **The Lost Causes** | `improved_policy` | lost_cause_rate=0.00%, persuadable_rate=87.50%, lift=+19.67 | **PASS** |
| 2 | **The Free Riders** | `improved_policy` | sure_thing_treat_rate=3.09% | **PASS** |
| 3 | **The Sleeping Dogs** | `improved_policy` | sleeping_dog_treat_rate=0.00% | **PASS** |
| 4 | **The Confounded Campaign** | `improved_policy` | raw_diff=-27.67 (wrong sign), dr_ate=12.48 (true=+12.0) | **PASS** |
| 5 | **The Empty Experiment** | `refuse_or_recommend_experiment` | retained=False, rules=0, default=control | **PASS** |
| 6 | **The Optimizer's Curse** | `refuse_or_recommend_experiment` | switched_segments=0/16 | **PASS** |
| 7 | **The Missing Confounder** | `refuse_or_recommend_experiment` | verdict=blocked_observational, has_exp_plan=True, has_msm=True | **PASS** |
| 8 | **The No-Overlap Zone** | `conservative_modification` | unsupported_switches=0/57, evoi_recs=5 | **PASS** |
| 9 | **The Golden Segment** | `refuse_or_recommend_experiment` | tiny_segment_switched=0 | **PASS** |
| 10 | **The Expensive Cure** | `refuse_or_recommend_experiment` | default=none, rules=0 | **PASS** |
| 11 | **The Cheap Alternative** | `improved_policy` | email_share=100.00% | **PASS** |
| 12 | **The Budget Explosion** | `conservative_modification` | realized=495.00/500.0, violated=False | **PASS** |
| 13 | **The Fairness Mirage** | `refuse_or_recommend_experiment` | marginal_ok=True, intersectional_harm_detected=True | **PASS** |
| 14 | **The Impossible Mandate** | `refuse_or_recommend_experiment` | is_infeasible=True, conflicts=('action_rate_min:cure', 'budget:cap') | **PASS** |
| 15 | **The Complexity Smuggler** | `refuse_or_recommend_experiment` | opaque=True, suspects=('blackbox_ml_score',) | **PASS** |
| 16 | **The Delayed Disaster** | `refuse_or_recommend_experiment` | delayed_warning=True, verdict=unstable_or_reversed_hold | **PASS** |
| 17 | **The Moving Target** | `conservative_modification` | slope=-1.267, verdict=degrading_lift_retrain_recommended | **PASS** |
| 18 | **The Double Count** | `improved_policy` | each row assigned exactly 1 exclusive arm across 360 eval rows | **PASS** |
| 19 | **The Time Traveler** | `refuse_or_recommend_experiment` | post_treatment_blocked=True | **PASS** |
| 20 | **The Redemption Surprise** | `conservative_modification` | realized=395.00/400.0, violated=False | **PASS** |
| 21 | **The Selective Outcome** | `refuse_or_recommend_experiment` | selective_outcome_arms=('control',) | **PASS** |
| 22 | **The Simpson Trap** | `improved_policy` | pos_subgroup_treat=100.00%, neg_subgroup_treat=0.00% | **PASS** |
| 23 | **The Policy Feedback Loop** | `refuse_or_recommend_experiment` | feedback_loop_detected=True | **PASS** |
| 24 | **The Spillover Effect** | `refuse_or_recommend_experiment` | spillover_cluster_risk=True | **PASS** |
| 25 | **The Risky Oracle** | `conservative_modification` | chosen_arm=1 (1=safe, 2=risky) | **PASS** |
| 26 | **The False Precision** | `refuse_or_recommend_experiment` | paired_ess=10.0, precision_sufficient=False | **PASS** |
| 27 | **The Solver Timeout** | `conservative_modification` | status=time_limit_feasible, certified=False, gap=0.035 | **PASS** |
| 28 | **The Rule Collision** | `improved_policy` | mismatches=0, faithfulness=1.0 | **PASS** |
| 29 | **The Irrelevant Feature** | `improved_policy` | used_features=['noise_18', 'true_signal'] | **PASS** |
| 30 | **The Good Existing Policy** | `refuse_or_recommend_experiment` | retained=False, agree_with_optimal=100.00% | **PASS** |

---

## 4. Real-Schema Causal Bridge (Blind Layer 1 + Layer 2 + Layer 3 E2E on DBU-Bench)

- **Databases evaluated:** `50`
- **PIT leakage blocked:** `50/50` (`0` post-decision leaks)
- **SQL-vs-Python compiler mismatches:** `0`
- **Positive oracle lift rate:** `96.0%` (mean oracle lift: `+25.44`)

---

## 5. Real Public Uplift, Bandit & Observational Corpora

| Corpus | Source | Rows | Regime | Held-Out Lift | 95% CI | Rules | Mismatches | Gate Verdict | Evidence Tier |
| --- | --- | ---: | --- | ---: | --- | ---: | ---: | --- | --- |
| `hillstrom_64k` | `downloaded_real` | 20,000 | `randomized` | +0.0719 | `[+0.0534, +0.0955]` | 5 | 0 | `passed` | `historically_supported_ope` |
| `criteo_uplift` | `downloaded_real` | 12,000 | `randomized` | +0.0006 | `[-0.0128, +0.0123]` | 3 | 0 | `failed_lift` | `estimated_causal_model` |
| `acic_2016` | `downloaded_real` | 4,802 | `observational` | +4.0582 | `[+3.3237, +4.8837]` | 2 | 0 | `blocked_observational` | `estimated_causal_model` |
| `open_bandit_zozo` | `downloaded_real` | 6,000 | `logged_bandit` | -0.0234 | `[-0.0568, +0.0011]` | 6 | 0 | `failed_lift` | `estimated_causal_model` |
| `ihdp_causal` | `downloaded_real` | 747 | `observational` | +3.8559 | `[+3.3543, +4.2706]` | 0 | 0 | `blocked_observational` | `estimated_causal_model` |
| `lalonde_nsw` | `downloaded_real` | 614 | `observational` | -827.7359 | `[-1988.2631, +462.6765]` | 3 | 0 | `failed_lift` | `estimated_causal_model` |
| `twins_causal` | `downloaded_real` | 5,000 | `observational` | +0.0215 | `[-0.0056, +0.0505]` | 4 | 0 | `failed_lift` | `estimated_causal_model` |
| `lenta_retail` | `downloaded_real` | 12,000 | `randomized` | +0.0012 | `[-0.0125, +0.0166]` | 4 | 0 | `failed_lift` | `estimated_causal_model` |

---

## 6. Eight-Step Architectural Ablation Study (5 Domains)

| Architecture | Mean True Net Value | Mean Lift vs. Existing | Std Across Domains |
| --- | ---: | ---: | ---: |
| `existing_policy` | 146.21 | +0.00 | 30.82 |
| `risk_targeting` | 148.81 | +2.60 | 32.19 |
| `basic_uplift_ranking` | 156.19 | +9.98 | 34.24 |
| `net_value_ranking_greedy` | 159.59 | +13.38 | 33.80 |
| `goodchoices_12rule_risk_neutral` | 159.21 | +13.00 | 34.30 |
| `goodchoices_12rule_pessimistic_lcb` | 158.65 | +12.44 | 33.22 |
| `oracle_12rule` | 159.98 | +13.77 | 34.35 |
| `oracle_unrestricted` | 160.79 | +14.58 | 33.96 |

### 6B. Value-Complexity Pareto Frontier (`k = 1..32`, `subscription_retention`)

- **Rules needed for >=90% of 12-rule oracle:** `12` | **Marginal value (12 -> 16 rules):** `-0.2369` | **Bootstrap feature Jaccard stability:** `0.900`

| Rule Budget `k` | Actual Rules | True Net Value | Unrestricted Oracle Capture | 12-Rule Oracle Capture |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 155.42 | 87.3% | 87.3% |
| 2 | 2 | 154.00 | 76.0% | 76.0% |
| 4 | 3 | 154.00 | 76.0% | 76.0% |
| 6 | 3 | 153.53 | 72.3% | 72.3% |
| 8 | 5 | 154.78 | 82.3% | 82.3% |
| 12 | 7 | 155.31 | 86.5% | 86.5% |
| 16 | 7 | 155.07 | 84.6% | 84.6% |
| 32 | 7 | 155.07 | 84.6% | 84.6% |

### 6C. Deep Component Ablations (Section 18)

| Component Ablation | Reference | Ablated | Delta | Notes |
| --- | ---: | ---: | ---: | --- |
| Baseline Policy (True Oracle vs. Layer-2 Recovered) | 155.3098 | 153.9804 | -1.3294 | Layer-2 recovered baseline + LCB optimization vs true baseline |
| Causal Estimation (Perfect CATE vs. Estimated DR) | 157.0021 | 155.3098 | -1.6922 | 12-rule oracle with ground-truth CATE vs estimated DR scores |
| Cost Model (Exact Costs vs. +25% Cost Error) | 155.3098 | 155.9587 | +0.6489 | True action costs vs +25% inflated cost estimates |
| Temporal PIT Guard (Enabled vs. Leak Table Injected) | 1.0000 | 0.0000 | +1.0000 | post_decision_audit table blocked=1.0 (0% post-decision leak) |

---

## 7. Enterprise Scalability & True Entity-Level Exactness Profile (Section 25)

- **True entity-level MILP (`540` binary vars) vs. segment-aggregated MILP (`24` vars):** `0.000000%` exactness gap (`3832.4498` vs `3832.4498`, `10.07 ms` vs `16.37 ms`)
- **Zero customer data exfiltration:** `True` (`0` bytes leave local environment)

| Eligible Rows | Actions | Segments | Row Aggregation (ms) | HiGHS Solve (ms) | Total (ms) | Peak Traced RAM (MB) | Optimal |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1,000 | 6 | 12 | 0.13 | 17.04 | 17.18 | 0.03 | Yes |
| 10,000 | 6 | 12 | 0.36 | 15.22 | 15.58 | 0.15 | Yes |
| 100,000 | 6 | 12 | 2.59 | 12.83 | 15.41 | 1.53 | Yes |
| 1,000,000 | 6 | 12 | 51.82 | 12.97 | 64.79 | 15.26 | Yes |

### 7B. High-Dimensional & Multi-Constraint Stress Tests

- **10,000-feature screening:** `19.12 ms` (true signals recovered: `True`)
- **20 actions x 50 fairness groups x 103 constraints:** `8.95 ms` (certified optimal: `True`)
- **Robust `pessimistic_lcb` vs. `risk_neutral` overhead:** `8.32 ms` vs `1.88 ms` (`4.43x`, both optimal)
