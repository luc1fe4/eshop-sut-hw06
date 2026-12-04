from pathlib import Path
from datetime import datetime,timezone
import os,json,hashlib
r=Path(__file__).resolve().parents[1]
skip={'node_modules','.runtime','.npm-cache','tmp','__pycache__'}
items=[]
for base,dirs,files in os.walk(r):
 dirs[:]=[d for d in dirs if d not in skip]
 for name in files:
  p=Path(base)/name
  if name in ['changed-files.md','deliverable-manifest.json']:continue
  rel=str(p.relative_to(r)).replace('\\','/')
  category=rel.split('/')[0]
  purpose={'docs':'Audit/contract/design/review worksheets','postman':'Postman collection/environment/data/CSV fixtures','tests':'Original/corrected cases/schema and audit proposals','reports':'Genuine execution output and draft reports','evidence':'Source/command provenance and capture instructions','scripts':'Reproducible local build/run/validation','skills':'Reusable test-generation skill'}.get(category,'Dependency lock, README or execution console')
  items.append({'path':'hw06-m5/'+rel,'purpose':purpose,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
p=r.parent/'.github/workflows/hw06-m5.yml'
items.append({'path':'.github/workflows/hw06-m5.yml','purpose':'Prepared GitHub Actions workflow; no actual run claimed','bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
items.sort(key=lambda x:x['path'])
(r/'reports/deliverable-manifest.json').write_text(json.dumps({'recorded_at':datetime.now(timezone.utc).isoformat(),'files':items},indent=2),encoding='utf8')
text='# Changed files and purposes\n\nChỉ thêm hw06-m5/** và .github/workflows/hw06-m5.yml; source/database/spec gốc giữ nguyên theo SHA256. Không có Git commit vì thư mục không có .git.\n\nBỏ khỏi danh sách: node_modules, .runtime (secrets local), .npm-cache, tmp (QA previews/runtime junction). Không đưa các thư mục này vào package/push.\n\n|Path|Purpose|Bytes|\n|---|---|---:|\n'
for f in items:text+=f"|{f['path']}|{f['purpose']}|{f['bytes']}|\n"
(r/'reports/changed-files.md').write_text(text,encoding='utf8')
print(json.dumps({'files':len(items),'bytes':sum(f['bytes'] for f in items)}))
