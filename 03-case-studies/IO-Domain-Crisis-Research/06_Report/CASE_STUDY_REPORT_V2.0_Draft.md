# Beyond the .io Domain Crisis: Strategic Cybersecurity Governance and Organisational Resilience

**CP5408 — Assignment 2, Option 3 | Research draft V2.0 | 29 November 2026**

**Draft status:** integrated research manuscript for student review, not a submission-ready or independently audited report. References require final direct-source verification. All enterprise parameters are hypothetical.

## Executive summary

The uncertainty surrounding the .io country-code top-level domain (ccTLD) illustrates a strategic cybersecurity problem: organisations depend on external governance institutions for the continued control of digital infrastructure. A political or institutional change can expose a domain-dependent business to reputational pressure, registration restrictions and service interruption even when its internal technical systems remain secure. This study considers an international software-as-a-service (SaaS) company with low tolerance for prolonged disruption and moderate tolerance for planned resilience expenditure.

The analysis combines documentary case research, the CP5408 risk and governance concepts, and reproducible scenario experiments. It distinguishes domain existence, effective control and legitimacy. Six executed notebook versions examine evidence quality, conditional retirement timing, expected-loss mechanisms, service dependencies, economic trade-offs and governance assurance. The evidence audit identifies 21 records but blocks all 12 formal risk inputs; the numerical experiments are therefore illustrative rather than calibrated predictions. A four-architecture dependency experiment demonstrates that an alternate namespace is insufficient when DNS dependencies remain shared or clients cannot use the alternative. A partial economic experiment identifies conditions under which readiness investment may be justified, without establishing a universally optimal strategy.

The recommended approach is to strengthen existing domain controls immediately, combine verified public communications with meaningful stakeholder engagement, and build independently recoverable alternative-domain capability. Migration timing should be determined by documented policy, ethical and business-continuity triggers. An enterprise-wide registrar governance policy should apply to all TLDs, subject to their actual legal and contractual rules. Leadership must authorise residual risk only after evidence-based legal, security and continuity gates have been addressed.

## 1. Introduction and strategic context

### 1.1 Problem definition

Domain names connect customers, employees and automated systems to applications, email and authentication infrastructure. They are therefore business dependencies rather than merely marketing assets. The .io ccTLD is associated with the British Indian Ocean Territory, although its commercial attraction in technology markets also reflects the computing abbreviation I/O. The UK and Mauritius signed an agreement concerning the Chagos Archipelago on 22 May 2025 [1]. Signing alone does not establish entry into force or a change to the DNS root. ICANN has explained that jurisdictional changes could affect accountability and that retirement depends on relevant eligibility decisions [2].

The strategic concern is that a business may face pressure over its association with a controversial namespace, restrictions on registration or renewal, or eventual loss of access. These mechanisms must be separated. Treating every political development as an imminent technical outage would encourage unnecessary migration; ignoring governance uncertainty would leave the organisation unprepared.

### 1.2 Organisational assumptions and objectives

The case assumes a hypothetical international SaaS enterprise using .io for identity, production APIs, its customer portal, corporate email and marketing. The CISO is responsible for developing a strategy for board consideration. Critical identity and API services have low tolerance for interruption, while planned investment is acceptable where justified. The enterprise is not a surveyed company and no actual financial, operational or supplier records were provided.

The three strategic questions are: (Q1) how to prepare for public-relations backlash; (Q2) how to mitigate loss of control over .io domains; and (Q3) how to protect all enterprise domains from registrar security and governance failures. The objective is a defensible, measurable policy, not a prediction of the date of .io retirement.

## 2. Comparative case analysis

The proposed external governance dependency risk (EGDR) lens describes exposure arising when control of a business-critical asset depends on institutions outside the firm's authority. It is a study-specific analytical label, not a published standard. Three dimensions are distinguished: existence of the namespace, effective organisational control of registered names, and legitimacy of the arrangements under which those names operate.

| Case | Documentary finding | Strategic implication |
|---|---|---|
| .io | ICANN describes conditional eligibility and accountability pathways [2]; IANA lists the delegation [3]. | Monitor governance and prepare alternative access without assuming immediate removal. |
| .su | IANA continues to list the .su delegation [3]. | Continued root-zone presence does not demonstrate permanent eligibility, unrestricted registration or stable governance. |
| .yu | IANA records removal from the root on 1 April 2010 [4]. | Namespace retirement is a documented possibility; migration capability must precede loss. |
| RegisterFly | ICANN issued an accreditation termination notice in March 2007 [5]. | Registrar-level disruption can occur independently of TLD retirement; maintain recovery and exit arrangements. |

