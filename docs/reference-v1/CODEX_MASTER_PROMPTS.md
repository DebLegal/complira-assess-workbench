# Codex build — two prompts, not sixteen
Use the first prompt in the repository root. The second is the release/continuation prompt. Preserve fixtures and engine tests. No need to paste the long skill repeatedly.

## Prompt 1 — build the product
```
Build Complira Assess from scratch as a real Next.js App Router + TypeScript application. This is a separate DPDP gap assessment SaaS, not PrivacyOps. Read AGENTS.md, the skill and its references, docs/ARCHITECTURE.md, engine/assessment.mjs and tests. Use the catalogue and fixtures as the source of truth. Do not stop after planning.

In one task implement three internal checkpoints:
A. App shell, responsive professional UI, seven routes, typed state, fixture/empty workspace, real matrix and scoped questionnaire. Use the existing engine as test oracle; keep unknowns and legal phase correct.
B. Implement bounded authorized website scan with actual server-side network and extraction per SCAN_CONTRACT.md, candidate evidence and page ledger, review and remediation, coverage/readiness, comparison and CSV/JSON/print. Default live scan off; require exact allowlist and tested protected access. No fabricated scan results, no raw HTML, no external AI or database. Real scan and fixture mode clearly separated.
C. Run tests, fix reproducible failures and build. Preserve all evidence and source IDs. Add working error, loading, empty and partial states. Do not claim any legal certification. Create README and RELEASE_REPORT.md with real test counts and blockers. Commit reviewable changes. No deployment without authorization.
```

## Prompt 2 — finish, test and publish
```
Continue the existing Complira Assess build. Read BUILD_LOG/RELEASE_REPORT and test contracts, not all files again. Reproduce outstanding defects and repair minimally. Run actual typecheck, lint, unit, E2E and production build; test all three business fixtures and website-only case, controlled live scan, negative SSRF/DNS/redirect/limit tests, score suppression, evidence mapping, CSV, comparison and mobile layout. Do not weaken tests or enable unrestricted scanning. Report real PASS/FAIL/BLOCKED. If Vercel connection is authorized, deploy restricted synthetic demo first, verify its actual HTTPS /app and seven routes, and return the real URL. Otherwise commit and give exact import steps. Do not invent URLs or claim production security. Keep live scan disabled until all network and access gates pass.
```

## Optional recovery (only if interrupted)
```
Resume from the last verified checkpoint. Inspect git diff and test logs; do not rebuild or repeat the whole audit. Fix the first reproducible blocker, run relevant regression tests, finish remaining tasks and update RELEASE_REPORT with actual results.
```
