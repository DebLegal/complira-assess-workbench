# Complira Assess | Engagement workbench 2.0

A separate, runnable DPDP readiness assessment app for Indian SaaS, D2C and edtech. It is inspired by the workflow of Everything TMT's DPDPA Playbook; the source and catalogue are independent. See `docs/REFERENCE_REVIEW.md` for the inspected revision and licensing boundary.

## Quick start — no npm packages or AI key required

Install Node.js 22 or newer. Extract the ZIP, open a terminal in the folder containing `package.json`, and run:

```sh
npm test
npm run build
npm run dev
```

Open **http://localhost:3000/** on the same machine. Use the eight sidebar views, or the sample capture exercise in Website evidence. This is a server-served application, not a downloadable standalone HTML demo. The URL is local only. For a public HTTPS URL, use the Vercel instructions in `docs/BUILD_SEQUENCE.md`. No hosted URL is supplied because no authorized Vercel deployment was performed.

## Current functionality

- Engagement profile and subject-level scoping with evidence-backed exclusions.
- Activities, flows, systems, vendors, retention metadata and mapping reconciliation.
- Real sample extraction and collection-to-notice comparison through `GET /api/sample` (synthetic pages); restricted authorized remote static fetch through `POST /api/scan`, disabled by default.
- 35 independently authored DPDP/readiness controls plus 5 separate technical maturity diagnostics. 66 generated test instances for the sample's two activities and two systems.
- Evidence metadata, atomic reviewer decisions, separate readiness and weighted coverage, risk ranking and action plans. Unknowns are not legal failures; changes to profile or map conservatively invalidate previous reviewed decisions.
- Simulated reviewer sign-off, snapshot summaries, local persistence, CSV and JSON exports and browser print.
- Three fictional scenarios and blank workspace. MapleStack: 46.3/100 readiness, 50.3% coverage, 15 reviewed gaps/partial controls including technical diagnostics. No legal certificate.

## Important limits

No real auth, team permissions, database, protected document uploads, sector-rule overlay library, browser-rendered crawl or unrestricted scan. Store fictional/redacted metadata only; do not enter personal or confidential data into a public demo. The scanner is not a proof of legal compliance. Public preview should leave `ASSESS_SCAN_ENABLED=false`; actual remote scanning requires an authorized exact host and secret token, isolated egress and abuse controls before production. Local browser data and sign-off can be changed by the visitor. The production release needs backend authorization, tenant isolation, secure evidence storage, audit and legal review. See `docs/VERIFICATION.md` for executed tests and blockers.

## Build with Codex

Read `docs/CODEX_MASTER_PROMPTS.md` and `docs/BUILD_SEQUENCE.md`. The application is already written. Use the prompt to verify, refine and deploy it, not regenerate another mock-up. The previous company-level CLI in `engine/` and its fixtures remain for regression; active UI uses `public/core/workbench.mjs` and `public/core/demo.mjs`. Historical specifications in `docs/reference-v1` are not the active implementation contract.