These cases do not constitute a statistical sample from which to calculate a retirement probability. RegisterFly concerns an ICANN-accredited registrar and must not be treated as a universal ccTLD contractual mechanism. The current .su identity-registration rules, historical aggregate retirement counts and precise royalty flows were not sufficiently verified for release. The .tv and .amazon cases considered during exploratory research are omitted from the principal comparison to keep the argument focused on supported facts.

The ICANN retirement policy establishes a normal five-year transition from retirement notice, with provision for a justified extension of up to five additional years [6], [7]. Earlier agreed retirement may also be possible. Consequently the date of a political announcement cannot be substituted for the date of formal notice, and a normal transition cannot be regarded as a guaranteed grace period.

## 3. Research methodology and decision criteria

The study integrates comparative mechanisms, CP5408 risk and governance methods [8], and a scenario-based financial model. The project-specific EDRS protocol connects stakeholder objectives, evidence evaluation, risk and business impact, mandatory decision gates, economic comparison and independent authorisation. A Goal–Question–Metric (GQM) structure connects the three assignment questions to operational indicators. Business impact analysis (BIA) identifies service criticality and recovery time objectives (RTOs).

Qualitative likelihood-impact matrices communicate priorities, but multiplying ordinal category numbers does not establish a ratio-scale loss. Quantitative expected exposure instead uses explicit probabilities or event frequencies and conditional loss units. The common horizon is five years, with losses expressed as percentage points of one reference year's annual recurring revenue (ARR). This is not a percentage of five-year revenue.

NB04A examines source relevance, verification, numerical applicability and approval. Its 21 records comprise three verified external claims, five partially reviewed claims, five not reviewed claims, seven inspected course records and one evidence gap. All 12 formal risk inputs remain blocked. In particular, evidence that a mechanism exists does not determine its enterprise-level frequency; a published authentication result from another population cannot automatically be applied to registrar accounts. Unknown numerical values remain missing rather than zero.

![Evidence review status](../05_Visualisations/report_figures/F01_evidence_review.png)

*Fig. 1. Evidence review status from NB04A V2.0. Source: saved Colab output; counts measure record status, not validity of numerical parameters.*

The earlier model reproduced in the repository is retained for transparency. It used triangular assumptions and a common five-year event probability multiplied by loss. Although useful as a starting point, it requires structural revision for recurring events, notice-to-removal dependency, migration-triggered risks, overlapping costs and control verification. The corrected demonstration separates one-off, recurring and conditional loss mechanisms. It does not promote the legacy parameters to approved estimates or release a corrected portfolio total.

Risk acceptance requires more than a financial score. Applicable law, material ethical concerns, verified corporate domain control, core RTOs, independent recovery and accountable authorisation are mandatory considerations. A FAIL or UNKNOWN gate requires remediation or evidence before deployment. Economic calculations may still guide planning but cannot waive these requirements.

## 4. Risk assessment and uncertainty

### 4.1 Risk identification

| ID | Mechanism | Treatment priority |
|---|---|---|
| R1a | Formal retirement notice | Monitor official triggers; planned preparation belongs in TCO. |
| R1b | Root removal within horizon | Reduce business dependency; test alternate access. |
| R2 | Material governance restrictions | Review eligibility, contracts and jurisdiction. |
| R3c | Attributable reputational loss | Separate criticism, trust, financial loss and ethical review. |
| R4 | Domain account compromise | Harden privileged access and recovery. |
| R5 | Migration disruption | Stage pilots, test rollback and client readiness. |
| R6a/R6b | Ordinary and migration-induced phishing | Separate baseline and transition-specific incidents. |
| R7 | Unexpected renewal cost increase | Monitor contracts; exclude normal renewal costs from risk loss. |
| R8 | Registrar exit or loss of accreditation | Maintain exit capability and corporate ownership. |
| R10 | Accidental expiry | Independent renewal alerts and escalation. |
| R12 | Shared control-plane failure | Diversify actual dependencies; avoid double-counted outage loss. |

