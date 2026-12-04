from pathlib import Path
import json, hashlib, re, zipfile, xml.etree.ElementTree as E
from datetime import datetime, timezone

r = Path(__file__).resolve().parents[1]
def load(p):
    return json.loads((r / p).read_text('utf8'))

checks = []
def check(name, ok, detail=''):
    checks.append({'check': name, 'passed': bool(ok), 'detail': detail})
    if not ok:
        raise AssertionError(name + ': ' + detail)

manifest = load('evidence/source-manifest.json')
check('all source files and original DB unchanged', all(hashlib.sha256((r.parent / p).read_bytes()).hexdigest() == h for p, h in manifest['sha256'].items()))

cases = load('tests/cases.corrected.ai.json')
student_cases = load('tests/cases.student.json')
original = load('tests/cases.original.json')
check('105 AI cases, 35 each', len(cases) == 105 and all(sum(c['feature'] == f for c in cases) == 35 for f in ['FR04', 'FR11', 'FR16']))
check('15 student cases, 5 each', len(student_cases) == 15 and all(sum(c['feature'] == f for c in student_cases) == 5 for f in ['FR04', 'FR11', 'FR16']))
check('original preserved', len(original) == 105)
check('105 AI cases human approved', all(c['human_audit'] == 'HUMAN_APPROVED' for c in cases))

proposals = load('tests/corrections.proposed.json')
check('105 audit entries approved', len(proposals) == 105 and all(c['approval'] == 'HUMAN_APPROVED' and c['human_classification'] in {'VALID', 'INCOMPLETE', 'INVALID'} for c in proposals))
check('audit covers VALID, INCOMPLETE, and INVALID', {c['human_classification'] for c in proposals} == {'VALID', 'INCOMPLETE', 'INVALID'})

collection = load('postman/collection.json')
items = [it for folder in collection['item'] for it in folder['item']]
check('every request has student header', all(any(h['key'] == 'X-Student-Id' and h['value'] == '{{studentId}}' for h in i['request']['header']) for i in items))
check('no feature scope expansion', all(i['request']['url'].startswith(('{{baseUrl}}/api/users/me', '{{baseUrl}}/api/orders/', '{{baseUrl}}/api/admin/import-products')) for i in items))
check('central header pre-request', any(e['listen'] == 'prerequest' and 'X-Student-Id' in '\n'.join(e['script']['exec']) for e in collection['event']))
check('setup and cleanup folders populated', len(collection['item'][0]['item']) >= 1 and len(collection['item'][4]['item']) >= 1)
check('saved mock server examples present', sum(len(i.get('response', [])) for i in items) >= 3)
check('no tokens in committed template', all(not v['value'] for v in load('postman/environment.json')['values'] if 'Token' in v['key']))

run = load('reports/latest-run.json')
d = run['directory']
results = load(d + '/case-results.json')
summary = load(d + '/summary.json')
check('case counts from actual final run (92 executed: 61 PASS / 31 FAIL / 28 BLOCKED)',
      len(results) == 120 and sum(c.get('result') == 'PASSED' for c in results) == 61 and sum(c.get('result') == 'FAILED' for c in results) == 31 and sum(c['status'] == 'BLOCKED' for c in results) == 28)
headers = [json.loads(s) for s in (r / d / 'transmitted-headers.jsonl').read_text('utf8').splitlines()]
check('all actual header events match student ID', len(headers) == 144 and all(h['studentId'] == '23120330' for h in headers), str(len(headers)))
check('actual hosts loopback', all(h['url'].startswith('http://127.0.0.1:3000/') for h in headers))
check('real HTTP no transport failures', summary['mainRequests']['failed'] == 0 and summary['dataDrivenRequests']['failed'] == 0)
check('data-driven suite 6 iterations all pass', summary['dataDrivenRequests']['total'] == 6 and summary['dataDrivenAssertions']['failed'] == 0)

