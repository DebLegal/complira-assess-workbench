# Complira Assess 2.0 release verification

Executed on 12 December 2026 in the Cloud checkout based on `9eb05ac`, with Node.js 24.22.3, npm 11.19.1, Python 3.12.14, Playwright 1.62.0, and Chromium 156. The release checks used fictional workspaces and a local server started with `npm run dev` and `ASSESS_SCAN_ENABLED=false`. Playwright and Chromium were already available.

The checkout did not include `.agents/skills/dpdp-gap-assessment/SKILL.md`. The review used the tracked [reference-v1 skill](reference-v1/SKILL.md) for workflow context and the current [architecture](ARCHITECTURE.md) and [acceptance criteria](ACCEPTANCE_TESTS.md) for the scoped application.

## Changes verified

- The legacy CLI reads the tracked catalogue directly. The test suite ran in a clean source copy without the onboarding symlink, and all four legacy reports matched their expected JSON fixtures exactly.
- The sidebar announces view names without decorative numbers. The keyboard skip link focuses the current view without changing routes, and dialogs have accessible names. The prior browser test timed out on an exact-text locator that omitted the displayed number. The release test uses accessible link names and checks the active route and heading.
- Declaring scope applicable or excluded requires matching internal evidence and a nonblank rationale. The scope summary uses the same applicability rules as the engine.
- The matrix displays reviewer risk alongside technical maturity. A stale technical decision retains its saved review for reassessment, while the derived matrix and report withhold its effective maturity until reassessment.

## Executed checks

| Check | Result |
| --- | --- |
| `npm test` | 39 passed, including legacy, scoped engine, scanner guard, risk-band, and eight-view DOM harness checks. |
| `npm run build` | Passed. Syntax-checked nine JavaScript files. |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p test_extractor.py` | Four passed. |
| Local HTTP | `GET /` returned 200 and served the application. `GET /api/sample` returned 200 and included two fictional captures, telephone field metadata, and the N02 collection-to-notice review candidate. `POST /api/scan` returned 400 with the disabled-scanner message. |
| Chromium browser workflow | Passed at 1440 × 900 and 390 × 900. Visited all eight views with no document overflow or uncaught page errors. Verified sample capture, subject-bound evidence, evidence selection during review, matrix filtering, risk and action plans, and removal of the resolved vendor-contract gap. |
| Browser editing and review | Both viewport runs verified scope, data flow, and profile edits. Scope changes staled only the affected subject's reviews. Register and profile changes staled prior decisions. An unreconciled flow blocked simulated sign-off. |
| Browser exports and persistence | Both viewport runs parsed the CSV and JSON downloads, checked the updated review and linked evidence, and verified that a snapshot, sign-off, and profile edit survived reload. The print button invoked the print handler and Chromium generated an A4 PDF using the print layout. |

The independent catalogue still has 35 controls and five system diagnostics. The scoped MapleStack fixture produced 66 assessment rows, 15 reviewed gap or partial results, 50.3% weighted coverage, and 46.3/100 readiness. Readiness was suppressed for RiverLoom at 30.7% coverage and Nilgiri at 28.4%.

## Reproduce the browser check

Start the local workbench with live scanning disabled. With Chromium already installed, point the optional Playwright suite at its executable.

```sh
ASSESS_SCAN_ENABLED=false npm run dev
```

From a second terminal in the checkout:

```sh
TEST_CHROMIUM=/usr/bin/chromium PYTHONDONTWRITEBYTECODE=1 python3 tests/test_browser.py
```

Omit `TEST_CHROMIUM` when using a browser installed by Playwright. `TEST_URL` can point to another local instance.

## Release boundaries

The local synthetic demo was verified. Vercel build and deployment, hosted HTTP checks, and live outbound scanner tests were outside this run. The environment uses browser-local records and simulated reviewer sign-off, with no database, AI API, or real client uploads. Production authorization, tenant isolation, and independent legal and security review remain outside the demo.

## Deployment handoff

The release rerun on 12 December 2026 passed all 39 Node tests, the nine-file build check, four Python extractor tests, and the complete Chromium workflow at both viewport sizes. Direct local calls to the Vercel handlers returned 200 with the fictional sample captures, 405 for an unsupported sample method, and 400 for the disabled scanner. The Cloud proxy denied outbound access to the Vercel dashboard and API, and no authorized Vercel connection was available. The Vercel deployment and hosted browser checks remain unrun.

1. In an authorized [Vercel account](https://vercel.com/new), create a Vercel project for the public synthetic demo. Give the Vercel GitHub integration access to the private `DebLegal/complira-assess-workbench` repository and import it. Use the verified `complira-assess-2-release` branch as the production branch for that demo project.
2. Use the included `vercel.json` with Framework Preset **Other**, the repository root, Node.js **22.x**, build command `npm run build`, and output directory `public`. The project has no dependencies to install.
3. Set `ASSESS_SCAN_ENABLED=false` for Production and Preview. Use only fictional data. Deploy and confirm that the intended public deployment opens without an account prompt.
4. Open the exact HTTPS URL Vercel returns. Check that `GET /api/sample` returns the two fictional captures and that an empty JSON POST to `/api/scan` is rejected with the disabled-scanner message. Run `TEST_URL` against that URL with the browser command above to verify overview, mapping, review, roadmap, CSV and JSON exports, and persistence. Record the URL and actual hosted results in this report.