Risk identifiers follow the project register; they are not ranked by identifier. The register identifies mechanisms for further investigation rather than approved financial estimates. Risks may share causes and consequences, so summing illustrative losses could overstate or understate total exposure.

### 4.2 Conditional retirement timing

A formal retirement notice and root-zone removal are distinct events. For the simplified default/extension pathway, the removal time equals notice time plus transition duration. NB01 V1.0 evaluates five cases over an inclusive five-year horizon: no notice, notice at study start, notice in year one, notice in year three, and a ten-year extended transition.

![Conditional retirement timing](../05_Visualisations/report_figures/F02_retirement_timing.png)

*Fig. 2. Illustrative notice-to-removal timing, NB01 V1.0. This is not a prediction or an exhaustive policy model.*

Only the notice-at-start case with a five-year transition reaches removal within the model horizon. Notice in years one or three shifts the modelled removal to years six or eight. The extended case reaches year ten. These are five deliberately selected cases, not five equally probable outcomes. Earlier agreed retirement and non-retirement control restrictions remain possible. The practical implication is to distinguish early preparation from an irreversible migration decision.

For one-off removal exposure, E = pL, where p denotes the joint probability of removal within the horizon and L is conditional loss. NB01 V1.0 explores 30 probability-loss combinations. For example, a hypothetical 1% probability and 20% ARR conditional loss give 0.2% ARR expected exposure. This illustrates sensitivity to severe consequences without estimating the probability itself.

### 4.3 Three expected-loss mechanisms

One-off events use E = pL. Recurrent events use E = HλL when the annual expected frequency λ and mean event loss L are stationary over horizon H. Migration-induced events use E = P(M)P(D|M)L under the assumption of at most one migration. An at-least-one-event probability must not be substituted for an expected event count.

NB01 V2.0 uses seven explicitly uncalibrated triangular parameter assumptions for R2, R4 and R5. With 100,000 draws and random seed 20261129, the notebook records the following conditional expected exposure distributions.

| Scenario | Mean | Median | P10–P90 |
|---|---:|---:|---:|
| R2 governance restrictions | 0.5046% | 0.4292% | 0.1616–0.9567% |
| R4 account compromise | 0.8379% | 0.7116% | 0.2761–1.5840% |
| R5 migration disruption | 0.3243% | 0.2609% | 0.0901–0.6444% |

![Scenario exposure intervals](../05_Visualisations/report_figures/F04_scenario_exposure.png)

*Fig. 3. Parameter-draw exposure intervals, NB01 V2.0; units are percentage points of reference annual ARR over five years.*

R4 exhibits greater mean exposure under these particular assumptions, which motivates investigation of registrar authentication and recovery alongside political risk. It does not prove that R4 dominates actual enterprise risk. Quantiles describe assumed parameter uncertainty, not confidence intervals or realised loss distributions. The model assumes independence within each example and excludes unresolved mechanisms rather than setting them to zero. No cross-risk aggregation or empirical ranking is authorised.

## 5. Q1 — Public relations and ethical response

### 5.1 Stakeholder and reputational mechanisms

The political and historical controversy surrounding the namespace creates a potential association between corporate branding and external governance arrangements. Public criticism may influence customer trust, employee confidence or investor concern, but none of these outcomes establishes attributable financial loss without evidence. Ethical acceptability is a separate question and should not be reduced to a financial score.

The House of Lords International Relations and Defence Committee's December 2025 work describes concerns about Chagossian participation and acknowledges limitations of consultation evidence [9]. Human Rights Watch's 2023 investigation documents historical displacement and rights concerns through interviews and other evidence [10]. These sources justify attention to affected communities, not a claim of uniform community opinion or observed consumer backlash against a particular .io company.

| Stakeholder | Proposed engagement |
|---|---|
| Chagossian communities | Seek meaningful engagement with diverse representatives; record concerns and follow-up. |
| Customers | Explain service continuity, known facts and practical migration implications. |
| Employees | Communicate corporate values and escalation responsibilities. |
| Investors | Report material risks and investment decisions with uncertainty disclosed. |
| Governments and regulators | Verify applicable policy and legal obligations. |
| Registry and registrars | Maintain formal contacts and clarify eligibility and recovery arrangements. |

### 5.2 Alternatives and recommendation

