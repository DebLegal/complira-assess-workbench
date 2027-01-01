# Complira | Master Codex prompt

Paste the block below into Codex with this folder open. The first run should complete the baseline audit and first implementation milestone. The following blocks divide the remainder into reviewable changes.

```text
Act as lead product engineer, privacy operations analyst and test engineer for Complira, an India-focused enterprise DPDP readiness workspace. Inspect the repository and its instructions first. Read README.md, dist/index.html and test.cjs. Run node test.cjs before editing. Preserve existing user changes, branding, legal citations, export formats and browser data. If a production framework already exists integrate into it. Otherwise keep the standalone build runnable and create the production application under apps/web using Next.js App Router, TypeScript, PostgreSQL, Prisma and a maintained authentication library. Use a separate feature branch where possible. Do not force push, provision paid resources, publish externally or request production data.

The product starts with enterprise onboarding. Separate the company respondent, evidence owner, analyst, independent reviewer and sponsor. Design for an analyst managing multiple engagements. First visit should present company setup, with sample data deliberately separated. Keep a persistent progress indicator, resume point, clear next action, accessible keyboard navigation, responsive sidebar, and plain English. Use white, navy and teal with labelled amber and red findings. Use the supplied interface as the functional baseline and these editable visual references if accessible https://www.figma.com/design/IX3G988oOaX5ExHGEnicwI . Proceed from local source if Figma is unavailable.

Implement numbered milestone 1 below now. If it is not included in my message, read PROMPTS.md. Record subsequent milestones in a checklist. Deliver working code and migrations, not a plan alone. Use synthetic examples and local development services. Never silently replace failed integrations with mock successes. For every milestone add tests for positive, negative, empty, failure and cross-company cases. Run lint, type checks, automated tests and production build where supported. Report files changed, commands actually run, failures, manual verification steps, rollback and remaining risks. Never claim certification or automatic compliance. Do not invent legal citations, effective dates, regulatory submissions or vendor internals.
```

## 1. Identity and tenant boundaries

```text
Implement the foundation. Add local PostgreSQL development setup, .env.example without secrets, migrations, synthetic seed data and documented setup commands. Model Organisation, User, Membership, Engagement, Assignment and AuditEvent with tenant-bound foreign keys. Support multiple memberships and authorise every read, write, export and file lookup on the server. Enforce tenant separation in the database as defence in depth. Use authenticated sessions, secure cookies, expiry and CSRF protection. Implement an organisation selector and invitations with expiry, revocation and single use. Keep email delivery local in development. Add tests where user A requests tenant B records by identifier and where a respondent tries to approve its own evidence. Reject both. Keep dist/index.html unchanged as fallback.
```

## 2. Company onboarding and assessment setup

```text
Build a saved multi-step wizard. Capture entity, sector, products, locations, employee and customer volume bands, business functions, executive sponsor, privacy contact, technical lead, reviewer, review date and boundaries. Assign a respondent per function. Import the 16 existing scope questions with stable identifiers. Add conditional follow-ups for children, guardians, vendors, workforce, international transfers, sector regulation, SDF designation and exemptions. Accept Yes, No and Unsure with rationale and evidence reference. Show the exact checks added or removed before committing changes. Preserve historical responses, flag reactivated evidence for retest and require analyst approval of exclusions. Negative territorial scope or uncertain role requires legal review. Block final sign-off while material ambiguity remains. Test resume after browser restart and concurrent edits.
```

## 3. Processing inventory and legal control library

```text
Create linked processing activities, data categories, systems, processors, sub-processors, transfers, retention rules and evidence records. Provide an accessible source-to-system-to-recipient map and equivalent table. Detect conflicts such as vendors excluded while an external processor is mapped. Seed all 45 baseline checks with stable IDs and versioned legal references. Keep law, analyst interpretation and internal best practice separate. Record primary URL, instrument, section or rule, applicability, effective date, last reviewed date and reviewer. Verify official text and corrigenda before marking content approved. Preserve unverified content as draft. Build a searchable legal atlas with decision flows and direct links. Include Act, Rules, IT Act, SPDI transition, CERT-In and sector-specific review queues. Do not classify every organisation as SDF or Consent Manager. Test a change of law without modifying a signed historical assessment.
```

## 4. Assessment engine and visual results

```text
Build a pure scoring module shared by server, UI, PDF and CSV. Support verified, partial, fail, unknown, untested and approved exclusion. Readiness = verified / active. Coverage = recorded / active. Exclude only approved exclusions. Show N/A when there are zero applicable controls. Display exact counts, rounded percentages, separate current duties and future readiness, and show unresolved scope. Never award partial credit by default. Require reviewer identity, evidence ID, test date and a result before verification. Create an assessment outcome doughnut, open priority pie, horizontal domain bars, overdue owner table and historical trend from signed snapshots only. Each segment drills into the exact controls and has an accessible table. Add print CSS. Test 10 active checks with 4 verified, 2 partial, 1 fail, 1 unknown and 2 untested. Expect 40% readiness, 80% coverage and 4 findings. Test zero gaps, critical gap despite high score, duplicate responses, evidence expiry and rounding.
```

## 5. Remediation and supporting operations

```text
Generate one open finding per engagement, control and subject. Store evidence gap, risk, legal link, root cause, corrective steps, accountable owner, due date, retest procedure and closure decision. Implement Open, Assigned, In progress, Awaiting evidence, Retest, Closed and Reopened. Require independent approval and preserve all transitions. Add separate workflows for rights requests, grievances, consent and withdrawal, processor agreements, retention and deletion, incidents, DPIA and open questions. Use purpose and notice versions. Track vendor acknowledgement separately. Calculate incident obligations only from approved rules and timestamps, distinguishing awareness from receipt and CERT-In from DPDP. Require human approval for notices. Never send anything during tests. Show overdue and upcoming tasks with deduplicated reminders and escalation logs.
```

## 6. Evidence, reports and release

```text
Implement private evidence storage with tenant-scoped access, expiring downloads, file size and type checks, malware scanning, retention and access logs. Minimise personal data and mask previews. Add versioned management PDF, analyst workbook, findings CSV and signed review snapshots. Include scope exclusions, unresolved items, methodologies, evidence index, action owners and dates. Add an explicit opt-in import for the legacy JSON export with validation, dry run, deduplication and rollback. Build automated browser tests covering onboarding through gap closure, keyboard and mobile layouts, chart-to-table reconciliation and export isolation. Test backup restoration and unavailable dependencies. Document local setup, private staging, environment variables, migrations, monitoring, rollback, incident ownership and remaining legal and security approvals. Produce a release readiness checklist. Never deploy real customer records or send external communications as part of this task.
```
