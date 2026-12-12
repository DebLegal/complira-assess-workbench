# MapleStack — illustrative DPDP readiness report
**SYNTHETIC EXAMPLE ONLY** | 12 December 2026 | business assessment | catalogue 2026-12-12.v1

This is a fictional, reviewed-for-testing dossier, not a real website scan. Scope: own marketing and account data; excludes tenant customer processing, sector overlays and real security tests. Most mapped duties are scheduled for 13 May 2027.

## Readiness and coverage
- Assessed readiness index: 29.2/100 (custom metric, not compliance).
- Assessed evidence coverage: 72% (77/107 weighted units).
- 2 supported, 7 partial, 8 gaps, 8 unknown, 0 needs review, 6 not applicable (31 statutory-readiness controls). Four diagnostics reported separately.

## Domain matrix
| Domain | Coverage % | Assessed readiness /100 | Gaps | Unknown + needs review |
|---|---:|---:|---:|---:|
| Scope | 100 | 68.8 | 0 | 0 |
| Notice | 73.9 | 8.8 | 3 | 2 |
| Consent | 50 | 22.2 | 1 | 2 |
| Rights | 33.3 | Suppressed | 0 | 2 |
| Processors | 71.4 | 25 | 1 | 1 |
| Retention | 76.9 | 25 | 1 | 1 |
| Security | 100 | 50 | 0 | 0 |
| Breach | 100 | 0 | 2 | 0 |
| Children and guardians | — | Suppressed | 0 | 0 |
| Transfers | 100 | 50 | 0 | 0 |
| SDF | — | Suppressed | 0 | 0 |

## Reviewed gaps and partial controls
| ID / provision | Status | Evidence and observed issue | Proposed fix | Owner |
|---|---|---|---|---|
| S02: Act ss.4, 7 | partial | Purpose register does not identify basis for product analytics. (E-S02-internal) | Map each purpose to consent or a specific section 7 ground. | Legal |
| S03: Act s.8(4) (operational proxy, not mandatory RoPA) | partial | Sales and account data mapped; support exports missing. (E-S03-internal) | Create inventory of categories, sources, recipients, retention and owners. | Operations |
| N01: Act s.5(1); Rule 3 | gap | Sample trial form shows consent checkbox but no notice link in captured scope. (E-N01-web) | Place clear notice before or alongside consent request. | Product |
| N02: Act s.5(1); Rule 3(b) | gap | Notice lists name and email; trial form also collects telephone; purpose not mapped. (E-N02-web, E-N02-internal) | Map each collected category to specified purpose and enabled service. | Legal/Product |
| N03: Rule 3(a)-(b) | partial | Notice content is mixed into commercial terms. (E-N03-web) | Separate consent notice from unrelated terms and simplify wording. | Legal |
| N05: Act s.5(1); Rule 3(c) | gap | Notice lacks Board complaint and withdrawal instructions in sampled text. (E-N05-web) | Explain withdrawal, rights and Board complaint route; validate applicable channel. | Legal |
| C01: Act s.6(1)-(3) | gap | Optional product updates checkbox is preselected in fixture. (E-C01-web, E-C01-internal) | Remove preselected optional consent and distinguish unrelated purposes. | Product |
| C04: Act s.6(1) | partial | Phone is mandatory for trial; necessity rationale missing. (E-C04-web, E-C04-internal) | Remove or justify unnecessary fields; distinguish required and optional. | Product |
| V01: Act s.8(2) | gap | Synthetic vendor register marks analytics provider agreement unsigned. (E-V01-internal) | Obtain executed valid processor agreement; no required title assumed. | Legal |
| V02: Rule 6(1)(f); Act s.8(5) | partial | Hosting agreement reviewed; analytics safeguards evidence missing. (E-V02-internal) | Review processor safeguard obligations and verify technical controls. | Legal/Security |
| D01: Act s.8(7); Rule 8(3) | gap | Support export deletion has no defined schedule. (E-D01-internal) | Reconcile purpose expiry, withdrawal and statutory retention exceptions. | Engineering |
| D02: Rule 6(1)(e); Rule 8(3), Seventh Schedule | partial | Logging retention recorded at 90 days; review prescribed requirements and applicable exceptions. (E-D02-internal) | Assess applicable one-year requirements and other law exceptions; do not blanket-delete. | Security |
| G01: Act ss.8(4)-(5); Rule 6(1)(a)-(d),(g) | partial | Access role inventory supplied; backup restore evidence not provided. (E-G01-internal) | Have security specialist verify safeguards and recovery. | Security |
| B01: Act s.8(6); Rule 7(1) | gap | Incident plan does not include affected individual notifications. (E-B01-internal) | Prepare without-delay notifications to affected individuals. | Security |
| B02: Act s.8(6); Rule 7(2) | gap | Incident plan has no Board notification workflow. (E-B02-internal) | Prepare without-delay initial Board notice and detailed follow-up within prescribed period, normally 72 hours. | Security/Legal |
| X01: Act s.16; Rule 15 | partial | Hosting regions listed; destination restriction review incomplete. (E-X01-internal) | Verify applicable government restrictions and sector requirements. | Legal |

