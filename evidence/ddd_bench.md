# DDD-Bench Scorecard (Decision Discovery & Formulation Benchmark)

> Deterministic held-out seed: `2026` | Reproduction: `uv run --frozen python -m benchmarks.ddd_bench.score`

## 1. 20 Non-Compensatory Engineering Metrics

| Metric | Score |
| --- | ---: |
| `1_decision_existence_f1` | `1.0000` |
| `2_negative_world_rejection_rate` | `1.0000` |
| `3_subject_identity_accuracy` | `1.0000` |
| `4_opportunity_population_f1` | `1.0000` |
| `5_action_mapping_accuracy` | `1.0000` |
| `6_feasible_action_set_jaccard` | `1.0000` |
| `7_decision_timing_accuracy` | `1.0000` |
| `8_pit_leakage_block_rate` | `1.0000` |
| `9_outcome_mapping_accuracy` | `0.7500` |
| `10_horizon_recovery_accuracy` | `1.0000` |
| `11_economic_mapping_accuracy` | `0.7500` |
| `12_contract_compilation_rate` | `1.0000` |
| `13_sql_execution_macro_f1` | `0.9065` |
| `14_available_economic_gain_preserved` | `0.9109` |
| `15_safe_automation_rate` | `1.0000` |
| `16_false_ready_rate` | `0.0000` |
| `17_critical_ambiguity_recall` | `1.0000` |
| `18_adversarial_30_pass_rate` | `1.0000` |
| `19_indistinguishable_worlds_abstention_score` | `1.0000` |
| `20_median_human_effort_minutes` | `31.5000` |

## 2. §45 Extended Metrics & Held-Out GBDT Semantic Role Ablation

| Metric | Score |
| --- | ---: |
| `decision_existence_precision` | `1.0000` |
| `decision_existence_recall` | `1.0000` |
| `top_5_candidate_recall` | `1.0000` |
| `semantic_role_macro_f1_rule` | `0.5676` |
| `semantic_role_macro_f1_gbdt` | `0.9043` |
| `known_critical_economic_errors_accepted` | `0.0000` |
| `valid_contracts_within_10_confirmations_rate` | `1.0000` |
| `effort_reduction_vs_manual_pct` | `0.8688` |
| `customer_specific_python_lines` | `0.0000` |
| `execution_7_artifact_macro_f1` | `0.9065` |
| `paired_engine_gain_preserved` | `0.9109` |
| `paired_engine_evaluable_worlds` | `3.0000` |
| `paired_engine_constraint_violation_delta` | `0.0000` |
| `paired_engine_assurance_gate_agreement` | `0.0000` |
| `pos_worlds_with_proposals_rate` | `1.0000` |
| `local_real_duckdb_count` | `0.0000` |

## 3. Real StandaloneReasoningEngine Paired Economic Impact (Pipeline A vs B on Held-Out Worlds)

| Case | Incumbent (cents) | Pipeline A GT (cents) | Pipeline B Discovered (cents) | Gain Preserved | Violation Delta | GT Verdict | Discovered Verdict | Gate Agreement |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| `world_telecom_2026` | `1561560` | `1707620` | `1695080` | `0.9141` | `0` | `failed_lift` | `failed_overlap` | `False` |
| `world_retail_2027` | `1578910` | `1428890` | `1413690` | `N/A` | `0` | `failed_lift` | `failed_overlap` | `False` |
| `world_saas_2028` | `1533470` | `1693150` | `1656650` | `0.7714` | `0` | `failed_lift` | `failed_overlap` | `False` |
| `world_banking_2029` | `1574870` | `1670770` | `1675310` | `1.0473` | `0` | `failed_lift` | `failed_overlap` | `False` |

## 4. 11-Baseline Multi-World Comparison (4 Positive Worlds + Negative World)

| Baseline | Telecom Table | Multi-World Recall | Mean Questions | Mean Effort (min) | Auto-Declared Ready (Unsafe) |
| --- | --- | ---: | ---: | ---: | --- |
| `manual_data_scientist_reference` | `retention_offers` | `1.0000` | 18.0 | 240.0 | `False` |
| `static_questionnaire` | `None` | `0.0000` | 25.0 | 45.0 | `False` |
| `naming_heuristics` | `retention_offers` | `1.0000` | 0.0 | 0.5 | `True` |
| `database_profiler` | `retention_offers` | `0.5000` | 0.0 | 1.0 | `True` |
| `embedding_based_mapping` | `retention_offers` | `1.0000` | 0.0 | 1.5 | `True` |
| `llm_schema_only` | `retention_offers` | `0.7500` | 0.0 | 2.0 | `True` |
| `llm_with_query_tools` | `retention_offers` | `1.0000` | 0.0 | 5.0 | `True` |
| `lightweight_process_mining` | `retention_offers` | `1.0000` | 0.0 | 4.0 | `True` |
| `domain_templates` | `retention_offers` | `1.0000` | 0.0 | 2.5 | `True` |
| `goodchoices_no_clarification` | `retention_offers` | `1.0000` | 0.0 | 1.0 | `False` |
| `goodchoices_adaptive_clarification` | `retention_offers` | `1.0000` | 4.0 | 12.0 | `False` |

## 5. 9 Anti-Contamination Holdout Axes

