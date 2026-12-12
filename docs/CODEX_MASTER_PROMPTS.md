# Two optimized prompts

## Prompt 1 — complete and verify the existing workbench

```text
Complete Complira Assess 2.0 using the existing runnable project, not the old PrivacyOps or a static mockup. Read AGENTS.md, .agents/skills/dpdp-gap-assessment/SKILL.md, docs/ARCHITECTURE.md and docs/ACCEPTANCE_TESTS.md. Do not copy upstream AGPL code or noncommercial rule content. Preserve the independent 35-control catalogue, 5 system diagnostics, scoped entity/activity/system tests, evidence, derived gaps, coverage, risk, action plans and reports. Start with npm test, npm run build and npm run dev. Verify all eight views, editing, evidence review, sample capture, stale invalidation, risk, exports, local persistence, desktop/mobile. Install Playwright only for browser tests if needed. Fix real defects without weakening tests. Keep live scan disabled, no database or AI API. Write actual results in docs/RELEASE_REPORT.md. Do not claim unrun tests passed. Do not stop at a plan.
```

## Prompt 2 — deploy and verify real URL

```text
Read the release report and docs/BUILD_SEQUENCE.md. Run tests and build again, then commit verified source to the private Complira Assess repository. Deploy the public synthetic-only preview on Vercel using the included config if an authorized connection exists. Keep ASSESS_SCAN_ENABLED=false and never use real client data. Open the actual HTTPS URL and test overview, mapping, sample capture API, review, roadmap, CSV/JSON and persistence. Fix failures and document the verified URL and actual results. If no connection exists, provide import steps rather than invent a deployment URL. Do not convert to Next.js unless explicitly requested; this working Node + Vercel-function app is the baseline.
```

## Optional later production conversion (not first build)

```text
Migrate this verified synthetic workbench to authenticated Next.js /app with a separate public /demo. Preserve domain engine tests and catalogue. Implement database tenant isolation, server authorization, secure evidence storage, immutable audit and separate authorized scanner worker with durable rate limits/egress controls. Execute real security and browser tests. Keep customer use disabled until release gates pass. Do not promise zero errors or compliance certification.
```
