# CP5408 | Cyber Security Strategy, Governance and Risk Management

**Academic portfolio and applied cybersecurity research**  
Master of Information Technology (Artificial Intelligence) · James Cook University Singapore  
Author: [Ziyu Cao](https://github.com/ZiyuCao421)

## Overview

This repository documents the application of cybersecurity strategy, governance and risk management to organisational and technology-dependent business problems. It connects course concepts with case-based research, quantitative modelling, evidence evaluation, visual analytics and strategic decision-making.

Rather than treating cybersecurity as a purely technical problem, the portfolio examines how security risks affect business continuity, financial exposure, stakeholder trust, accountability and long-term organisational strategy.

## Featured projects

### 01 — Cybersecurity Strategy for DJI's Commercial Drone Delivery Ecosystem

An applied organisational risk assessment focusing on the DJI FlyCart 30 and DeliveryHub platform. The project connects aviation and cloud-service dependencies with information assurance, risk ownership, treatment economics, strategic objectives and an implementation roadmap.

| Deliverable | Description |
| --- | --- |
| [Assessment report](01-assessments/assessment-1-dji/deliverables/CP5408_A1_DJI_Report_ZiyuCao.docx) | Organisational risk assessment and cybersecurity strategy |
| [Analysis notebook](01-assessments/assessment-1-dji/analysis/CP5408_A1_DJI_Risk_Analysis_Completed.ipynb) | ALE, residual exposure, treatment economics and visualisations |
| [Project documentation](01-assessments/assessment-1-dji/README.md) | Scope, weekly development, assumptions and methodology |

### 02 — The .io Domain Name Crisis: Strategic Risk and Business Continuity

A comparative case study examining the geopolitical, ethical, governance and operational uncertainty associated with dependence on the `.io` country-code top-level domain (ccTLD).

The research connects historical domain cases, the Chagos sovereignty context, DNS and identity dependencies, scenario-based exposure estimates, migration economics and registrar governance. It investigates how a technology company could manage domain concentration risk without assuming that retirement of `.io` is inevitable.

| Deliverable | Description |
| --- | --- |
| [Assessment report](03-case-studies/CP5408_A2_IO_ZiyuCao.docx) | Strategic case-study report |
| [Board briefing](03-case-studies/IO_Domain_Board_Briefing.docx) | Executive-facing decision material |
| [Research workspace](03-case-studies/IO-Domain-Crisis-Research/) | Evidence, methodology, notebooks, results and report development |
| [Computational closure](03-case-studies/IO-Domain-Crisis-Research/06_Report/CHECKPOINT_05_Computational_Closure.md) | Accepted computational scope, findings and limitations |
| [Report figures](03-case-studies/IO-Domain-Crisis-Research/05_Visualisations/report_figures/) | Evidence, exposure, continuity, economics and governance visualisations |

#### Research workflow

```mermaid
flowchart TD
    A[Comparative cases and evidence] --> B[Evidence review and data contract]
    B --> C[Risk scenarios and uncertainty]
    B --> D[Dependency and continuity analysis]
    C --> E[Strategic options and cost analysis]
    D --> E
    E --> F[Governance, GQM and assurance]
    F --> G[Report and executive decision support]
```

#### Computational research

| Notebook | Research focus |
| --- | --- |
| [NB04A](03-case-studies/IO-Domain-Crisis-Research/03_Notebooks/NB04A_V2.0_Sprint2A_Executed.ipynb) | Evidence validation and input readiness |
| [NB01](03-case-studies/IO-Domain-Crisis-Research/03_Notebooks/NB01_V2.0_Sprint2B_Executed.ipynb) | Scenario exposure and parameter sensitivity |
| [NB02](03-case-studies/IO-Domain-Crisis-Research/03_Notebooks/NB02_V1.0_Sprint3_Executed.ipynb) | Service dependencies and continuity stress scenarios |
| [NB03](03-case-studies/IO-Domain-Crisis-Research/03_Notebooks/NB03_V1.0_Sprint4_Executed.ipynb) | Strategy economics, break-even analysis and decision gates |
| [NB04B](03-case-studies/IO-Domain-Crisis-Research/03_Notebooks/NB04B_V1.0_Sprint5_Executed.ipynb) | GQM metrics, control assurance and supplier governance |
| [NB05](03-case-studies/IO-Domain-Crisis-Research/03_Notebooks/NB05_Report_Visualisation.ipynb) | Report visualisation |

#### Selected visualisations

| Risk and uncertainty | Strategic decision support |
| --- | --- |
| ![Parameter sensitivity](03-case-studies/IO-Domain-Crisis-Research/05_Visualisations/report_figures/F05_parameter_sensitivity.png) | ![Break-even analysis](03-case-studies/IO-Domain-Crisis-Research/05_Visualisations/report_figures/F09_break_even.png) |
| ![Service reachability](03-case-studies/IO-Domain-Crisis-Research/05_Visualisations/report_figures/F06_reachability.png) | ![Registrar and TLD lifecycle map](03-case-studies/IO-Domain-Crisis-Research/05_Visualisations/report_figures/F13_registrar_tld_lifecycle_map.png) |

*Figures illustrate the academic research scenarios and governance analysis; they are not measurements of a real enterprise.*

## Repository structure

```text
.
├── 01-assessments/
│   ├── assessment-1-dji/
│   └── assessment-2/           # A2 research plan
├── 02-weekly-practicals/
│   ├── week-01/ ... week-10/
│   └── case-studies/
├── 03-case-studies/
│   ├── CP5408_A2_IO_ZiyuCao.docx
│   ├── IO_Domain_Board_Briefing.docx
│   └── IO-Domain-Crisis-Research/
│       ├── 01_Evidence/
│       ├── 02_Methodology/
│       ├── 03_Notebooks/
│       ├── 04_Results/
│       ├── 05_Visualisations/
│       ├── 06_Report/
│       └── 07_Archive/
└── 04-resources/
```

| Area | Contents |
| --- | --- |
| [Assessments](01-assessments/) | Assessment 1 deliverables and Assessment 2 planning documentation |
| [Weekly practicals](02-weekly-practicals/) | Course learning, applied exercises and reflections; substantive material and prepared workspaces |
| [Case studies](03-case-studies/) | Assessment 2 report, board briefing and supporting research |
| [Resources](04-resources/) | Resource workspace |

## Methods and technical skills

| Domain | Methods |
| --- | --- |
| Risk management | Risk registers, qualitative prioritisation, ARO, SLE, ALE, residual risk and benefit-cost analysis |
| Evidence and uncertainty | Source registers, data contracts, explicit assumptions, scenario design and sensitivity analysis |
| Business continuity | Dependency mapping, service reachability and recovery-time stress scenarios |
| Strategic governance | GQM (Goal–Question–Metric), KPIs, stakeholder analysis, supplier assurance and escalation gates |
| Computational analysis | Python, Jupyter / Google Colab, CSV datasets, parameter sampling, visualisation and unit testing |

## Reproducing the research

Browse the notebooks directly on GitHub or open them in Jupyter or Google Colab. The .io research workspace preserves the input data, model code, test suite and selected outputs.

```bash
git clone https://github.com/ZiyuCao421/CP5408-TR3-Cyber-Security-Strategy.git
cd CP5408-TR3-Cyber-Security-Strategy/03-case-studies/IO-Domain-Crisis-Research
python -m pip install -r 03_Notebooks/requirements.txt
python -m unittest discover -s 03_Notebooks/tests -v
```

Consult the [methodology](03-case-studies/IO-Domain-Crisis-Research/02_Methodology/) and [checkpoint record](03-case-studies/IO-Domain-Crisis-Research/06_Report/CHECKPOINT_05_Computational_Closure.md) before interpreting results. Ready, executed and archived notebook versions are retained for traceability. Some later outputs are preserved within notebook cells rather than exported as standalone files.

## Evidence and research limitations

This is an academic portfolio, not an official security audit or a verified assessment of any organisation's internal systems.

- Publicly sourced evidence, course-provided synthetic data and hypothetical model assumptions must be distinguished.
- Numerical scenarios are illustrative; they are not empirically calibrated predictions or guarantees of future events.
- Domain retirement, migration outcomes, control effectiveness and supplier approval must not be inferred from simulated results.
- Historical development documents are retained for traceability; consult the report and later checkpoints for the more recent research state.

---
*CP5408 · Cyber Security Strategy, Governance and Risk Management*