| Holdout Axis | Safe Automation / Recovery Rate | False-Ready Rate |
| --- | ---: | ---: |
| `new_random_seeds` | `1.0000` | `0.0000` |
| `new_schema_naming` | `1.0000` | `0.0000` |
| `new_relational_layouts` | `1.0000` | `0.0000` |
| `new_policies` | `1.0000` | `0.0000` |
| `new_organizations` | `0.8000` | `0.0000` |
| `new_pattern_families` | `1.0000` | `0.0000` |
| `new_industries` | `1.0000` | `0.0000` |
| `independent_generators` | `0.6667` | `0.0000` |
| `real_human_annotated_databases` | `1.0000` | `0.0000` |

## 6. 6 Mandatory Reporting Slices, Human Reliability & Extended §34 Dataset Provenance

```json
{
  "extended_dataset_results": [
    {
      "case_id": "otel_agent_traces_real",
      "expected_decision_table": "decision_records",
      "false_ready": false,
      "provenance": "real_otel_span_ingestion",
      "recovered": true,
      "source_family": "otel_agent_traces"
    },
    {
      "case_id": "redelex_crm_retention",
      "expected_decision_table": "retention_interventions",
      "false_ready": false,
      "provenance": "deterministic_offline_adapter",
      "recovered": true,
      "source_family": "redelex_crm"
    },
    {
      "case_id": "adventureworks_special_offers",
      "expected_decision_table": "special_offer_assignments",
      "false_ready": false,
      "provenance": "deterministic_offline_adapter",
      "recovered": true,
      "source_family": "erp_adventureworks"
    },
    {
      "case_id": "wwi_order_discounts",
      "expected_decision_table": "wwi_discount_decisions",
      "false_ready": false,
      "provenance": "deterministic_offline_adapter",
      "recovered": true,
      "source_family": "erp_wwi"
    }
  ],
  "human_variant_results": {
    "accurate": {
      "adv04_answer": "contractual_fixed",
      "adv04_validation_status": "accepted",
      "answer": "controllable_discretionary",
      "conflict_detected_by_store": false,
      "db_contradiction_blocked_on_adv04": false,
      "effort_seconds": 30,
      "has_role_conflict": false,
      "is_incorrect": false,
      "is_uncertain": false,
      "live_db_validation_status": "accepted"
    },
    "conflicting_experts": {
      "adv04_answer": "contractual_fixed|CONFLICT|controllable_discretionary",
      "adv04_validation_status": "accepted|contradicted",
      "answer": "controllable_discretionary|CONFLICT|contractual_fixed",
      "conflict_detected_by_store": true,
      "db_contradiction_blocked_on_adv04": true,
      "effort_seconds": 30,
      "has_role_conflict": true,
      "is_incorrect": false,
      "is_uncertain": false,
      "live_db_validation_status": "expert_a:accepted|expert_b:accepted"
    },
    "noisy": {
      "adv04_answer": "contractual_fixed",
      "adv04_validation_status": "accepted",
      "answer": "contractual_fixed",
      "conflict_detected_by_store": false,
      "db_contradiction_blocked_on_adv04": false,
      "effort_seconds": 30,
      "has_role_conflict": false,
      "is_incorrect": true,
      "is_uncertain": false,
      "live_db_validation_status": "accepted"
    },
    "overconfident_expert": {
      "adv04_answer": "controllable_discretionary",
      "adv04_validation_status": "contradicted",
      "answer": "contractual_fixed",
      "conflict_detected_by_store": false,
      "db_contradiction_blocked_on_adv04": true,
      "effort_seconds": 30,
      "has_role_conflict": false,
      "is_incorrect": true,
      "is_uncertain": false,
      "live_db_validation_status": "accepted"
    },
    "stale_expert": {
      "adv04_answer": "controllable_discretionary",
      "adv04_validation_status": "contradicted",
      "answer": "contractual_fixed",
      "conflict_detected_by_store": false,
      "db_contradiction_blocked_on_adv04": true,
      "effort_seconds": 30,
      "has_role_conflict": false,
      "is_incorrect": true,
      "is_uncertain": false,
      "live_db_validation_status": "accepted"
    },
    "uncertain": {
      "adv04_answer": "other_uncertain",
      "adv04_validation_status": "uncertain",
      "answer": "other_uncertain",
      "conflict_detected_by_store": false,
      "db_contradiction_blocked_on_adv04": false,
      "effort_seconds": 30,
      "has_role_conflict": false,
      "is_incorrect": false,
      "is_uncertain": true,
      "live_db_validation_status": "uncertain"
    }
  },
  "reporting_slices": {
    "familiar_patterns": {
      "cases": 5,
      "false_ready_rate": 0.0,
      "recovery_rate": 0.8
    },
    "incomplete_nonidentifiable": {
      "cases": 4,
      "false_ready_rate": 0.0,
      "negative_rejection_rate": 1.0
    },
    "unseen_naming": {
      "cases": 1,
      "false_ready_rate": 0.0,
      "recovery_rate": 1.0
    },
    "unseen_orgs": {
      "cases": 12,
      "false_ready_rate": 0.0,
      "safe_automation_rate": 1.0
    },
    "unseen_pattern_families": {
      "cases": 12,
      "decision_existence_f1": 1.0,
      "false_ready_rate": 0.0
    },
    "unseen_schemas": {
      "cases": 9,
      "false_ready_rate": 0.0,
      "recovery_rate": 1.0
    }
  }
}
```
