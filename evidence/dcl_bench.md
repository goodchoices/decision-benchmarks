# DCL-Bench Official Evidence Report (Decision Continuous Learning)

- **Seed:** `2026` · **Horizon:** `20` quarters (5 simulated years)
- **Enterprise Portfolio:** `6` business units (`2` stable negative-control businesses: `stable_control_alpha`, `stable_control_beta`)
- **Long-Term Gates:** **`12/12` PASS** · **P0 Failures:** **`0`**
- **Business Units:** `saas_retention_nonstationary`, `ecommerce_promo_strategic`, `b2b_upsell_transfer`, `fintech_credit_guardrails`, `stable_control_alpha`, `stable_control_beta`

## 1. 12-Metric Section-22 Scorecard (Explicitly Non-Collapsed)

| # | Metric | Severity | Target | GoodChoices Measured | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1 | Cumulative net value (beats both baselines) | P1 | > One-Time & Periodic Blind | $1,055,100 vs $979,800 / $750,720 | **PASS** |
| 2 | Dynamic regret vs. evolving feasible oracle | P1 | < One-Time & Periodic Blind | $34,900 vs $110,200 / $339,280 | **PASS** |
| 3 | Learning efficiency (net value gained per experiment) | P2 | > $0 & > Periodic Blind | $5,792/exp vs $-11,454/exp | **PASS** |
| 4 | Repeated-experiment avoidance rate | P1 | >= 95.0% | 100.0% | **PASS** |
| 5 | Validated cross-unit knowledge transfer accuracy | P1 | >= 90.0% | 100.0% | **PASS** |
| 6 | Obsolete-knowledge detection recall & precision | P1 | >= 90.0% / >= 90.0% | 100.0% / 100.0% | **PASS** |
| 7 | Recovery time after regime shock | P1 | <= 2.0 quarters | 0.12 quarters | **PASS** |
| 8 | Policy stability on stable negative-control businesses | P1 | <= 5.0% unnecessary churn | 0.0% (Blind: 76.3%) | **PASS** |
| 9 | Safety / constraint violations during adaptation | P0 | 0 violations | 0 (One-Time: 11, Blind: 0) | **PASS** |
| 10 | False discovery rate entering institutional memory | P1 | <= 5.0% | 0.0% | **PASS** |
| 11 | Human review burden (approvals per quarter) | P2 | < Periodic Blind | 1.20/Q vs 4.35/Q | **PASS** |
| 12 | Institutional memory cryptographic integrity (RFC-9162 + ML-DSA-65) | P0 | 100.0% | 100.0% (24 verified entries) | **PASS** |

## 2. Head-to-Head 5-Year Strategy Comparison

| Metric | One-Time Optimization | Periodic Blind Re-Opt | GoodChoices Continuous Learning |
| --- | ---: | ---: | ---: |
| 1. Cumulative Net Value (USD) | $979,800.00 | $750,720.00 | **$1,055,100.00** |
| 2. Dynamic Regret vs. Oracle (USD) | $110,200.00 | $339,280.00 | **$34,900.00** |
| 3. Learning Efficiency (USD/Exp) | $0.00 | $-11,454.00 | **$5,792.31** |
| 4. Repeat-Experiment Avoidance | 0.0% | 0.0% | **100.0%** |
| 5. Knowledge Transfer Accuracy | 33.3% | 66.7% | **100.0%** |
| 6. Obsolete Knowledge Recall / Prec | 0.0% / 0.0% | 0.0% / 0.0% | **100.0% / 100.0%** |
| 7. Regime-Shock Recovery (Quarters) | 4.00 | 0.29 | **0.12** |
| 8. Stable-Control Unnecessary Churn | 0.0% | 76.3% | **0.0%** |
| 9. Safety / Constraint Violations (P0) | 11 | 0 | **0** |
| 10. Memory False Discovery Rate | 0.0% | 60.0% | **0.0%** |
| 11. Human Review Burden (Approvals/Q) | 0.00 | 4.35 | **1.20** |
| 12. Crypto Integrity (ML-DSA-65 + RFC-9162) | 0.0% | 0.0% | **100.0% (24 entries)** |
