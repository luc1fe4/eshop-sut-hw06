from pathlib import Path
import argparse,json,hashlib
from datetime import datetime,timezone
r=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--feature',choices=['FR04','FR11','FR16'],required=True);a=p.parse_args()
manifest=json.loads((r/'evidence/source-manifest.json').read_text('utf8'))
for name,expected in manifest['sha256'].items():
 actual=hashlib.sha256((r.parent/name).read_bytes()).hexdigest()
 if actual!=expected:raise SystemExit('BLOCKED source drift: '+name)
cases=json.loads((r/'tests/cases.original.json').read_text('utf8'));chosen=[c for c in cases if c['feature']==a.feature]
assert len(chosen)>=35 and len({c['id'] for c in chosen})==len(chosen)
for c in chosen:
 assert all(k in c for k in ['source','certainty','input','steps','expected_http','expected_state','human_audit','evidence'])
 assert c['human_audit']=='PENDING_HUMAN_REVIEW'
 assert c['endpoint'] in ['/api/users/me','/api/admin/import-products'] or c['endpoint'].startswith('/api/orders/')
out=r/'reports/generator-demo';out.mkdir(parents=True,exist_ok=True)
(out/(a.feature+'.json')).write_text(json.dumps({'executed_at':datetime.now(timezone.utc).isoformat(),'mode':'deterministic replay of actual AI output, no LLM API call','feature':a.feature,'cases':chosen},ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'feature':a.feature,'validated':len(chosen),'executable':sum(c['executable'] for c in chosen),'sourceHashes':'verified','humanApproved':0}))
