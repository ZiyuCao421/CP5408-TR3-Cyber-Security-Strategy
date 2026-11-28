# Checkpoint 03 — NB02 review and NB03 handoff
Reviewed saved NB02 Colab execution at 3029f158164e125a6adf3762e2f9730d119d0038; Ready/Executed sources match, four code cells completed without errors, two figures, 160 logical reachability rows; zero observed trials.
Scenario order: normal, io_removal, io_dns_failure, registrar_admin_failure, shared_dns_failure, identity_failure, alt_dns_failure, io_and_alt_dns.
| Architecture | Reachable service counts |
|---|---|
| A_PRIMARY_ONLY | 5,0,5,5,0,2,5,0 |
| D_SHARED_DNS | 5,5,5,5,0,2,5,5 |
| D_INDEPENDENT_DNS | 5,5,5,5,5,2,5,0 |
| D_UNREADY_CLIENTS | 5,0,0,5,5,2,5,0 |
Interpretation: common DNS and identity dependencies and client readiness matter. Registrar administrative failure alone does not interrupt existing delegation in this model. Failure of an unused node does not affect reachability; these scenarios are not equally probable and must not be averaged into availability. RTO stress values are assumptions, not observations. NB02 is accepted within its logical simulation scope.
NB03 V1.0 prepared: six mandatory gate fields per strategy, all UNKNOWN; partial two-risk incremental economics, illustrative SGD costs, conditional break-even thresholds. No formal risk_inputs or cost_scenarios template modified. No deployment authorised, no full strategy ranking. Standalone NB02 exports remain to be synchronised.
