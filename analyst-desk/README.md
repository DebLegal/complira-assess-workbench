# Complira | Codex build and operating guide

## Run the supplied build

1. Extract the ZIP to a folder such as Documents/Complira. Open that folder in Codex or VS Code. The root contains dist/index.html, test.cjs, README.md and PROMPTS.md.
2. Use Node.js 22 or newer for the checks and Python 3 for a local web server. The app itself uses HTML, CSS and plain JavaScript. There is no package installation, API key, cloud account or build step.
3. In the project terminal run the following. On macOS or Linux replace py -3 with python3.

```powershell
node --version
node test.cjs
py -3 -m http.server 8080 --bind 127.0.0.1 --directory dist
```

4. Visit http://127.0.0.1:8080/ and keep the terminal running. Stop with Ctrl+C. If the port is busy use 8081. Storage belongs to a browser, profile and origin, so changing ports creates a separate local workspace. The private hosted version also has separate storage.
5. Open PROMPTS.md. Use the master prompt first and send each numbered prompt as a separate Codex task. Review the changed files, test output and limitations before the next stage. Keep the local pilot available until migration passes.
6. To track changes in a fresh extracted folder, run git init, git add README.md PROMPTS.md test.cjs dist/index.html and git commit -m "Baseline Complira pilot". Skip initialisation inside an existing repository. Keep exports, credentials and client material out of Git.

## Run a first assessment

| Stage | Participants | Minimum outcome |
|---|---|---|
| Kickoff | Sponsor, privacy lead | Entity alias, business unit, products, jurisdictions, named roles, review date |
| Scope | Privacy, business owner | Answer all 16 questions. Record uncertainties as open questions in Operations. Review all exclusions before relying on a score. |
| Map | Product, IT, HR, procurement | For each purpose document source, system, data categories, basis, recipient, destination, retention and owner. Record separate vendor entries. |
| Test | Analyst, control owner | Review applicable controls with dated evidence IDs. Unknown means evidence is unavailable. Fail indicates a negative result. Partial indicates incomplete operation. |
| Results | Analyst, sponsor | Read coverage first, then readiness, then critical findings. Review every critical issue independently of the percentage. |
| Correct | Owner, reviewer | Record action, owner, target date and test procedure. Keep the finding open through implementation. Retest and record evidence plus reviewer for Verified. |
| Maintain | Privacy operations | Review records for notices, choices, requests, vendors, incidents, DPIAs and deletion. Export a snapshot each cycle. No background jobs run. |

The first visit opens enterprise onboarding. Returning users can choose New engagement. The Acme example is fictional. An engagement is a local record, not an authenticated tenant. A separate representative cannot securely submit responses remotely in this build.

## Read the charts

Readiness = verified / all active controls. Coverage = recorded responses / all active controls. Both round to a whole percent. Unknown counts as recorded and unresolved. Untested contributes to neither numerator. Fail, Partial and Unknown enter the gap register. The assessment ring includes all active tests. The priority pie contains only open findings. Zero findings with zero coverage provides no assurance. Priorities are analyst choices and no statutory score exists in this app.

For example, in a fresh workspace with all 45 controls active, verify one with synthetic evidence, fail one and leave the remaining 43 untested. Expect 2% readiness, 4% coverage and one gap. Verify the failed item after retest and expect 4% readiness, unchanged coverage and no open finding. Test the chart with print preview and background graphics enabled.

## Verification checklist

- Test fresh onboarding, required fields, duplicate alias, reload and company switching.
- Mark children No, confirm two linked checks leave the denominator, then Unsure and confirm they return. Historical answers reappear and need manual revalidation.
- Verify a control without a reviewer and expect rejection. Record an owner and overdue date on a failed test and inspect the dashboard.
- Add a processing record, vendor and synthetic rights request. Close only with evidence. Check the activity history.
- Inspect Results, Report, JSON export and CSV. CSV exports the complete register for the view regardless of text filters. JSON is an export only. Never clear browser data without a separate record.
- Run node test.cjs after changes. These are logic and rendering smoke tests using a simulated document. Real browser interaction, accessibility, authorisation and security tests remain separate.

## Technical map and limitations

The editable source is dist/index.html. questions, modules and controls define the policy content. active, gap, pass and pct select and calculate. startCompany creates the local engagement. stage, stepper, visuals, pie and guidance render the journey. draw builds page content. save writes the full workspace to localStorage under compliraDesk3. No server receives entries. Never use identifiable employee or customer data in this pilot. Multiple tabs can overwrite each other. The legal atlas is a review aid. Verify current Gazette text, corrections, sector directions and commencement before each release. The Research view includes public competitor sources and an architecture roadmap.

## Production release gates

Separate tenant access, identity, recovery, evidence access and security review come before live customer onboarding. Require independent legal review of control versions, accessibility checks and a successful restore drill. Do not migrate old records by default. Use synthetic fixtures to validate the migration, reconcile counts and require the company administrator to opt in. Build production work on a separate branch and deploy to private staging first.

## Vercel

Use analyst-desk as the project root on the codex/complira-analyst-v2 branch. The build runs the regression checks and serves dist. No environment variables are required. Use synthetic records only.