## Implementation roadmap
Planning defaults, not statutory periods. Assign owners and validate closure with source evidence. High-risk matters need immediate specialist review where appropriate.

### Within 30 days
| Control | Work | Proposed action / evidence | Owner |
|---|---|---|---|
| B01 | remediate | Prepare without-delay notifications to affected individuals. | Security |
| B02 | remediate | Prepare without-delay initial Board notice and detailed follow-up within prescribed period, normally 72 hours. | Security/Legal |
| C01 | remediate | Remove preselected optional consent and distinguish unrelated purposes. | Product |
| C02 | collect_or_review_evidence | Consent and withdrawal flow test; processor propagation evidence | Product |
| D01 | remediate | Reconcile purpose expiry, withdrawal and statutory retention exceptions. | Engineering |
| D02 | remediate | Assess applicable one-year requirements and other law exceptions; do not blanket-delete. | Security |
| G01 | remediate | Have security specialist verify safeguards and recovery. | Security |
| N01 | remediate | Place clear notice before or alongside consent request. | Product |
| N02 | remediate | Map each collected category to specified purpose and enabled service. | Legal/Product |
| S02 | remediate | Map each purpose to consent or a specific section 7 ground. | Legal |
| V01 | remediate | Obtain executed valid processor agreement; no required title assumed. | Legal |
| V02 | remediate | Review processor safeguard obligations and verify technical controls. | Legal/Security |

### Within 60 days
| Control | Work | Proposed action / evidence | Owner |
|---|---|---|---|
| C03 | collect_or_review_evidence | Redacted consent event records and notice version mapping | Engineering |
| C04 | remediate | Remove or justify unnecessary fields; distinguish required and optional. | Product |
| D04 | collect_or_review_evidence | Decision/disclosure use cases and quality controls | Operations |
| N03 | remediate | Separate consent notice from unrelated terms and simplify wording. | Legal |
| N04 | collect_or_review_evidence | Language selector or alternative access and translations review | Product |
| N05 | remediate | Explain withdrawal, rights and Board complaint route; validate applicable channel. | Legal |
| N06 | collect_or_review_evidence | Legacy cohort plan and delivery evidence | Operations |
| R02 | collect_or_review_evidence | Published instructions, eligibility and request SOP | Operations |
| R03 | collect_or_review_evidence | Published period and grievance workflow evidence | Operations |
| T01 | collect_or_review_evidence | Observed script/network domains and purpose/role assessment | Growth |
| V03 | collect_or_review_evidence | Deletion and cessation procedures and redacted test evidence | Engineering |
| X01 | remediate | Verify applicable government restrictions and sector requirements. | Legal |

### Within 90 days
| Control | Work | Proposed action / evidence | Owner |
|---|---|---|---|
| M01 | collect_or_review_evidence | Owners, review cadence and evidence versions | Operations |
| S03 | remediate | Create inventory of categories, sources, recipients, retention and owners. | Operations |

## Limitations
The findings are pre-authored fictional evidence, not actual customer or website facts. Unknown is not a failure. Diagnostic checks excluded from index. Full evidence and machine-readable results: `fixtures/maplestack-saas.json` and `fixtures/expected/maplestack-saas-report.json`. Not a legal opinion, audit, certification or independent security test.
