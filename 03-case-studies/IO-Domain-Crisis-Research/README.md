# CP5408 .io — Sprint 1 research foundation
**Status:** draft methodology/data contract + executed NB04A; not a validated risk forecast.

Merge these folders into your existing `03case-study/` without overwriting original evidence. Review conflicts first. Read [scoring protocol](methodology/RISK_SCORING_STANDARD.md), [GQM](methodology/GQM_FRAMEWORK.md), [assumptions](methodology/MODEL_ASSUMPTIONS.md), [data dictionary](methodology/DATA_DICTIONARY.md).

```mermaid
flowchart LR
 E[Comparative evidence] --> D[Data contract]
 C[CP5408 GQM and BIA] --> D
 M[Claude legacy model] --> D
 D --> V[NB04A validation]
 V --> G{Evidence approved?}
 G -->|No| E
 G -->|Yes| N[NB01 + NB02]
 N --> S[NB03 strategy economics]
```

![Evidence status](figures/evidence_status.svg)

Run from this folder: `python src/original_model.py`, `python src/validation.py`, `python -m unittest discover -s tests -v`. Open `notebooks/NB04A_Evidence_Validation.ipynb` in Jupyter; dependencies in requirements.txt. The original script is preserved as a comparison; corrected model primitives are tested but no corrected ranking is released. 12 candidate risk records are blocked because quantitative inputs are unresolved. Evidence source claims are transcribed, not externally verified; course content inspected. Next: WP01 evidence audit, BIA, and parameter review; then NB01/NB02. Q1 stakeholder research can proceed in parallel. No live tests or repository push performed.

## Repository integration status

This upload includes methodology and data files. The original script and reproduction log are copied from the prior research workspace. NB04A, corrected model, validation script, tests, validation outputs and evidence-status figure have not yet been supplied to this repository; execution claims above describe the source package, not this checkout. Earlier materials remain in the numbered directories.
