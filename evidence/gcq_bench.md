# GCQ-Bench — 12-Dimension Non-Compensatory Engineering Scorecard

- **Generated (UTC):** `2026-12-13T07:34:12.257827+00:00`
- **Overall Verdict (Non-Compensatory):** **PASS** (`12/12` dimensions, `25/25` metrics)

## 12 Quality Dimensions

| Dimension | Status | Evidence |
| --- | --- | --- |
| `01_architecture` | **PASS** | 12/12 contracts, 0 cycles |
| `02_maintainability` | **PASS** | fmt=True lint=True vulture=True custom=True cycles=0 |
| `03_type_safety` | **PASS** | mypy strict 0 errors |
| `04_test_effectiveness` | **PASS** | 52/52 mutations killed + MC/DC green |
| `05_scientific_integrity` | **PASS** | 9 oracles, 10 numerical edges, 14 invariants |
| `06_security` | **PASS** | 13/13 zero-egress=0, 0 P0/P1 blockers, permissive licenses |
| `07_reliability` | **PASS** | 16-mode fault injection |
| `08_reproducibility` | **PASS** | RunManifest + locked benchmark specs |
| `09_portability` | **PASS** | 10-behavior DuckDB+SQLite+Tier2 SQL matrix |
| `10_performance` | **PASS** | Developer-tier latency & heap budgets (non-slow; slow scale via nightly/benchmark) |
| `11_documentation` | **PASS** | SOT & OpenAPI sync OK, 17 ADRs, AGENTS.md |
| `12_release_integrity` | **PASS** | Wheel SLSA provenance + isolated wheel smoke + SBOM CI |

## 25 §32 Target Metrics

| Metric | Status |
| --- | --- |
| `M01_formatting_violations_eq_0` | **PASS** |
| `M02_unapproved_lint_violations_eq_0` | **PASS** |
| `M03_core_type_checking_errors_eq_0` | **PASS** |
| `M04_architecture_contract_violations_eq_0` | **PASS** |
| `M05_circular_module_dependencies_eq_0` | **PASS** |
| `M06_dead_production_code_eq_0` | **PASS** |
| `M07_critical_approval_mcdc_100pct` | **PASS** |
| `M08_critical_domain_mutation_100pct` | **PASS** |
| `M09_known_critical_invariant_failures_eq_0` | **PASS** |
| `M10_compiler_semantic_mismatches_eq_0` | **PASS** |
| `M11_hard_financial_constraint_violations_eq_0` | **PASS** |
| `M12_unauthorized_approval_acceptance_eq_0` | **PASS** |
| `M13_unexpected_outbound_connections_eq_0` | **PASS** |
| `M14_unresolved_critical_security_findings_eq_0` | **PASS** |
| `M15_committed_secrets_scan_configured` | **PASS** |
| `M16_undeclared_production_deps_eq_0` | **PASS** |
| `M17_unapproved_dependency_licenses_eq_0` | **PASS** |
| `M18_supported_env_wheel_smoke_100pct` | **PASS** |
| `M19_approved_artifact_integrity_failures_eq_0` | **PASS** |
| `M20_locked_benchmark_regressions_eq_0` | **PASS** |
| `M21_fault_injection_recovery_100pct` | **PASS** |
| `M22_release_artifact_slsa_provenance_present` | **PASS** |
| `M23_sbom_generation_workflow_present` | **PASS** |
| `M24_critical_architecture_docs_and_adrs_present` | **PASS** |
| `M25_openapi_frontend_contract_in_sync` | **PASS** |
