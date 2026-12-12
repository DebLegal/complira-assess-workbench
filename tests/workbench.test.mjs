import test from 'node:test';import assert from 'node:assert/strict';import{blank,derive,putEvidence,saveDecision,signOff,recordEvent,mappingIssues,toCSV,version,invalidateDecisions}from'../public/core/workbench.mjs';import{sample}from'../public/core/demo.mjs';import{target,publicIPv4,extract,scan}from'../server/scanner.mjs';
test('separate atomic subject rows and unique keys',()=>{const r=derive(sample());assert.equal(r.rows.length,66);assert.equal(new Set(r.rows.map(x=>x.key)).size,66);assert.equal(r.rows.filter(x=>x.id==='B02').length,1);assert.equal(r.rows.filter(x=>x.id==='N02').length,2);assert.equal(r.rows.filter(x=>x.id==='TC01').length,2);});
test('sample readiness, coverage and reviewed gaps',()=>{const r=derive(sample());assert.equal(r.metrics.coverage,50.3);assert.equal(r.metrics.readiness,46.3);assert.equal(r.gaps.length,15);assert.equal(r.gaps.find(x=>x.key==='V01|ACT-02').risk.score,9)});
test('unknown applicability cannot be excluded or rated',()=>{const w=sample();delete w.scope['ACT-01'].consent;const r=derive(w).rows.find(x=>x.key==='N02|ACT-01');assert.equal(r.status,'needs_review');assert.equal(r.risk,null)});
test('wrong-subject evidence rejected',()=>{const w=sample();const d=w.decisions['N02|ACT-01'];assert.throws(()=>saveDecision(w,'N02|ACT-02',d),/matching evidence/)});
test('website observation cannot establish mixed control',()=>{const w=sample();const d=w.decisions['N02|ACT-01'];d.evidenceIds=d.evidenceIds.filter(id=>w.evidence.find(x=>x.id===id).kind==='web');assert.equal(derive(w).rows.find(x=>x.key==='N02|ACT-01').status,'needs_review')});
test('attestation cannot establish an internal control',()=>{const w=sample();const d=w.decisions['V01|ACT-02'];w.evidence.find(e=>d.evidenceIds.includes(e.id)).kind='attestation';assert.equal(derive(w).rows.find(x=>x.key==='V01|ACT-02').status,'needs_review')});
test('technical maturity capped by documentary evidence',()=>{const w=sample();let r=derive(w).rows.find(x=>x.key==='TC01|SYS-01');assert.equal(r.maturity.recorded,3);assert.equal(r.maturity.effective,2);assert.equal(r.status,'partial');w.evidence.find(e=>r.evidenceIds.includes(e.id)).strength='operating';r=derive(w).rows.find(x=>x.key==='TC01|SYS-01');assert.equal(r.status,'supported')});
test('scope exclusion needs matching reviewed source',()=>{const w=sample();assert.equal(derive(w).rows.find(x=>x.key==='K01|ACT-01').status,'not_applicable');w.scope['ACT-01'].childUse.evidenceId='fake';assert.equal(derive(w).rows.find(x=>x.key==='K01|ACT-01').applicability,'unknown')});
test('edtech activates child review and gap',()=>{const r=derive(sample('Edtech'));assert.equal(r.rows.find(x=>x.key==='K01|ACT-01').status,'gap')});
test('map gates sign-off and updates invalidate it',()=>{const w=sample();signOff(w,'Reviewer','Demo limitations recorded');assert.ok(w.signoff);recordEvent(w,'change','map');assert.equal(w.signoff,null);w.flows.pop();assert.ok(mappingIssues(w).length);assert.throws(()=>signOff(w,'Reviewer','reason'),/mapping/)});
test('new workspace has no invented gaps or score',()=>{const r=derive(blank());assert.equal(r.metrics.readiness,null);assert.equal(r.gaps.length,0)});
test('reassessment replaces atomic decision, not duplicate',()=>{const w=sample();const k='V01|ACT-02';const d=w.decisions[k];saveDecision(w,k,{...d,status:'supported',reason:'Reviewed replacement signed contract'});assert.equal(derive(w).gaps.some(r=>r.key===k),false);assert.equal(derive(w).rows.filter(r=>r.key===k).length,1)});
test('catalogue mismatch fails closed',()=>{const w=sample();w.version='older';assert.throws(()=>derive(w),/version mismatch/)});
test('CSV formula injection guarded',()=>{assert.match(toCSV([{id:'=SUM(1)',subjectName:'test',reference:'ref',applicability:'yes',status:'gap',reason:'reason',evidenceIds:[]}]),/"'=SUM\(1\)"/)});
test('scanner blocks unsafe URL forms and IP ranges',()=>{const hosts=['example.com'];for(const url of ['http://example.com','https://127.0.0.1','https://example.com:444','https://example.com@localhost','https://example.com/?x=1','https://evil.com','https://example.com/#x'])assert.throws(()=>target(url,hosts));assert.equal(target('https://example.com/privacy',hosts).pathname,'/privacy');for(const ip of ['127.0.0.1','10.0.0.1','169.254.169.254','100.64.0.1','192.168.0.1','::1','198.18.0.1','224.0.0.1'])assert.equal(publicIPv4(ip),false);assert.equal(publicIPv4('8.8.8.8'),true)});
test('scanner disabled and invalid authorization fail closed',async()=>{await assert.rejects(scan({urls:['https://example.com'],authorized:true},{}),/disabled/);await assert.rejects(scan({token:'incorrect',urls:['https://example.com'],authorized:true},{ASSESS_SCAN_ENABLED:'true',ASSESS_SCAN_TOKEN:'123456789012345678901234',ASSESS_SCAN_HOSTS:'example.com'}),/authorization/)});
test('static extraction omits values and marks limits',()=>{const x=extract('<a href="/privacy">Privacy</a><input type="email" name="email" value="sensitive@example.com" required><input type="hidden" value="token">','https://example.com');assert.equal(x.fields.length,1);assert.equal(x.fields[0].required,true);assert.equal(JSON.stringify(x).includes('sensitive@example.com'),false);assert.match(x.limitation,/Absence is not proof/);assert.equal(x.sha256.length,64)});

