import unittest,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from extract_snapshot import extract
class SnapshotTests(unittest.TestCase):
    def test_sample(self):
        raw=(Path(__file__).resolve().parents[1]/'fixtures/site/trial.html').read_bytes(); r=extract(raw,'https://maplestack.example/trial');s=json.dumps(r)
        self.assertEqual(len(r['forms']),1);self.assertEqual(r['scriptHosts'],['metrics.example']);self.assertIn('C01',[x['controlId'] for x in r['candidates']]);self.assertNotIn('secret-fictional-token',s);self.assertNotIn('session=fictional',s);self.assertNotIn('work_email',s)
    def test_missing(self):
        r=extract(b'<html><form action="http://example.com"><input value="SECRET"></form></html>','https://example.com');self.assertEqual({x['controlId'] for x in r['candidates']},{'N01','G02'});self.assertNotIn('SECRET',json.dumps(r))
    def test_limits(self):
        with self.assertRaises(ValueError):extract(b'x'*524289,'https://example.com')
    def test_embedded_script(self):
        r=extract(b'<script>"<form><input checked>"</script><a href="javascript:alert(1)">privacy</a>','https://example.com');self.assertEqual(r['forms'],[]);self.assertEqual(r['linkSignals'],[])
if __name__=='__main__':unittest.main()