Reactive monitoring alone (PR-A) requires limited expenditure but risks slow, inconsistent response. Proactive factual communication (PR-B) provides a verified FAQ, clear responsibility and timely updates. Stakeholder engagement and ethical review (PR-C) supplement communication with meaningful participation and potential remediation. A brand transition (PR-D) may address material ethical or governance concerns but creates operational, financial and identity-related risks.

I recommend PR-B and PR-C as parallel baseline measures. A transition should be considered when substantiated concerns cannot be adequately addressed through existing arrangements, even if the estimated financial exposure is small. Leadership must assess rights, legitimacy and continuity together. The company should avoid unsupported assurances about royalty destinations, domain permanence or community endorsement.

### 5.3 Response and assurance

Communications should maintain a fact register, identify reports and complaints, verify material claims, coordinate with Legal and Security, issue proportionate explanations, implement remediation and review outcomes. Material misinformation, credible rights concerns and substantiated complaints require escalation. Customer-facing explanations should distinguish the current service state from possible future policy changes.

NB04B maps this objective to M01, the proportion of material public statements verified before release, and M02, qualitative documentation of concerns, responses and unresolved issues. A proposed 100% verification target applies only when the denominator is positive. Stakeholder participation cannot be meaningfully represented by a single numerical ethics score. These measures establish accountability; no actual performance has been observed.

## 6. Q2 — Domain control and business continuity

### 6.1 No-regret controls

The immediate priority is to protect corporate registration rights, privileged accounts, renewal and DNS changes irrespective of geopolitical developments. Register domains to the organisation, restrict administrative privileges, require phishing-resistant MFA where supported, employ applicable registrar or registry locks, maintain independent recovery contacts, monitor changes and test recovery. DNSSEC protects authenticity and integrity of DNS data but does not guarantee availability. The Canadian Centre for Cyber Security provides relevant DNS tampering guidance [11]. Controls must be adapted to the actual registry and registrar rather than assumed universally available.

### 6.2 Business dependencies and recovery

NB02 evaluates four hypothetical architectures: primary-only access, an alternate namespace with shared DNS, an alternate namespace with independent DNS, and an independent alternate whose clients are not ready. Eight failure scenarios are evaluated for five services, giving 160 logical service-architecture-scenario records. Dependency groups use AND between required groups and OR within alternatives.

![Business reachability](../05_Visualisations/report_figures/F06_reachability.png)

*Fig. 4. Logical service reachability, NB02 V1.0. Counts are not service uptime or probabilities.*

Primary-only access loses all five services in the .io-removal scenario. An alternate sharing DNS preserves access under namespace removal but loses all five services under shared DNS failure. Independent DNS with prepared clients preserves access in both scenarios, but identity-backend failure still leaves only two services reachable. Unprepared clients prevent the alternate namespace from providing protection against .io removal. Registrar administration failure alone does not interrupt existing delegation in this model. A fault assigned to an unused dependency has no effect; scenarios must not be averaged into an availability estimate.

The proposed RTOs are 30 minutes for identity, 60 minutes for the API, 120 minutes for the portal, 240 minutes for email and 1,440 minutes for marketing. NB02 applies illustrative restoration durations to unavailable services to identify possible RTO breaches. No actual failover test was performed. A reachable logical path is not proof of zero downtime, and service downtime must not be summed into financial loss without addressing overlapping business effects.

The alternative namespace must have independently recoverable control, appropriate DNS separation, tested certificates, authentication redirects, API endpoint support and customer migration capability. Client readiness and shared identity are as important as the number of registered domains. Recovery exercises should use approved test conditions, measured restoration times and rollback criteria before operational authorisation.

### 6.3 Strategic options

| Option | Advantages | Disadvantages |
|---|---|---|
| A retain and harden | Minimises immediate migration disruption and additional planned cost | Retains namespace dependence |
| B immediate migration | Accelerates reduction of .io dependency | High upfront cost, concentrated transition risk |
| C phased migration | Allows pilots and prioritised service transition | Sustains temporary dual operation and dependencies |
| D trigger-based standby | Preserves flexibility and establishes readiness before a decision | Ongoing cost; standby may fail without tested clients and independent recovery |

The company should not conflate readiness with migration timing. D is a readiness policy, not proof of hot standby; B and C are migration commitments. All alternatives require baseline security controls.

### 6.4 Incremental economics