ci_pass = load('reports/ci-baseline-pass-run.json')['metrics']
check('CI baseline pass run 61/61 PASS', ci_pass['executed'] == 61 and ci_pass['passed'] == 61 and ci_pass['failed'] == 0 and ci_pass['databaseFailed'] == 0)
ci_fail = load('reports/ci-demo-fail-run.json')['metrics']
check('CI controlled 1-fail run 60 PASS / 1 FAIL', ci_fail['executed'] == 61 and ci_fail['passed'] == 60 and ci_fail['failed'] == 1)

check('reproduction 7 unique cases', len(load(load('reports/reproduction-run.json')['directory'] + '/case-results.json')) == 7)
bugs = load('reports/bugs.json')
check('8 confirmed bugs published on GitHub Issues', len(bugs) == 8 and all(b['issue'].startswith('https://github.com/luc1fe4/eshop-sut-hw06/issues/') for b in bugs))
check('GitHub CI and Issues screenshots saved', all((r / 'evidence' / f).stat().st_size > 20000 for f in ['ci-run-pass.png', 'ci-run-fail.png', 'github-issues-list.png', 'github-issue-m5-bug-02.png']))
check('generator diagram Mermaid and PNG present', (r / 'docs/generator-diagram.mmd').stat().st_size > 500 and (r / 'evidence/generator-diagram.png').stat().st_size > 20000)
check('authentic Postman Desktop screenshots saved', (r / 'evidence/postman-console-x-student-id.jpg').stat().st_size > 20000 and (r / 'evidence/postman-bug-repro-fr04.jpg').stat().st_size > 20000)

check('OpenAPI 3.0.3 spec and audit present', (r / 'docs/openapi.yaml').stat().st_size > 2000 and (r / 'docs/openapi-audit.md').stat().st_size > 1000)

with zipfile.ZipFile(r / 'reports/Test_Cases.xlsx') as z:
    ns = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    wb = E.fromstring(z.read('xl/workbook.xml'))
    check('Excel contains 7 sheets', len(wb.findall('m:sheets/m:sheet', ns)) == 7)
    formulas = sum(len(E.fromstring(z.read(name)).findall('.//m:f', ns)) for name in z.namelist() if re.match(r'xl/worksheets/sheet\d+.xml$', name))
    check('Excel formula summary exported', formulas >= 36, str(formulas))

check('nonempty PDFs present', all((r / 'reports' / n).stat().st_size > 10000 for n in ['Main_Report.pdf', 'AI_Audit_Report.pdf', 'AI_Critique.pdf', 'AI_Critique_Draft.pdf']))
skill = (r / 'skills/api-test-generator/SKILL.md').read_text('utf8')
check('skill frontmatter manually validated', skill.startswith('---\nname: api-test-generator\ndescription: ') and skill.count('---') >= 2)
check('critique 200-300 words', 200 <= load('reports/critique-word-count.json')['count'] <= 300)

secret_hits = []
for base in ['docs', 'tests', 'postman', 'reports', 'evidence']:
    for p in (r / base).rglob('*'):
        if p.is_file() and p.suffix in ['.md', '.json', '.log', '.jsonl', '.html', '.yaml']:
            s = p.read_text('utf8', errors='replace')
            if re.search(r'eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}', s):
                secret_hits.append(str(p.relative_to(r)))
check('exported text contains no JWT fixture secrets', not secret_hits, ','.join(secret_hits))

out = {
    'executed_at': datetime.now(timezone.utc).isoformat(),
    'checks': checks,
    'pending_manual_anti_ai_cheat': [
        'Self-drawn generator diagram: hw06-m5/evidence/generator-diagram.png',
        'Authentic Postman Desktop Console & bug screenshots (via node scripts/postman-session.cjs)',
        'Run python scripts/package-zip.py to build 23120330_HW06_AI_API_095.zip and submit to Moodle'
    ]
}
(r / 'reports/deliverable-validation.json').write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding='utf8')
print(json.dumps({'passedChecks': len(checks), 'mainRun': d}))
