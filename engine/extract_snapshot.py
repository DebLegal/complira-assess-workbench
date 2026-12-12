"""Offline reference extractor. No network or JS execution; no compliance judgments."""
import sys,json,re,hashlib
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit
from pathlib import Path

KEYWORDS=re.compile(r'privacy|notice|cookie|consent|withdraw|grievance|rights|terms|contact|signup|sign.up|register|trial|demo|checkout',re.I)
TOKEN=re.compile(r'^[a-zA-Z0-9_-]{1,64}$')
def target(base,raw):
    try:
        p=urlsplit(urljoin(base,raw))
        if p.scheme not in ('https','http') or not p.hostname or p.username or p.password: return None
        # Deliberately omit path (may embed personal IDs), query, fragment and port.
        return {'scheme':p.scheme,'host':p.hostname.lower()}
    except ValueError:return None
class Extract(HTMLParser):
    def __init__(self,base):
        super().__init__(convert_charrefs=True);self.base=base;self.forms=[];self.scripts=set();self.links=[];self.form=None;self.anchor=None;self.ignore=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='script':
            t=target(self.base,a.get('src') or '') if a.get('src') else None
            if t:self.scripts.add(t['host'])
        if tag in ('script','style'):self.ignore+=1
        if self.ignore:return
        if tag=='form':
            self.form={'index':len(self.forms)+1,'target':target(self.base,a.get('action') or self.base),'method':(a.get('method') or 'get').lower() if (a.get('method') or 'get').lower() in ('get','post') else 'other','fields':[]};self.forms.append(self.form)
        if tag in ('input','textarea','select') and self.form is not None:
            typ=(a.get('type') or ('text' if tag=='input' else tag)).lower()
            if typ=='hidden':return
            self.form['fields'].append({'index':len(self.form['fields'])+1,'type':typ if typ in ('text','email','tel','checkbox','radio','password','date','number','textarea','select','file','submit','button','search','url') else 'other','required':'required' in a,'defaultChecked':'checked' in a})
        if tag=='a':self.anchor={'target':target(self.base,a.get('href') or ''),'signals':set()};self.anchor['signals'].update(m.group().lower() for m in KEYWORDS.finditer((a.get('href') or '').split('?')[0]))
    def handle_data(self,text):
        if not self.ignore and self.anchor:self.anchor['signals'].update(m.group().lower() for m in KEYWORDS.finditer(text))
    def handle_endtag(self,tag):
        if tag in ('script','style'):self.ignore=max(0,self.ignore-1)
        if self.ignore:return
        if tag=='form':self.form=None
        if tag=='a' and self.anchor:
            if self.anchor['signals'] and self.anchor['target']:self.links.append({'target':self.anchor['target'],'signals':sorted(self.anchor['signals'])})
            self.anchor=None

def extract(raw,base):
    if len(raw)>524288:raise ValueError('Snapshot exceeds 512 KiB')
    if target(base,base) is None:raise ValueError('Invalid source URL')
    p=Extract(base);p.feed(raw.decode('utf-8','replace'));p.close()
    candidates=[]
    for f in p.forms:
        if any(x['type']=='checkbox' and x['defaultChecked'] for x in f['fields']):candidates.append({'controlId':'C01','status':'needs_review','locator':f'form[{f["index"]}]','reason':'HTML checked attribute observed; consent purpose and rendered behaviour require review.'})
        if f['target'] and f['target']['scheme']=='http':candidates.append({'controlId':'G02','status':'needs_review','locator':f'form[{f["index"]}]','reason':'HTTP action observed; no form submitted.'})
    if not any('privacy' in x['signals'] or 'notice' in x['signals'] for x in p.links):candidates.append({'controlId':'N01','status':'needs_review','locator':'sampled static document','reason':'No privacy/notice link candidate in extracted anchors; cannot establish absence.'})
    if p.scripts:candidates.append({'controlId':'T01','status':'needs_review','locator':'script src host list','reason':'Script sources observed; execution, personal data and role unknown.'})
    result={'mode':'offline-static-snapshot','sourceHost':target(base,base)['host'],'forms':p.forms,'linkSignals':p.links,'scriptHosts':sorted(p.scripts),'candidates':candidates,'limitations':['No network fetched; local bytes supplied by caller.','Static HTML only. No script execution, field values or third-party requests.','No legal conclusions. Captured links list only host and keyword signals; production evidence needs reviewed page/selector provenance.']}
    result['sanitizedDigest']=hashlib.sha256(json.dumps(result,sort_keys=True).encode()).hexdigest();return result
if __name__=='__main__':
    if len(sys.argv)!=3:raise SystemExit('Usage: python engine/extract_snapshot.py fixtures/site/trial.html https://maplestack.example/trial')
    print(json.dumps(extract(Path(sys.argv[1]).read_bytes(),sys.argv[2]),indent=2))
