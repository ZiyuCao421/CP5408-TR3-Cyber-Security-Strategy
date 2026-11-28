# Next-stage research task specification

**Target:** Case Study V2.0 and reproducible supporting materials. **Status:** planned unless explicitly marked reproduced. Sequence is dependency-based, not a promised delivery schedule.

## 1. Work packages and acceptance criteria

| ID | Priority | Work package | Method / tool | Deliverable | Acceptance criteria |
|---|---|---|---|---|---|
| WP01 | P0 | Verify source facts and references | Documentary research | evidence_register.csv, source notes | Every material claim has source, date, relevance, limitations; treaty and IANA status dated; distinguish video summary from primary evidence |
| WP02 | P0 | Define goals and evaluation gates | GQM, COBIT, ISO risk criteria | methodology.md, gqm_metrics.csv | Each metric traces to a question and decision; thresholds approved or labelled assumptions; no numeric zero for missing values |
| WP03 | P0 | Repair Claude model | Python + NB01 | risk_inputs.csv, control_register.csv, model.py, NB01 | Original baseline reproduced; corrected model separated; recurrent events, conditional migration, tail rule, credit and bounds tested |
| WP04 | P0 | Business dependency and BIA | Python NetworkX + NB02 | domain_assets.csv, dependency_edges.csv, BIA table | Model AND/OR dependencies, shared failure and administration versus resolution; identify all assumed edges |
| WP05 | P1 | Continuity validation | Controlled local test + NB02 | continuity_tests.csv, recovery plots | Define test conditions, repeated trials, RTO and pass criteria; record actual observations separately from simulation |
| WP06 | P0 | Reputation and ethics | Documentary / qualitative stakeholder analysis | stakeholder_register.csv, PR playbook | Multiple viewpoints, verified statements, explicit gaps; no invented survey or assumed community consensus |
| WP07 | P0 | All registrars/TLD governance | Case research + audit checklist | supplier_register.csv, procurement gate | Registry/registrar distinctions, verified registrar-level case, legal applicability, evidence of controls, exit and exception process |
| WP08 | P1 | Strategic economics | Python + NB03 | cost_scenarios.csv, strategy_results.csv | No double counting, same horizon/units, TCO and risk mean; threshold and structural sensitivity; unknown cost stays unknown |
| WP09 | P1 | Governance metrics | Python + NB04 | metric_results.csv, evidence dashboard | Trace each KPI/KRI to source and owner; current vs target state separated; independent approval process |
| WP10 | P0 | Integrate final report | Writing + exported figures | Case_Study_V2.0.docx/PDF | All three questions answered explicitly; figures referenced, units/assumptions clear; IEEE references checked; final assessment format followed |

```mermaid
flowchart TD
 W1[WP01 Evidence] --> W2[WP02 Criteria]
 W2 --> W3[WP03 Model repair]
 W2 --> W4[WP04 BIA]
 W1 --> W6[WP06 PR research]
 W1 --> W7[WP07 Supplier governance]
 W4 --> W5[WP05 Continuity tests]
 W3 --> W8[WP08 Economics]
 W5 --> W8
 W6 --> W9[WP09 Governance metrics]
 W7 --> W9
 W2 --> W9
 W8 --> W10[WP10 Final report]
 W9 --> W10
```

## 2. Notebook and Python contracts

| Notebook | Inputs | Computation | Visual outputs | Mandatory checks |
|---|---|---|---|---|
| NB01 Risk Modelling | risk_inputs.csv, evidence_register.csv, control_register.csv | Original reproduction, corrected conditional expected loss, recurrent frequency, parameter uncertainty, residual states | Risk interval forest plot, labelled ordinal heatmap, sensitivity tornado | Bounds, missingness, conditional timing, no duplicated losses, full tail classification, both credit limits, seed repeatability |
| NB02 Dependency & BIA | domain_assets.csv, dependency_edges.csv, continuity_tests.csv | Graph reachability with AND/OR logic, failure scenarios, descriptive recovery statistics | Dependency graph, common-mode failure chart, recovery distributions | Registrar outage not automatically DNS failure; no invented experimental results; baseline and trial conditions recorded |
| NB03 Strategy & Economics | strategy_parameters.csv, cost_scenarios.csv, NB01/NB02 outputs | A–D comparisons, expected cost and break-even, parameter and structural sensitivity, adaptive policy scenarios | Paired comparison, cost boundary, scenario ranking | Mandatory gates first, costs disjoint from losses, same horizon, common random draws, no unsupported winning probabilities |
| NB04 Metrics & Governance | gqm_metrics.csv, evidence_register.csv, supplier_register.csv, control_register.csv | Evidence coverage, missingness, control verification, procurement gates | Evidence coverage and current/target gap charts | Unknown != fail != pass; denominator and provenance explicit; no fabricated supplier audit |

Use a shared Python module for model logic, notebooks for explanation and visual output. Keep raw evidence immutable. Every exported plot should include units, source/assumption label and model version. Prefer SVG and PNG. Save environment versions, seed, inputs and output hashes. Execute notebooks top-to-bottom in a clean environment before claiming completion.

## 3. Minimum data schema

- `evidence_register.csv`: evidence_id, claim, source_url, source_date, accessed_date, source_type, grade, applicability, limitation, verification_status.
- `risk_inputs.csv`: risk_id, event_definition, horizon_years, probability_or_frequency_type, low, mode, high, loss_unit, loss_low, loss_mode, loss_high, evidence_ids, assumption_flag.
- `control_register.csv`: control_id, risk_id, affected_variable, effect_low, effect_mode, effect_high, evidence_grade, verification_status, test_id, owner.
- `domain_assets.csv`: asset_id, business_service, owner, tld, registry, registrar, dns_provider, criticality, rto_minutes, evidence_id.
- `dependency_edges.csv`: source, target, dependency_group, logic, evidence_id, assumption_flag.
- `continuity_tests.csv`: trial_id, scenario, architecture, recovery_seconds, success_count, request_count, environment, observed_or_simulated.
- `cost_scenarios.csv`: strategy, cost_category, year, currency, low, mode, high, source, overlaps_risk_loss.
- `gqm_metrics.csv`: goal_id, question_id, metric_id, definition, unit, target, actual, source, owner, frequency.

## 4. Definition of done

- [x] Original Claude script reproduced and hash checked.
- [x] Course methodology and three assignment questions integrated.
- [ ] Primary evidence and reference audit complete.
- [ ] Corrected model implemented, tested and independently reviewed.
- [ ] BIA and continuity test results collected or explicitly marked hypothetical.
- [ ] PR and supplier governance evidence complete.
- [ ] Strategy sensitivity and cost comparison executed.
- [ ] Final report figures exported and reconciled with data.
- [ ] Final assignment rubric and submission requirements checked.

Do not make Notebook completion a substitute for answering Q1–Q3. If primary data cannot be obtained, narrow conclusions to scenario-based analysis rather than manufacturing empirical evidence.
