# Q3 — Registrar and TLD governance: research synthesis
## Verified technical and policy anchors
Canadian Centre for Cyber Security, DNS tampering (ITSAP.40.021), https://www.cyber.gc.ca/en/guidance/domain-name-system-dns-tampering-itsap40021 — recommends MFA, appropriate domain lock mechanisms and DNSSEC. DNSSEC supports authenticity/integrity, not guaranteed availability or confidentiality.
ICANN Transfer Policy, https://www.icann.org/en/contracted-parties/accredited-registrars/resources/domain-name-transfers/policy — transfer rights subject to applicable policies and restrictions. Do not extend gTLD contractual rules automatically to every ccTLD.
ICANN registrant guidance, https://www.icann.org/registrants — registrant rights/responsibilities; verify actual applicable contract.
ICANN RegisterFly accreditation termination notice (16 Mar 2007), https://www.icann.org/en/announcements/details/termination-of-registerflycom-registrar-accreditation-agreement-16-3-2007-en — documented registrar-level governance case, not universal ccTLD mechanism or occurrence probability.
## Dependency distinction
External law/policy and TLD governance influence eligibility, delegation, renewal and transfer. Registrars manage registration; authoritative DNS serves records; business applications depend on names and identity systems. Administrative account loss does not necessarily interrupt already-delegated DNS. Different registrars under the same TLD do not diversify registry policy. Separate DNS/identity/recovery dependencies must be verified. NB02 logical tests demonstrate mechanisms, not actual availability.
## Procurement
Mandatory checks: corporate registrant and documented ownership; phishing-resistant MFA for privileged access; appropriate lock or reviewed compensating control; accessible audit logs; independent recovery; viable exit plan; legal/contractual eligibility. Evidence per criterion and independent review required. UNKNOWN blocks approval; FAIL requires remediation or rejection. Commercial comparison only after mandatory gates. NB04B shows both hypothetical suppliers UNKNOWN; no supplier has been audited or approved.
## Lifecycle
| Stage | Proposed actions | Owner/evidence |
|---|---|---|
| Acquire | inventory TLD policy, legal eligibility, corporate registrant, supplier checks | Procurement/Legal, contract and registry policy |
| Configure | MFA, role separation, lock, secure DNS, tested DNSSEC where appropriate | Security/Engineering, config and change log |
| Operate | monitor delegation and certificate changes, keep independent recovery contacts, review access | Operations, alerts and audit |
| Review | assess supplier and shared dependencies, test fallback, review policy | Risk/Engineering, test records |
| Renew or migrate | expiry alerts, payment backup, rollback, verify client and email/SSO/API readiness | Operations, renewal and migration log |
| Retire | remove dependencies, protect legacy names where lawful, revoke obsolete credentials and certificates | Engineering/Legal, signed retirement checklist |
## Governance
First line implements and measures; second line challenges evidence; internal audit independently assures; accountable leadership authorises residual risk. Proposed M05 privileged accounts using phishing-resistant MFA / all privileged accounts; M06 suppliers with approved diligence / all suppliers. Targets 100%, actual UNKNOWN. RTO and independent fallback tests must be measured before claiming readiness. Apply this policy across all domains but assess each TLD's actual rules.
