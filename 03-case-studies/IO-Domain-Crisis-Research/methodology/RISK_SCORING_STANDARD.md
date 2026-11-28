# EDRS risk scoring protocol — draft 2.1
Status: proposed research contract, not approved corporate policy. Scope: hypothetical international SaaS; five years; fixed reference ARR; currency SGD only when actual costs are supplied. Sources: Claude V2 sections 3–8, CP5408 Week 10 review slides 20, 26–33, 40–44, 49–53, 59–61, 83–89.

## 1. Decision sequence
```mermaid
flowchart TD
 A[COBIT stakeholder objectives] --> B[GQM metrics and BIA]
 B --> C[Evidence and risk criteria]
 C --> D[Conditional loss model]
 D --> E[Mandatory continuity, ethics and compliance gates]
 E --> F[Risk plus disjoint TCO comparison]
 F --> G[Independent RMF authorisation]
 G --> C
```
Use ISO 27005 as process; EGDR as explanatory lens; GQM as measurement design. Do not use ordinal scores as ratio measurements. A qualitative matrix remains a communication aid only.

## 2. Financial model
For a one-off event, E = P(event within H) × E(loss | event). For repeated events, E = H × annual frequency × mean loss per event under stationary assumptions; probability of at least one is not frequency. For a migration-induced loss, E = P(migration) × P(incident | migration) × conditional loss. For multiple migrations use expected counts or explicit event paths. Report means and medians of conditional expected losses separately; P10/P90 are parameter uncertainty, not realized loss quantiles or confidence intervals. No fitted distribution is claimed. Use conditional event trees when shared causes exist; no independence assumption by default. R1a notification is not R1b root removal; removal within H depends on notice timing and policy, not an independent draw. Record costs only once: planned preparation/migration costs belong to TCO; unplanned disruption to risk loss. Do not add historical source costs to TCO without reconciliation.

## 3. Evidence and parameter policy
Keep source grades A–D as proposed by Claude, but separate source quality from applicability to each numeric parameter. Original intervals are retained in legacy_inputs.csv, not promoted to verified estimates. Unknown fields remain empty. A broad interval is a heuristic, not calibrated confidence. Record provenance, parameter rationale, reviewer, date and limitations. Two independent reviewers desirable, not performed. Reject invalid bounds; flag insufficient evidence and interval-width deviations for review (A=2, B=3, C=5, D=10 max/min, only for positive bounds; zeros require narrative review). No automatic widening. Triangular distributions only when all three estimates are defensible and explicitly labelled assumptions.

## 4. Control treatment
Keep inherent, current and target separate. Unknown current controls do not equal no controls. Benefits use m_credit = max(0.10, 1-min(CF_evidence,CF_verification)*(1-m)); harm m>=1 counted in full in a stress scenario. A/B/C/D factors 1/.8/.5/.25 and planned/implemented/exercised factors .2/.5/1 are inherited heuristics, not empirical coefficients. Planned credit is a conservative target scenario only, never current observed reduction. No effect estimate means unknown, not zero. Controls affect named variables: alternative domains change enterprise loss, not ISO decisions. MFA evidence from Azure AD cannot be directly generalized to registrar takeover. Do not compound correlated control effects without mechanism review. Test target controls before authorisation.

## 5. Evaluation and decision gates
Retain Claude illustrative financial thresholds (% reference ARR over five years): <.05 low; .05–<.25 moderate; .25–<1 high; >=1 critical. Apply a minimum moderate rating to plausible I5 (>=8% ARR or independently critical BIA consequence); mandatory escalation for unmet core RTO, applicable legal requirements or unresolved material ethical issues, regardless of expected loss. Thresholds are proposals requiring approval. Nonfinancial impact is not converted to invented ARR loss. Financial comparison uses mean expected loss + disjoint five-year TCO (same units, horizon, discount basis); no total if costs missing. Report gate status PASS/FAIL/UNKNOWN, no automatic approval for UNKNOWN. Compare only feasible options; report sensitivity to event definition, dependence, control credit and cost. Strategy D is trigger-based standby, readiness measured not assumed hot.

## 6. Release gates
Baseline reproduction → data validation → independent evidence audit → BIA and control tests → corrected model → scenario/structural sensitivity → independent authorisation. This sprint delivers the protocol and input contract; it deliberately blocks corrected strategy ranking where parameters are missing. Revisit on treaty/ISO/IANA notices, material vendor changes, incident or six-month review.
