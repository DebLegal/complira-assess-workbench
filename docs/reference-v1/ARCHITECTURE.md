# Complira Assess — technical/product implementation contract
## Scope
New repository, separate from PrivacyOps. First release: private or restricted Vercel demonstration of website surface review and guided company assessment. Not a full statutory audit, penetration test, consent platform, chatbot, or compliance certificate. Initial demo needs no LLM or database. A public visitor may run fictional sample assessment and inspect matrix. Live scanning only with server allowlist, authorization, protection, tested network guard, and operator-controlled switch. Browser-local persistence for synthetic assessment and minimized authorized public-site excerpts only; no confidential documents or real personal records. Export/delete local workspace. Before real multiuser use add auth, encrypted tenant database, RLS, retention/deletion controls, private evidence and audit logs.

## Stack and deploy
Use current supported Next.js App Router, React, TypeScript strict, Zod, Cheerio, a maintained IP parser, Node HTTPS controlled lookup, Vitest, Playwright. Pin compatible supported stable versions in package-lock; no invented versions. CSS modules or Tailwind, simple lucide icons optional. System font; no build-time Google fonts. Route handlers Node.js runtime; scan endpoint dynamic/no-store. Vercel standard Next.js runtime, not static export. Check plan timeouts, access controls and deployment costs. Node 22 LTS or current supported LTS aligned with Vercel. Add favicon and responsive metadata. No SDK for consent or browser automation in initial static crawler. Optional later sandboxed browser worker; not Chromium inside main function. Avoid new AI integrations before deterministic accuracy measured.

## Repository
```
app/                       # Next.js routing directory (or src/app, not both)
  page.tsx                 # redirect / to /app
  app/                     # literal URL prefix
    page.tsx               # assessment workspace
    scan/page.tsx          # input URL, scope and scan result
    evidence/page.tsx      # evidence and page ledger
    assessment/page.tsx    # guided internal questionnaire
    matrix/page.tsx        # scoped controls, drilldowns
    roadmap/page.tsx       # fixes/evidence requests, owners and dates
    report/page.tsx        # report, comparison and export
  api/scan/route.ts        # guarded, bounded server-side fetch
  api/assess/route.ts      # optional pure validated evaluator
  api/health/route.ts      # no secret or internal metadata
  layout.tsx
components/                # UI, wizard, drawer, tables, empty/loading/error states
lib/domain/                # catalog, schemas, scorer, roadmap, comparison
lib/scanner/               # URL guard, transport, discovery, parse, normalization
lib/storage/               # versioned local browser storage + export/import
fixtures/                 # synthetic site captures and business cases
.agents/skills/dpdp-gap-assessment/ # authoritative assessment procedure
engine/                   # tested reference scoring CLI; port/reuse in app
```
`app/app/...` is not a typo: Next.js filesystem app directory itself is not a URL segment; nested literal `app` produces `/app`. Use route groups for shared shell if helpful. Add `/demo` shortcut optional, preserve same state. Never use HTML iframe or hardcoded fake scan delay.

## UX contract
Professional light workspace with Complira navy #071826 and orange #E86F24, consistent 8px spacing, responsive navigation, usable table overflow, focus states and accessible dialogs. Dashboard shows selected assessment, scope, phase, last scan, observed gaps and unknowns separately. Primary CTA New assessment. Step 1 URL/segment/mode/permission, step 2 actual scan progress/status, step 3 guided questions, step 4 review and score, step 5 report. Website mode can run without intake but does not silently fill legal facts. Users can start empty, load fixtures or re-run. Include table with control ID, domain, provision, applicability, status, confidence/evidence, owner, recommended action; filtering, sorting, expandable drawer with exact source and explanation. User can correct a field or review status with reason, rerun/recalculate. Approvals simulated in demo and labeled. Incomplete scope and low coverage block whole-business readiness score. Compare previous assessment versions only with aligned denominators and rules.

## Architecture and data lifecycle
Input → authorized scan → page ledger and evidence → candidate generation → scope intake and internal evidence references → reviewer decisions → pure assessment engine → gap matrix → tasks and report. Keep immutable snapshots on each run; edits create new versions. Records: Assessment(id,organization,segment,mode,asOf,ruleVersion,status); PageCapture(id,assessmentId,url,status,method,observedAt,digest); Evidence(id,pageId?,kind,locator,excerpt,capturedOn,verification); ScopeDecision(activityId,key,value,reason,evidenceIds,reviewer,date); Observation(controlId,activityId,status,reason,evidenceIds,reviewer,date); Finding(controlId,scope,status,sourceIds,reason,version); Task(findingId,type,owner,priority,dueDate,acceptanceCriterion,status); Report(snapshotId,createdAt,metrics,scope,legalVersion). Reference engine accepts consolidated scope and one result/control; app must avoid losing activity-level exceptions and document aggregation. Store versioned JSON with schema validation and storage quota handling. Invalid local data triggers explicit recovery/export/reset, not silent pass. In demo all editing and reviewer simulation is local, no trusted auth. Never store tokens or confidential files. No raw HTML rendering.

## Scoring / reports
Use existing engine/assessment.mjs and tests as executable oracle. Port to TS with parity tests if necessary; import JSON catalog in client-compatible manner, no fs in browser. Use weighted coverage and assessed readiness with <40% suppression. Keep diagnostic proxies separate. Include scope, effective dates, evidence requests, 30/60/90 tasks, caveats and reviewer decisions. Provide JSON, safe CSV and printable report; optional real PDF via browser print, not pretend export. Show score version and coverage beside each metric. For re-scan, diff exact captured excerpts and sources; status change is not legal resolution unless new evidence reviewed. No automatically verified closure.

## Operational modes / credentials
Fixture mode: no API key, no database, no live network. Local live pilot: server-side `ENABLE_LIVE_SCAN=true`, `SCAN_ALLOWED_HOSTS=exact,host,names` and authenticated/protected access. Default false/empty. Vercel protection is an external setup gate; do not rely on hidden UI or header supplied by user. If public unrestricted scanning desired later, provision a real rate-limit store/egress worker and auth or durable abuse controls. Optional LLM extraction later uses a server-only key, structured outputs, no private data unless contract/security review, exact source excerpts validated and no model-scored legal conclusions. Codex skill is for development/workflow; the deployed app must implement deterministic logic and does not execute SKILL.md automatically. Optional private customer SaaS requires database and auth before handling client evidence.

## Release criteria
Run typecheck, lint, unit, browser tests, npm build and production server smoke. Test fixture parity, live fetch controls with mocks and controlled authorized host, SSRF negative cases, XSS, prompt injection, failed fetch, JS-only, incomplete scope, source attribution, score suppression, no duplicated findings, old/new scope changes, review role simulation, export and reset. Vercel deployment and actual HTTPS URL must be verified separately. Fail closed for live scanning; no untested deployment claims. Independent legal/security review before paid report or production release.
