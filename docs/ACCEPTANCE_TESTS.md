# Current release acceptance

| Check | Expected |
| --- | --- |
| npm test | All old reference and new scoped, scanner and UI-harness tests pass |
| npm run build | All current JS files syntax checked; assets ready |
| Local HTTP root | 200, real application served |
| GET /api/sample | two labelled fictional captures, field metadata and telephone mismatch candidate |
| POST /api/scan disabled | 400 with explicit authorization/disabled error |
| Scope | unsupported exclusion stays unknown; evidence source bound to subject |
| Entity/activity/system | stable unique atomic rows; company control not multiplied; diagnostics separate |
| Evidence | matching source only; mixed needs web+internal; no attestation-only grade |
| Reassessment | replace same decision, remove resolved gap; map/profile/scope changes stale affected reviews |
| Metrics | MapleStack 46.3 readiness, 50.3 coverage, 66 rows, 15 partial/gaps; D2C/Edtech scores suppressed |
| Risk | unknown/unreviewed not rated, rationale required; High 6–9, Medium 3–4, Low 1–2 |
| Review | mapping issues block simulated sign-off; edits invalidate it |
| Exports | current CSV/JSON, formula safety, print; no false legal certification |
| Browser UI | eight views, sample capture, linked evidence, matrix filters, actions, exports, refresh, 1440/390 responsive checks |
| Scanner | authorization, no arbitrary hosts, safe IPv4 pinning, TLS, redirect refusal, bounded body and timeout; real network security tests still required |
| Hosting | actual deployed URL root and /api/sample; no real data; scanner disabled |

Browser full tests, Vercel build/deploy and live outbound scanner tests are pending. Production release gates additionally require real auth, secure tenant-bound data, protected files, independent legal/security review, real role controls and durable audits. Never mark them passed based on demo tests.
