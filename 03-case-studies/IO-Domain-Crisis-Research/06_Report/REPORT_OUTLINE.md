# Case Study V2.0 — proposed outline

**Legend:** DOC = documentary/qualitative research and report writing; NB = executable Notebook; PY = reusable Python code; TEST = controlled technical validation; SVG = explanatory diagram. All computational work below is planned, except original-model reproduction.

| Section | Research content | Method | Computational / visual output |
|---|---|---|---|
| Executive summary | Problem, findings, three-pillar policy and limitations | DOC | Research organisation SVG |
| 1. Context and objectives | Hypothetical SaaS, scope, risk appetite, assignment questions | DOC, GQM, COBIT | Goal cascade Mermaid |
| 2. Comparative case analysis | .io/.su/.yu/.tv/.amazon; verified registrar-level case | DOC | Case-to-risk traceability table, timeline SVG |
| 3. Methodology | EGDR lens; EDRS integration; source grades; risk criteria; data scale | DOC + NB04/PY | Evidence completeness dashboard; methodology flowchart |
| 4. Risk assessment | R1a/R1b conditional timing, recurrent risks, R3/R6 split, registrar risks, control credit | NB01/PY | Baseline vs current vs target risk; interval plot, ordinal matrix, uncertainty analysis |
| 5. Q1 — Public relations | Stakeholder needs, ethics, fact verification, PR-B + PR-C, escalation | DOC + optional NB04 | Stakeholder map, playbook Mermaid, GQM table; only actual documented metrics charted |
| 6. Q2 — Domain control | Baseline controls, A–D, adaptive standby and migration triggers | DOC + NB01/NB02/NB03/PY/TEST | Dependency graph, RTO tests, scenario comparison, TCO break-even, decision boundary |
| 7. Q3 — All registrars/TLDs | Supplier risk, procurement gates, lifecycle, common-mode failure | DOC + NB02/NB04/PY | Dependency graph, verified supplier audit dashboard, lifecycle diagram |
| 8. Implementation and assurance | Three lines, RMF, CSF 2.0, ownership, authorisation, KPI/KRI | DOC + NB04 | Roadmap, current/target profile, metric dashboard |
| 9. Limitations and conclusion | Conditional results, validity threats, direct answers to assignment | DOC | No additional numerical model required |
| References / appendices | IEEE, source register, assumptions, computational reproducibility | DOC + PY | Input/output manifests and links |

## Computational boundaries

- **NB01:** estimates financial exposure under stated assumptions, not geopolitical probabilities inferred from history alone.
- **NB02:** models business dependencies and reports observed technical test results only where tests were actually run.
- **NB03:** compares feasible strategies after mandatory gates; no arbitrary single score is needed. Distinguish migration timing from standby readiness.
- **NB04:** checks evidence, GQM and governance metrics, not ethical worth or community sentiment as a single number.

## Proposed integration into repository

```text
03case-study/
  evidence/                  # existing source material, preserve
  stage-report/              # this package
  methodology/               # planned criteria and assumptions
  data/                      # planned structured input CSVs
  notebooks/                 # planned NB01–NB04
  src/                       # planned shared Python logic and tests
  results/                   # planned executed CSV outputs
  figures/                   # planned final figures
  report/                    # planned final Word/PDF
```

This is a suggested structure only; no repository was inspected or modified. Existing naming conventions take precedence. Final formal submission remains a single Word/PDF if required by the specification.
