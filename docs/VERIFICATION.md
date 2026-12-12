# Actual verification report

Environment: Node v22.16.0, npm 10.9.2, Python 3.13.5. No npm dependencies required by new runtime.

- `npm test`: **38/38 passed**, including 18 earlier company-level engine tests, 19 new scoped/scanner tests, 1 eight-view DOM harness test. (The harness is not a visual browser test.)
- `python -m unittest discover -s tests -p test_extractor.py`: **4/4 passed** for prior offline Python extractor.
- `npm run build`: **9 JavaScript files syntax-checked**, no errors. This build checks ES modules; it is not a Next.js production build.
- Local HTTP smoke tests: `/` 200; `/api/sample` returned two fictional captures and five first-page candidates; `/api/scan` default disabled returned 400 as expected.
- Example metrics from executed scoped engine: MapleStack 66 rows, 18 reviewed applicable readiness rows of 37 possible, 50.3% weighted coverage, 46.3/100 assessed readiness, 15 gap/partial rows including diagnostics. RiverLoom: 30.7% weighted coverage, score suppressed; Nilgiri: 28.4%, score suppressed.
- Real Chromium navigation attempted: `net::ERR_BLOCKED_BY_ADMINISTRATOR` at localhost. Browser tests are supplied, NOT passed. No desktop screenshot claimed. npm registry DNS also returned EAI_AGAIN; no React/Next dependencies installed. Independent Node implementation chosen to avoid that dependency.
- Actual external live scan not run; no approved target/network in this environment. Unit tests cover rejection and static parsing but do not establish complete SSRF safety. Keep disabled on public deployment.
- Vercel not connected/deployed; no public URL verified. GitHub upstream read only, no repo write.
- No external legal/security assurance, real tenant database or file uploads. Browser-local simulation only.