NB03 compares two risk terms and incremental planned cost on a common five-year undiscounted basis. For strategy s, partial cost equals incremental planned TCO plus expected removal loss plus expected migration disruption loss. The latter is conditional on migration. Ordinary operating costs common to all strategies are excluded, and planned migration expenditure must not be counted again as unplanned disruption. Other risks, actual costs and overlap remain unresolved.

For a hypothetical SGD 10 million reference annual ARR, 15% ARR full conditional removal loss and 5% assumed removal probability:

| Strategy | Planned incremental TCO (SGD) | Partial expected cost (SGD) | Break-even removal probability vs A |
|---|---:|---:|---:|
| A | 0 | 75,000 | Reference |
| B | 100,000 | 133,750 | 9.12% |
| C | 70,000 | 96,250 | 6.67% |
| D | 40,000 | 63,250 | 3.96% |

![Break-even sensitivity](../05_Visualisations/report_figures/F09_break_even.png)

*Fig. 5. Partial incremental cost boundary for D versus A, NB03 V1.0. Hypothetical costs and loss multipliers; all deployment gates remain unknown.*

Under these assumptions D costs SGD 11,750 less than A. This is conditional economic evidence, not proof that D is universally optimal. The thresholds are decision boundaries, not estimates of removal probability. Residual severity fractions are assumptions independent of NB02 service counts. Other risks, correlations, control effectiveness, full cost estimates, discounting and regulatory obligations may change the result. All four real-world decision gates remain UNKNOWN.

### 6.5 Recommended adaptive strategy

I recommend immediate hardening followed by D-style readiness investment, subject to budget approval, and transition to C or B as verified circumstances require. Monitor policy and contractual developments; investigate material changes to eligibility, governance or stakeholder concerns; prepare and authorise migration after formal notices or other significant restrictions; accelerate continuity response when control or service access is threatened. The actual applicable deadline, not a generic five-year rule, governs implementation.

Retain .io compatibility during transition only where lawful, safe and ethical. Do not rely exclusively on redirects from a potentially unavailable domain. Core-service RTOs, customer readiness, independent recovery, rollback and responsible authorisation should determine whether the alternative is genuinely ready. This aligns planned investment with low interruption tolerance while retaining flexibility.

## 7. Q3 — Registrar and TLD governance

### 7.1 Enterprise-wide policy

The .io case demonstrates a broader third-party risk problem. Registries administer namespaces, registrars manage registrations, DNS providers publish records, and applications depend on resolution and identity. Changing registrars within the same TLD does not diversify registry policy. Distinct suppliers can also share DNS, identity and recovery infrastructure. RegisterFly [5] illustrates why registrar-level failure should be assessed separately from namespace retirement.

ICANN transfer rules and registrant guidance [12], [13] provide relevant contractual context, but the company must identify which rules actually apply to each TLD and jurisdiction. Procurement should not presume that every ccTLD provides identical locks, transfer rights, recovery or dispute mechanisms.

### 7.2 Procurement gates

Before approving a registrar, require evidence of corporate registration rights; phishing-resistant MFA or a formally reviewed alternative where necessary; appropriate locks or approved compensating controls; audit records; independent recovery; viable exit arrangements; and legal/contractual eligibility. A missing record is UNKNOWN, not a pass. A failed mandatory requirement requires remediation or rejection; economic advantages do not remove governance obligations. Supplier approval and residual risk authorisation should be independently documented.

NB04B evaluates two hypothetical supplier placeholders with seven requirements each. Both remain UNKNOWN and neither is approved. The result represents the absence of enterprise audit evidence rather than a finding about any real registrar.

### 7.3 Lifecycle management

| Stage | Required actions |
|---|---|
| Acquire | Inventory domains, assess policy, confirm corporate registrant, complete due diligence. |
| Configure | Enforce role separation, MFA, applicable locks, secure DNS and recovery procedures. |
| Operate | Monitor DNS and certificate changes, review access, preserve independent contacts. |
| Review | Assess supplier changes, shared dependencies and continuity test evidence. |
| Renew or migrate | Track expiry and payment, validate client readiness, test rollback. |
| Retire | Remove dependencies, protect legacy names where appropriate, revoke obsolete credentials. |

This policy should cover all business domains, including defensive registrations and names used by external contractors. Ownership and recovery responsibilities must remain with the enterprise. Procurement should record evidence and exceptions, and the risk function should challenge assessments. Actual transfer and renewal procedures must be tested for the relevant TLD rather than assumed from another namespace.

