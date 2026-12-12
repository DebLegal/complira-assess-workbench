# Acceptance gates for Codex application
The included 18 Node and four Python tests are reference checks, not evidence that the new web app is built. Implement and execute the following additional tests.

| ID | Test | Expected |
|---|---|---|
| A01 | 7 workspace routes and root | Actual Next.js pages, no iframe/mock HTML |
| A02 | Load 3 fictional profiles and empty workspace | Correct distinct records; no hardcoded report |
| A03 | Website-only case | Unknown internal controls, no full-company score |
| A04 | MapleStack fixture | 29.2 assessed readiness, 72.0 coverage, 8 gaps (statutory index); 4 diagnostics separate |
| A05 | RiverLoom fixture | 39.4 coverage, score suppressed; no assumed Third Schedule or child duties |
| A06 | Nilgiri fixture | 26.4 coverage, score suppressed; conditional child gap and tracking needs review |
| A07 | Change notice/evidence or review | Recompute results/metrics and create snapshot; old report unchanged |
| A08 | Unreviewed scope and N/A | No exclusion without reviewed evidence and reason |
| A09 | Unknown/attestation | No pass or confirmed gap from attestation alone |
| A10 | Evidence drawer | Actual source, page, excerpt, capture method, legal reference, rationale |
| A11 | Unknown vs confirmed task | Collect/review evidence vs remediate; owner/date/status editable |
| A12 | Re-run and comparison | No duplicate active tasks; record separate runs; flag incomparable denominator |
| A13 | CSV/JSON/print | Current snapshot, no formula injection, correct limitations |
| A14 | Invalid data/local storage quota | Explicit error and recovery; no silently fabricated report |
| A15 | Responsive / accessible | 1440 desktop, 390 mobile; keyboard, labels, focus, empty/loading states |
| S01 | Default live scan disabled | API refuses network call before fetch |
| S02 | Authorization and exact host allowlist | Refuse unauthorized host/session; no target fetch |
| S03 | URL schemes, userinfo, ports, IP literals | Reject; no network |
| S04 | IPv4/IPv6 special ranges and mixed DNS | Reject if any answer disallowed |
| S05 | DNS rebinding/pin test | Socket connects only vetted address, original TLS identity; fail closed |
| S06 | Redirect to private or unapproved | Reject before target fetch; validated per hop |
| S07 | Timeout/size/decoded expansion/concurrency | Stop within hard budget, partial reason |
| S08 | 403/429/JS-only/non-HTML | Unknown or partial; no false missing policy claim |
| S09 | XSS/prompt injection | Escape strings; never follow website instructions |
| S10 | Script link or HTTP form | No script fetch/submission; candidate only |
| S11 | Target credential/PII leakage | No values, secrets, query tokens or raw HTML in output/log |
| S12 | Protected authorized live test | Real HTTP captures with ledger and timestamps; no fake result |
| S13 | Deployed Vercel smoke | Actual accessible HTTPS /app, fixture workflow, protected scanner; no invented URL |

Run commands and capture exits. Do not mark tests passed if missing browser/dependencies/network. Security controls must pass independently before live scan; fixture demo can be deployed with scanning disabled. Commercial report requires legal/security approval and accurate evidence review. Production multiuser gates are out of initial scope.
