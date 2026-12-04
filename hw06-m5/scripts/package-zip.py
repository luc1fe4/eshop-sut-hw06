from pathlib import Path
import zipfile

R = Path(__file__).resolve().parents[1]
OUT_ZIP = R.parent / '23120330_HW06_AI_API_095.zip'

manual_expected = [
    R / 'evidence/generator-diagram.png',
]
missing_manual = [str(p.relative_to(R)) for p in manual_expected if not p.exists()]
postman_shots = list((R / 'evidence').glob('*postman*'))
if not postman_shots:
    missing_manual.append('evidence/*postman*.png (Postman Console & bug screenshots)')

if missing_manual:
    print('WARNING — Missing manual Anti-AI-Cheat files (§11):')
    for m in missing_manual:
        print('  -', m)
    print('Continuing to package available deliverables into:', OUT_ZIP)

include_dirs = ['docs', 'evidence', 'postman', 'reports', 'scripts', 'skills', 'tests']
include_root_files = [
    'README.md',
    'package.json',
    'package-lock.json',
    'git-commit-log.txt',
    'execution-console.log',
    'ci-baseline-pass.log',
    'ci-baseline-fail.log',
    'reproduction-console.log',
    'submission-checklist.md',
]

count = 0
with zipfile.ZipFile(OUT_ZIP, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
    workflow = R.parent / '.github/workflows/hw06-m5.yml'
    if workflow.exists():
        zf.write(workflow, '.github/workflows/hw06-m5.yml')
        count += 1
    for fname in include_root_files:
        p = R / fname
        if p.exists():
            zf.write(p, f'hw06-m5/{fname}')
            count += 1
    for dname in include_dirs:
        base = R / dname
        if not base.exists():
            continue
        for p in sorted(base.rglob('*')):
            if p.is_file():
                rel = p.relative_to(R).as_posix()
                if '.runtime' in rel or 'node_modules' in rel or rel.endswith('.raw.json') or rel.endswith('.raw.html'):
                    continue
                zf.write(p, f'hw06-m5/{rel}')
                count += 1

print(f'Packaged {count} files into {OUT_ZIP} ({OUT_ZIP.stat().st_size} bytes)')