## 8. Implementation, governance and assurance

The CP5408 governance and risk management concepts [8] guide the proposed implementation. Operations and Engineering own controls and collect evidence; Risk and Compliance challenge assessment and track exceptions; Internal Audit provides independent assurance; accountable leadership approves risk appetite, expenditure and residual risk. Control owners should not independently authorise their own risk acceptance.

| Period | Proposed deliverable | Accountable function |
|---|---|---|
| 0–30 days | Domain inventory, account hardening, stakeholder and policy monitoring, risk ownership | CISO / Operations / Legal |
| 30–90 days | Independent recovery design, registrar review, alternative namespace and PR playbook | Engineering / Procurement / Communications |
| 3–6 months | Client compatibility, migration pilots, failover and rollback tests | Engineering / Security |
| 6–12 months | Independent assurance, approved readiness assessment and conditional migration decision | Risk / Internal Audit / leadership |
| Ongoing | Quarterly risk reviews, semiannual continuity tests, event-triggered escalation | Assigned owners |

These are proposed implementation intervals, not forecasts of domain retirement or commitments to a particular cutover date.

| Goal | Metric | Proposed target | Owner / frequency |
|---|---|---|---|
| G1 trust | M01 verified public statements | 100% | Communications / event |
| G1 trust | M02 concerns and responses | Qualitative review | Legal / quarterly |
| G2 continuity | M03 recovery per critical service | Asset RTO | Engineering / semiannual |
| G2 continuity | M04 independent fallback test pass rate | 100% | Engineering / semiannual |
| G3 governance | M05 privileged phishing-resistant MFA coverage | 100% | Security / quarterly |
| G3 governance | M06 approved supplier diligence coverage | 100% | Procurement / annual |

![Assurance status](../05_Visualisations/report_figures/F10_assurance.png)

*Fig. 6. NB04B assurance status. Six metrics, two supplier gates and five control effectiveness records remain UNKNOWN.*

The assurance dashboard separates defined controls from observed performance. Five controls are planned, but their measured effectiveness is unknown. Targets are proposed and subject to approval. Ratios require defined numerators, positive denominators and evidence. Failure or missing evidence should trigger assigned remediation, review dates and independent reassessment. Board reporting should distinguish open risks, verified outcomes and accepted exceptions.

## 9. Limitations and conclusion

This study combines documentary evidence with deliberately bounded scenario calculations. It does not establish actual .io retirement probability, treaty entry into force, complete financial exposure, customer sentiment, real supplier effectiveness or measured failover performance. Triangular assumptions and independent parameter sampling are exploratory. The economic comparison omits several risk categories and uses hypothetical cost and loss effects. The saved Colab execution records were reviewed, but independent enterprise validation is still necessary. Source coverage is incomplete and current official policy must be checked before a real decision.

Nevertheless, the analysis establishes a defensible strategic direction. For Q1, the company should prepare transparent evidence-based communication, meaningful stakeholder engagement and ethical escalation. For Q2, it should harden its existing domains and build independent, tested alternative capability, then choose phased or accelerated migration according to verified triggers and continuity requirements. For Q3, it should apply consistent domain lifecycle and supplier assurance policies across all TLDs, adapting requirements to actual contractual and jurisdictional conditions.

The principal lesson is that digital resilience requires more than continued registration: it requires effective control, independent recovery and accountable governance. A dynamic readiness strategy offers a way to address uncertainty without treating speculative predictions as established facts.

## References — provisional IEEE-style register

Direct URLs below originate from the project source release register and qualitative synthesis. Final source titles, publication dates, access dates and policy versions must be verified against the original publications before formal submission.

[1] United Kingdom and Mauritius, agreement concerning the Chagos Archipelago including Diego Garcia, 22 May 2025. [Online]. Available: https://www.gov.uk/government/publications/ukmauritius-agreement-concerning-the-chagos-archipelago-including-diego-garcia-cs-mauritius-no12025

[2] K. Davies, “The Chagos Archipelago and the .io domain,” ICANN, 14 Nov. 2024. [Online]. Available: https://www.icann.org/ru/blogs/details/the-chagos-archipelago-and-the-io-domain-14-11-2024-en