test("stale decisions need reassessment after map edits",()=>{const w=sample();invalidateDecisions(w);const r=derive(w);assert.equal(r.metrics.coverage,0);assert.equal(r.gaps.length,0);assert.equal(r.rows.find(x=>x.key==="N02|ACT-01").status,"needs_review");});
test('sample capture actually extracts form and compares notice, never grades it',async()=>{const {sampleCapture}=await import('../server/sample.mjs');const r=sampleCapture();assert.equal(r.pages.length,2);assert.match(r.scope,/SYNTHETIC/);assert.ok(r.pages[0].fields.some(f=>f.type==='tel'));assert.ok(r.pages[0].candidates.some(c=>/telephone field metadata/.test(c.excerpt)));assert.ok(!r.pages[0].candidates.some(c=>/email field metadata/.test(c.excerpt)));assert.ok(r.pages[0].candidates.every(c=>!Object.hasOwn(c,'status')));});

test('risk bands require a reviewed finding and a rationale', () => {
  const workspace = sample();
  const key = 'V01|ACT-02';
  const decision = workspace.decisions[key];
  const risk = () => derive(workspace).rows.find(row => row.key === key).risk;

  for (const [likelihood, impact, score, band, days] of [
    [1, 2, 2, 'Low', 90],
    [1, 3, 3, 'Medium', 60],
    [2, 3, 6, 'High', 30],
  ]) {
    saveDecision(workspace, key, { ...decision, likelihood, impact });
    const result = risk();
    assert.equal(result.score, score);
    assert.equal(result.band, band);
    assert.equal(result.days, days);
  }

  saveDecision(workspace, key, { ...decision, riskReason: '   ' });
  assert.equal(risk(), null);
  saveDecision(workspace, key, { ...decision, status: 'needs_review' });
  assert.equal(risk(), null);
});
