# Current architecture and production path

## Runtime choices

Current implementation uses Node.js 22 built-ins, ES modules and a browser application with hash routes. `npm run dev` launches `server.mjs`; Vercel hosts `public/` assets with `api/scan.js` and `api/sample.js` Node functions. No npm install, API key, Supabase or central database for the demo. This was chosen because npm registry DNS is unavailable in the build environment and gives a testable dependency-free server. It is a web application rather than an HTML file to double-click. It is not Next.js; a React/Next.js migration may follow without changing the engine, if desired.

```text
Browser / public/app.mjs
  ├── local workspace state + browser storage
  ├── public/core/workbench.mjs + catalog.mjs
  │     ├── scoped applicability
  │     ├── control × subject assessment
  │     ├── evidence sufficiency + maturity
  │     ├── readiness / coverage + risk
  │     └── derived gaps, evidence tasks, CSV
  ├── GET /api/sample → server/sample.mjs → static capture extraction
  └── POST /api/scan → server/scanner.mjs → authorized HTTPS capture
```

Local server uses same scan modules as Vercel functions. Strict CSP, no external scripts; text is escaped before templating. Real browser tests must be run before public preview; source/HTTP checks alone do not verify UI behavior.

## Data contracts

`Workspace`: version, assessment date, organization, sector, scope decisions keyed by subject, activity/system/vendor/flow arrays, evidence references, atomic decisions, action plans, events, snapshots and sign-off. `Subject`: ORG (once), activity ID, system ID. `Evidence`: UUID, subject, control (or SCOPE), web/internal/attestation, document/operating strength, locator, excerpt and date. Scope decisions require matching internal evidence and rationale. `Decision`: control|subject key, reviewer, status, evidence IDs, reason, 1–3 likelihood/impact and rationale, maturity (for system diagnostics), stale flag. `Gap`: calculated only from reviewed partial/gap rows; not manually duplicated. `Action`: owner/due/state/note linked to control|subject. Changing mapping/profile conservatively invalidates all decisions; scope changes invalidate subject decisions. Recording fresh evidence does not automatically regrade a control. Sign-off is invalidated on relevant edits and blocked by mapping issues or no assessed statutory tests.

## Catalogue and legal scope

The 35 controls in `references/controls.json` are copied from the user's prior independent Complira assessment kit, not the third-party repo. `public/core/catalog.mjs` is the runtime generated mirror. 31 readiness controls and 4 operational diagnostics; five additional system-level maturity diagnostics (access, encryption, logging, recovery and detection). These are not a complete regulatory audit. A risk or maturity target is a product-defined planning rubric, not a statutory score. Version pinned as `2026-12-12.v1-scoped.1`. Update with new version, diff sources and require reassessment; do not silently upgrade old results. Legal register is in the skill references. Verify subsequent notifications and exemptions on each report date.

Entity scope is used for organization-wide controls; activity scope for collection/purpose/consent/processor/retention/children/transfers; technical diagnostic scope per system. Human confirmation required for grounds and role. If an activity is processor-only, review which fiduciary obligations apply, do not automatically exclude any control merely because sector or a website keyword suggests it. Scope unknown is included in coverage denominator. No sector rules automatically applied. For future overlays: source URL, regulator, instrument/paragraph, effective date, verified date, reviewer, exact licence/business triggers, version, retention clock and binding/advisory flag; independently author and verify each rule; unverified rules excluded from scoring.

## Scoring

Weighted evidence coverage = 100 × reviewed applicable readiness-instance weights / (applicable + unresolved instance weights). Readiness = 100 × sum(weight × status value)/reviewed weights; supported=1, partial=0.5, gap=0. Below 40% weighted coverage suppress readiness. If no eligible controls, show no metric. Weight and threshold are planning defaults. More mapped activities can increase denominator; compare like-for-like scope/version and disclose changes. Diagnostic rows excluded. Reviewed gap and partial risk ratings only with explicit reviewer likelihood and impact (1–3) and rationale: score 1–9, High ≥6 (30-day target), Medium ≥3 (60-day target), Low ≤2 (90-day target), unrated if missing. Unknowns are evidence requests, not failures. Technical recorded maturity 0–4 capped at 0 without internal evidence, 2 with documented evidence, 4 with reviewer-asserted operating evidence; standard target 3/elevated target 4. This is illustrative, not proof or legal minimum. Reviewer sign-off may leave explicitly documented unknowns; not certification.

## Scanner security and limitations

POST body: `{urls:["https://approved.example/privacy"],authorized:true}`, Bearer token in header (never persisted). Requires `ASSESS_SCAN_ENABLED=true`, `ASSESS_SCAN_TOKEN` ≥24 chars, `ASSESS_SCAN_HOSTS` comma-separated exact host names. Same host, 1–3 explicit URLs. HTTPS only, default port, no credentials, IP literal, query, fragment or redirects; conservative ASCII path; DNS A lookup only, all addresses must pass IPv4 special-use rejection; pinned HTTPS connection with normal TLS hostname verification; 5s request limit, 256 KiB HTML, identity encoding, no cookies/login/form submission. Error results shown separately, never graded. Static lexical extraction of form metadata and links, basic comparison of telephone/email/birth-date terms against a supplied privacy-path page. Not full parser, crawler, cookie audit or dynamic browser. No raw page snapshots or input values returned. GET sample extracts fictional trial and notice HTML with same logic. SHA256 refers to the retrieved HTML bytes decoded as UTF-8 before hashing; not a signed legal record.

Public preview must leave scanning disabled. Before any remote deployment enabling scanning: independent SSRF and DNS/rebinding tests in a real network, isolated egress proxy/firewall, host authorization workflow, robots/terms review, durable per-tenant quota, rate limits, concurrency, request logs without secrets, data minimization, safe parser (e.g. reviewed Cheerio), browser isolation if needed. Do not expose an unrestricted arbitrary-URL crawler.

## Production roadmap after synthetic demo

1. Authenticated `/app` workspace using Next.js or existing frontend with authenticated backend; keep public demo separate. Server sessions, organization memberships, least-privilege authorization for every action, invitation/revocation and MFA where appropriate.
2. PostgreSQL tenant-scoped schemas: engagements, profiles, activity/system/vendor/flow, evidence, decision revisions, catalogue versions, actions, audit events and report snapshots. Composite foreign keys/tenant scope, transactions and RLS or equivalent enforced access. No trust in browser-scoped records or reviewer names. Keep client-side demo disconnected from real data.
3. Private object storage for redacted evidence; size/type validation, malware scan, content hash, expiring signed access, retention and deletion. Technical evidence needs technical reviewer; legal sign-off needs authorized reviewer. Immutable audit history and complete report snapshots, explicit reassessment triggers; independent review.
4. Separate scanner worker with authorization, outbound controls, job queues, retries/limits and telemetry. Full page coverage and dynamic testing remain opt-in and authorized.
5. Independent legal/security review, test restoration, cross-tenant attacks, privilege escalation, evidence access, export security and compliance of Complira itself. Only then support actual client data. No independent legal/security review or public deployment has yet occurred.
