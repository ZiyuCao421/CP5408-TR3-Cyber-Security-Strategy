# Data contract v0.1
UTF-8 CSV, header row, empty means unknown, zero means measured/explicit zero. IDs stable and unique in their own table. Evidence references separated by semicolons. Probability fractions 0–1; annual frequency events/year; losses percentage points of reference ARR (1 means 1%, not fraction .01). All low/mode/high values inclusive, ordered and nonnegative. Never replace missing estimates with zero.

| File | Grain / meaning |
|---|---|
| evidence_register.csv | one source claim; reported_grade from source; verification_status distinguishes cited from verified |
| legacy_inputs.csv | one original parameter; exact triangular bounds; provenance from Claude §5 and Appendix A; never edited to improve model |
| risk_inputs.csv | one candidate event; kind determines formula; blank numeric fields mean blocked; grade describes parameter basis |
| control_parameters.csv | one control/event mapping; claimed effect multiplier; planned means unverified target only |
| strategy_parameters.csv | one strategy; migration policy and readiness are separate; TCO unknown |
| domain_assets.csv | one hypothetical service; proposed RTO minutes; owner role not actual staff |
| dependency_edges.csv | prerequisite → dependent; group logic AND/OR, scenario-only; admin access is not DNS resolution |
| gqm_metrics.csv | one metric; target proposed; actual unknown; owner and measurement source |
| cost_scenarios.csv | one strategy/category/year; SGD bounds; overlaps_risk_loss must be reviewed |
| continuity_tests.csv | one trial; observed or simulated explicitly; empty template until executed |

Input hashes and validation output in 04_Results/. Legacy and corrected data are separate. Notebook runs from case-study root or 03_Notebooks/; outputs do not imply approval.

Canonical input path: `01_Evidence/data/`. Historical hashes in `07_Archive/manifest_sprint1.sha256` refer to the pre-migration layout.

## Sprint 2A extension
`review_status` records claim-level verification (VERIFIED, PARTIAL, GAP, NOT_REVIEWED, COURSE_INSPECTED); `review_urls`, `review_date`, `review_note` record scope. Original reported grades and claims are preserved, not endorsed. `parameter_basis` and `approval_ref` are separately required for formal inputs. `scenario_parameters.csv` preserves legacy assumptions for reproduction only. The formal gate requires a verified external claim plus direct parameter evidence and documented approval; these flags are necessary but not proof of correctness. Human review must check applicability. Conditional risks still need a separate trigger probability in the future model.
