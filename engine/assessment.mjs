import {readFileSync} from 'node:fs';
const catalog = JSON.parse(readFileSync(new URL('../.agents/skills/dpdp-gap-assessment/references/controls.json',import.meta.url),'utf8'));
export const controls = catalog.controls;
export const version = catalog.version;
const statuses = new Set(['supported','partial','gap','unknown','needs_review']);
const grade = {supported:1,partial:.5,gap:0};
const round = x => Math.round(x*1000)/10;
function assert(ok,message){if(!ok) throw new Error(message)}
function indexUnique(items,label){assert(Array.isArray(items),`${label} must be array`);const out=new Map(); for(const item of items){assert(typeof item?.id==='string'&&item.id.trim()&&!out.has(item.id),`duplicate or invalid ${label} id`);out.set(item.id,item)}return out;}
function validDate(s){return typeof s==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(s)&&Number.isFinite(Date.parse(s))&&new Date(s).toISOString().slice(0,10)===s;}
export function assess(input){
 assert(input&&typeof input==='object','input required'); assert(validDate(input.asOf),'asOf must be YYYY-MM-DD');
 assert(['website','business'].includes(input.mode),'mode invalid');
 assert(typeof input.organization==='string'&&input.organization.trim(),'organization required');
 const evidence=indexUnique(input.evidence??[],'evidence'); const observations=indexUnique(input.observations??[],'observations');
 const scopes=input.scope??{}; assert(typeof scopes==='object'&&!Array.isArray(scopes),'scope invalid');
 for(const [id,o] of observations){assert(controls.some(c=>c.id===id),'unknown control '+id);assert(statuses.has(o.status),'invalid status '+id);assert(Array.isArray(o.evidenceIds??[]),'invalid evidenceIds');for(const e of o.evidenceIds??[])assert(evidence.has(e),'missing evidence '+e);}
 for(const e of evidence.values()){assert(['web','internal','attestation'].includes(e.kind),'invalid evidence kind');assert(typeof e.locator==='string'&&e.locator.trim()&&typeof e.excerpt==='string'&&e.excerpt.trim(),'evidence requires locator and excerpt');assert(validDate(e.capturedOn)&&e.capturedOn<=input.asOf,'invalid evidence date');}
 const results=controls.map(c=>{
  const decision=scopes[c.applicability]; const verifiedScope=decision?.reviewed===true&&typeof decision.reason==='string'&&decision.reason.trim()&&Array.isArray(decision.evidenceIds)&&decision.evidenceIds.length>0&&decision.evidenceIds.every(id=>evidence.has(id));
  // A reviewed scope decision, not a scanner inference, can exclude a control.
  let applicability=c.applicability==='always'?'yes':verifiedScope&&['yes','no'].includes(decision.value)?decision.value:'unknown';
  const o=observations.get(c.id);const ids=o?.evidenceIds??[];const es=ids.map(id=>evidence.get(id));
  let status='unknown',reason='No sufficient evidence reviewed.';
  const adequate=es.some(e=>e.kind!=='attestation')&& (c.scope==='web'?es.some(e=>e.kind==='web'):c.scope==='internal'?es.some(e=>e.kind==='internal'):es.some(e=>e.kind==='web')&&es.some(e=>e.kind==='internal'));
  if(applicability==='no'){status='not_applicable';reason=decision.reason;}
  else if(input.mode==='website'&&c.scope!=='web'){status=o&&ids.length?'needs_review':'unknown';reason='Website scan cannot establish internal or mixed control; request business evidence.';}
  else if(o){
    if(o.status==='unknown'||o.status==='needs_review'){status=o.status;reason=o.reason||reason;}
    else if(applicability==='yes'&&adequate&&o.reviewed===true&&typeof o.reviewer==='string'&&o.reviewer.trim()&&typeof o.reason==='string'&&o.reason.trim()) {status=o.status;reason=o.reason;}
    else {status='needs_review';reason='Candidate only: applicability, evidence type or reviewer decision is incomplete.';}
  }
  return {...c,applicability,status,reason,evidenceIds:ids,reviewer:o?.reviewed?o.reviewer??null:null,phase:input.asOf<c.effectiveFrom?'upcoming':'commenced'};
 });
 // Include unresolved applicability in the coverage denominator. Exclude diagnostic proxies from statutory-readiness index.
 const summarize = rs => {const eligible=rs.filter(r=>r.applicability!=='no');const assessed=eligible.filter(r=>r.applicability==='yes'&&Object.hasOwn(grade,r.status));const possible=eligible.reduce((s,r)=>s+r.weight,0);const tested=assessed.reduce((s,r)=>s+r.weight,0);const earned=assessed.reduce((s,r)=>s+r.weight*grade[r.status],0);const coverage=possible?round(tested/possible):null;return {possibleWeight:possible,assessedWeight:tested,earnedWeight:earned,coverage,assessedReadiness:tested&&coverage>=40?round(earned/tested):null,scoreSuppressed:!tested||coverage<40,counts:Object.fromEntries(['supported','partial','gap','unknown','needs_review','not_applicable'].map(s=>[s,rs.filter(r=>r.status===s).length]))};};
 const statutory=results.filter(r=>r.kind==='statutory-readiness');const metrics=summarize(statutory);
 const tasks=results.filter(r=>r.status!=='supported'&&r.status!=='not_applicable').map(r=>({...r,taskType:['gap','partial'].includes(r.status)?'remediate':'collect_or_review_evidence',priority:r.weight>=5?'P0':r.weight>=3?'P1':'P2',targetDays:r.weight>=5?30:r.weight>=3?60:90})).sort((a,b)=>a.priority.localeCompare(b.priority)||a.id.localeCompare(b.id));
 return {organization:input.organization,mode:input.mode,asOf:input.asOf,catalogVersion:version,metrics,domains:Object.fromEntries([...new Set(statutory.map(r=>r.domain))].map(d=>[d,summarize(statutory.filter(r=>r.domain===d))])),diagnostics:results.filter(r=>r.kind==='diagnostic'),results,tasks,limitations:['Readiness index is a custom planning metric, not a regulator score or compliance probability.','Website observations are limited to reviewed pages and do not establish internal controls.','Reviewer attestation is not independent verification; verify source evidence and applicability.','Upcoming duties are readiness targets, not current violation determinations.']};
}
export function csvCell(v){let s=String(v??'');if(/^[\s\uFEFF]*[=+\-@]|^[\t\r\n]/.test(s))s="'"+s;return '"'+s.replaceAll('"','""')+'"';}
