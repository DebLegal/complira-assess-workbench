# Reference repository review and independent implementation boundary

Reference: https://github.com/siddharthaiyar9-lang/dpdpa-engine (Everything TMT's DPDPA Playbook, Siddharth Aiyar).
Reviewed using GitHub read access: 2026-12-12. Main tree SHA returned by GitHub: `782be71bc790b98f9570d7d320bca53ef13e5f06` (tree identifier, not a commit claim). Repo package version 0.19.0, library v1.4.0. The full recursive tree was retrieved (not truncated); the key files below were read, some large files were reviewed through extracted relevant definitions/logic. Upstream tests were inspected, not run. No files were copied from upstream or pushed to GitHub.

## Architecture actually observed

| Reference file | Observed design | Complira independent implementation |
| --- | --- | --- |
| README.md, package.json | Local assessment playbook; Next.js 15, TypeScript, file store; no real login | Dependency-free Node application with Vercel API functions; browser-local demo; later authenticated backend |
| src/types.ts, src/conditions.ts | Register of activities, flows, systems, counterparties; conditional scopes | Own entity schema and stable subject keys, evidence-backed tri-state scoping |
| src/scoping.ts | Conditional scoping questions activate overlays and follow-ups | Own ten applicability fields per organization/activity; unresolved scope stays unknown; sector rules extension contract only |
| src/gaps.ts, src/workspace.ts | Atomic results, derived gap register, subject work queue | One decision per control/subject key; derived gaps, questions and actions; no duplicate manual gap entry |
| src/rules.ts | Evidence quality limits and reviewer-role constraints; mapping gate | Separate reviewed evidence types, matching subject/control, conservative stale-result invalidation, simulated sign-off gate |
| src/scoring.ts, src/workshop.ts | Deterministic risk bands; reviewer escalators | Independent 3×3 likelihood/impact rubric with reasons; no score on unknowns; no automatic escalator |
| src/retention.ts | Activity retention and comparisons against sector rules | Retention metadata and evidence-backed DPDP controls; structured sector duration comparison deferred |
| src/library.ts, library/v1.4.0/manifest.yaml | Validated versioned rule library and targets | Own 35 control catalogue and 5 diagnostics, version-pinned; verified sector overlays deferred |
| lib/store.ts, lib/evidenceFiles.ts | Local JSON, file hashes and local access simulation | Browser-local metadata; snapshot SHA256 from server captures; no raw uploads; production storage later |
| app/assess/[subject]/page.tsx, app/gaps/page.tsx, src/views.ts | Subject work queue, gap table, coverage, sector views | Eight-view workbench with filters, reviewed evidence and exports; no upstream layout copied |
| tests/engine.test.ts | Tests for applicability, evidence, targets and risk logic | Independently written regressions with separate rubric and expected outputs |

## Licensing

- [README](https://github.com/siddharthaiyar9-lang/dpdpa-engine/blob/main/README.md), [LICENSE](https://github.com/siddharthaiyar9-lang/dpdpa-engine/blob/main/LICENSE), [LICENSE-CONTENT.txt](https://github.com/siddharthaiyar9-lang/dpdpa-engine/blob/main/LICENSE-CONTENT.txt), [NOTICE](https://github.com/siddharthaiyar9-lang/dpdpa-engine/blob/main/NOTICE).
- Upstream code is GNU AGPL-3.0; hosted modified versions trigger AGPL network source obligations. NOTICE specifies preservation of its attribution for conveyed/offered software.
- Rule library, rule imports and playbook guide content are CC BY-NC-SA 4.0. Commercial use requires separate permission unless another lawful basis applies. Open source does not mean unrestricted use of the content.
- Complira uses independent functional ideas and its existing independently authored 35-control catalogue sourced from public law. Do not import upstream code, YAML, sector spreadsheets, guide text, CSS or branding into a proprietary product. Seek a licensing/legal review before deciding to fork instead.

## Distinguishing added features

Website scanning is a Complira addition, not a feature identified in upstream README or source tree. The previous Complira design is retained as a separate company-level regression engine. This workbench extends it to scoped tests. The upstream is broader in sector overlays, team roles, file attachments, detailed technical library and retention comparator; this build does not claim parity in those areas. It intentionally prioritizes a runnable minimal product and evidence integrity over unsupported automation.
