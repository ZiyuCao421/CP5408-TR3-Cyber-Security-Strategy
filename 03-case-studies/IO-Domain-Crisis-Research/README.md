# CP5408 .io — Sprint 1 research foundation
**Status:** draft 02_Methodology/data contract + executed NB04A; not a validated risk forecast.

Numbered directories are the canonical research structure. Read [scoring protocol](02_Methodology/RISK_SCORING_STANDARD.md), [GQM](02_Methodology/GQM_FRAMEWORK.md), [assumptions](02_Methodology/MODEL_ASSUMPTIONS.md), [data dictionary](02_Methodology/DATA_DICTIONARY.md).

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

![Evidence status](05_Visualisations/evidence_status.svg)

Run from this folder: `python 03_Notebooks/src/original_model.py`, `python 03_Notebooks/src/validation.py`, `python -m unittest discover -s 03_Notebooks/tests -v`. Open `03_Notebooks/NB04A_Evidence_Validation.ipynb` in Jupyter; dependencies in 03_Notebooks/requirements.txt. The original script is preserved as a comparison; corrected model primitives are tested but no corrected ranking is released. 12 candidate risk records are blocked because quantitative inputs are unresolved. Evidence source claims are transcribed, not externally verified; course content inspected. Next: WP01 evidence audit, BIA, and parameter review; then NB01/NB02. Q1 stakeholder research can proceed in parallel. Historical Sprint 1 baseline; directory migration does not imply Sprint 2A parameter validation.

## Structure
- [Evidence and data](01_Evidence/)
- [Methodology](02_Methodology/)
- [Notebooks, code and tests](03_Notebooks/)
- [Results](04_Results/)
- [Visualisations](05_Visualisations/)
- [Reports](06_Report/)
- [Archive](07_Archive/)

[Sprint 2A evidence report](06_Report/SPRINT2A_REPORT.md) records the next research checkpoint; CSV and validator upgrades are pending. Historical notebooks and original checksum manifest are retained in the archive.