[3] IANA, “Root Zone Database.” [Online]. Available: https://www.iana.org/domains/root/db

[4] IANA, report on removal of the .yu top-level domain, 1 Apr. 2010. [Online]. Available: https://www.iana.org/reports/2010/yu-report-01apr2010.html

[5] ICANN, “Termination of RegisterFly.com Registrar Accreditation Agreement,” 16 Mar. 2007. [Online]. Available: https://www.icann.org/en/announcements/details/termination-of-registerflycom-registrar-accreditation-agreement-16-3-2007-en

[6] ICANN, approved Board resolutions, 22 Sep. 2022. [Online]. Available: https://www.icann.org/en/board-activities-and-meetings/materials/approved-resolutions-regular-meeting-of-the-icann-board-22-09-2022-en

[7] IANA, ccTLD retirement guidance. [Online]. Available: https://www.iana.org/help/cctld-retirement

[8] James Cook University, CP5408, Week 10 review lecture slides, 2026. Course material. Exact bibliographic details to be confirmed against the original slides.

[9] UK House of Lords International Relations and Defence Committee, Chagossian views and consultation findings, Dec. 2025. [Online]. Available: https://publications.parliament.uk/pa/ld5901/ldselect/ldintrel/234/23405.htm

[10] Human Rights Watch, “That's When the Nightmare Started,” 15 Feb. 2023. [Online]. Available: https://www.hrw.org/report/2023/02/15/thats-when-nightmare-started/uk-and-us-forced-displacement-chagossians-and

[11] Canadian Centre for Cyber Security, “Domain Name System (DNS) tampering,” ITSAP.40.021. [Online]. Available: https://www.cyber.gc.ca/en/guidance/domain-name-system-dns-tampering-itsap40021

[12] ICANN, “Transfer Policy.” [Online]. Available: https://www.icann.org/en/contracted-parties/accredited-registrars/resources/domain-name-transfers/policy

[13] ICANN, information for domain name registrants. [Online]. Available: https://www.icann.org/registrants

## Appendix A — Computational reproducibility

All figures are extracted from saved Colab output. See [figure provenance](FIGURE_INDEX.csv) and [closure checkpoint](CHECKPOINT_05_Computational_Closure.md). The six executed notebook versions are retained alongside their input CSVs. Formal inputs remain blocked. Standalone later CSV/SVG exports are not represented as recovered from notebooks; the original embedded figures are preserved.

| Notebook | Reproducible scope |
|---|---|
| [NB04A V2.0](../03_Notebooks/NB04A_V2.0_Sprint2A_Executed.ipynb) | Evidence and parameter admission |
| [NB01 V1.0](../03_Notebooks/NB01_V1.0_Sprint2B_Executed.ipynb) | Five timing scenarios, 30 sensitivity combinations |
| [NB01 V2.0](../03_Notebooks/NB01_V2.0_Sprint2B_Executed.ipynb) | Three Monte Carlo examples, 100,000 draws |
| [NB02 V1.0](../03_Notebooks/NB02_V1.0_Sprint3_Executed.ipynb) | Four architectures, eight scenarios, five services |
| [NB03 V1.0](../03_Notebooks/NB03_V1.0_Sprint4_Executed.ipynb) | Partial cost and break-even comparison |
| [NB04B V1.0](../03_Notebooks/NB04B_V1.0_Sprint5_Executed.ipynb) | GQM, procurement and control assurance |

## Appendix B — Supplementary figures

![Removal exposure grid](../05_Visualisations/report_figures/F03_removal_exposure_grid.png)

*Fig. B1. NB01 V1.0 deterministic removal exposure sensitivity.*

![Parameter sensitivity](../05_Visualisations/report_figures/F05_parameter_sensitivity.png)

*Fig. B2. NB01 V2.0 within-scenario rank correlations; assumption dependent.*

![RTO stress](../05_Visualisations/report_figures/F07_rto_stress.png)

*Fig. B3. NB02 illustrative RTO stress test, not measured recovery.*

![Partial cost sensitivity](../05_Visualisations/report_figures/F08_partial_cost.png)

*Fig. B4. NB03 partial cost sensitivity under illustrative assumptions.*

![GQM coverage](../05_Visualisations/report_figures/F11_gqm_coverage.png)

*Fig. B5. NB04B metric coverage; defined metrics are not observed performance.*

