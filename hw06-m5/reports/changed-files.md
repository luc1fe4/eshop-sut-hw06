# Changed files and purposes

Chỉ thêm hw06-m5/** và .github/workflows/hw06-m5.yml; source/database/spec gốc giữ nguyên theo SHA256. Không có Git commit vì thư mục không có .git.

Bỏ khỏi danh sách: node_modules, .runtime (secrets local), .npm-cache, tmp (QA previews/runtime junction). Không đưa các thư mục này vào package/push.

|Path|Purpose|Bytes|
|---|---|---:|
|.github/workflows/hw06-m5.yml|Prepared GitHub Actions workflow; no actual run claimed|1374|
|hw06-m5/.gitignore|Dependency lock, README or execution console|72|
|hw06-m5/README.md|Dependency lock, README or execution console|3986|
|hw06-m5/docs/00-repository-audit.md|Audit/contract/design/review worksheets|4643|
|hw06-m5/docs/01-api-contract-analysis.md|Audit/contract/design/review worksheets|4356|
|hw06-m5/docs/02-ai-test-audit.md|Audit/contract/design/review worksheets|34206|
|hw06-m5/docs/ai-generation/FR04/A-input-output.md|Audit/contract/design/review worksheets|445|
|hw06-m5/docs/ai-generation/FR04/B-equivalence.md|Audit/contract/design/review worksheets|432|
|hw06-m5/docs/ai-generation/FR04/C-boundary.md|Audit/contract/design/review worksheets|379|
|hw06-m5/docs/ai-generation/FR04/D-state.md|Audit/contract/design/review worksheets|475|
|hw06-m5/docs/ai-generation/FR04/E-security.md|Audit/contract/design/review worksheets|454|
|hw06-m5/docs/ai-generation/FR04/F-schema.md|Audit/contract/design/review worksheets|512|
|hw06-m5/docs/ai-generation/FR04/G-test-design.corrected-ai.md|Audit/contract/design/review worksheets|57922|
|hw06-m5/docs/ai-generation/FR04/G-test-design.md|Audit/contract/design/review worksheets|43491|
|hw06-m5/docs/ai-generation/FR11/A-input-output.md|Audit/contract/design/review worksheets|399|
|hw06-m5/docs/ai-generation/FR11/B-equivalence.md|Audit/contract/design/review worksheets|413|
|hw06-m5/docs/ai-generation/FR11/C-boundary.md|Audit/contract/design/review worksheets|399|
|hw06-m5/docs/ai-generation/FR11/D-state.md|Audit/contract/design/review worksheets|415|
|hw06-m5/docs/ai-generation/FR11/E-security.md|Audit/contract/design/review worksheets|410|
|hw06-m5/docs/ai-generation/FR11/F-schema.md|Audit/contract/design/review worksheets|438|
|hw06-m5/docs/ai-generation/FR11/G-test-design.corrected-ai.md|Audit/contract/design/review worksheets|53773|
|hw06-m5/docs/ai-generation/FR11/G-test-design.md|Audit/contract/design/review worksheets|40764|
|hw06-m5/docs/ai-generation/FR16/A-input-output.md|Audit/contract/design/review worksheets|449|
|hw06-m5/docs/ai-generation/FR16/B-equivalence.md|Audit/contract/design/review worksheets|414|
|hw06-m5/docs/ai-generation/FR16/C-boundary.md|Audit/contract/design/review worksheets|396|
|hw06-m5/docs/ai-generation/FR16/D-state.md|Audit/contract/design/review worksheets|401|
|hw06-m5/docs/ai-generation/FR16/E-security.md|Audit/contract/design/review worksheets|405|
|hw06-m5/docs/ai-generation/FR16/F-schema.md|Audit/contract/design/review worksheets|474|
|hw06-m5/docs/ai-generation/FR16/G-test-design.corrected-ai.md|Audit/contract/design/review worksheets|62344|
|hw06-m5/docs/ai-generation/FR16/G-test-design.md|Audit/contract/design/review worksheets|48052|
|hw06-m5/docs/diagram-instructions.md|Audit/contract/design/review worksheets|1400|
|hw06-m5/docs/generator-design.md|Audit/contract/design/review worksheets|2314|
|hw06-m5/docs/requirements-traceability.md|Audit/contract/design/review worksheets|14099|
|hw06-m5/docs/student-extensions/worksheet.md|Audit/contract/design/review worksheets|1744|
|hw06-m5/evidence/README.md|Source/command provenance and capture instructions|1677|
|hw06-m5/evidence/command-failures.md|Source/command provenance and capture instructions|2743|
|hw06-m5/evidence/source-locations.json|Source/command provenance and capture instructions|3650|
|hw06-m5/evidence/source-manifest.json|Source/command provenance and capture instructions|763|
|hw06-m5/evidence/user-master-prompt.txt|Source/command provenance and capture instructions|28567|
|hw06-m5/execution-console.log|Dependency lock, README or execution console|71306|
|hw06-m5/git-commit-log.txt|Dependency lock, README or execution console|264|
|hw06-m5/package-lock.json|Dependency lock, README or execution console|128962|
|hw06-m5/package.json|Dependency lock, README or execution console|332|
|hw06-m5/postman/collection.json|Postman collection/environment/data/CSV fixtures|174534|
|hw06-m5/postman/data/smoke.json|Postman collection/environment/data/CSV fixtures|79|
|hw06-m5/postman/environment.json|Postman collection/environment/data/CSV fixtures|1380|
|hw06-m5/postman/fixtures/header-only.csv|Postman collection/environment/data/CSV fixtures|45|
|hw06-m5/postman/fixtures/mixed-invalid.csv|Postman collection/environment/data/CSV fixtures|96|
|hw06-m5/postman/fixtures/valid.csv|Postman collection/environment/data/CSV fixtures|77|
|hw06-m5/postman/smoke.collection.json|Postman collection/environment/data/CSV fixtures|1811|
|hw06-m5/reports/AI_Audit_Report.md|Genuine execution output and draft reports|2649|
|hw06-m5/reports/AI_Audit_Report.pdf|Genuine execution output and draft reports|80546|
|hw06-m5/reports/AI_Critique_Draft.md|Genuine execution output and draft reports|1764|
|hw06-m5/reports/AI_Critique_Draft.pdf|Genuine execution output and draft reports|79588|
|hw06-m5/reports/Bug_Report.md|Genuine execution output and draft reports|2397|
|hw06-m5/reports/CI_CD_Report.md|Genuine execution output and draft reports|1446|
|hw06-m5/reports/Main_Report.md|Genuine execution output and draft reports|11609|
|hw06-m5/reports/Main_Report.pdf|Genuine execution output and draft reports|94655|
|hw06-m5/reports/Test_Cases.xlsx|Genuine execution output and draft reports|42020|
|hw06-m5/reports/Test_Cases.xlsx.inspect.ndjson|Genuine execution output and draft reports|1361867|
|hw06-m5/reports/bugs.json|Genuine execution output and draft reports|2848|
|hw06-m5/reports/bugs/M5-BUG-01.md|Genuine execution output and draft reports|1855|
|hw06-m5/reports/bugs/M5-BUG-02.md|Genuine execution output and draft reports|2044|
|hw06-m5/reports/bugs/M5-BUG-03.md|Genuine execution output and draft reports|1782|
|hw06-m5/reports/bugs/M5-BUG-04.md|Genuine execution output and draft reports|1802|
|hw06-m5/reports/bugs/M5-BUG-05.md|Genuine execution output and draft reports|2067|
|hw06-m5/reports/bugs/M5-BUG-06.md|Genuine execution output and draft reports|2051|
|hw06-m5/reports/bugs/M5-BUG-07.md|Genuine execution output and draft reports|2261|
|hw06-m5/reports/completion-matrix.md|Genuine execution output and draft reports|1278|
|hw06-m5/reports/critique-word-count.json|Genuine execution output and draft reports|123|
|hw06-m5/reports/deliverable-validation.json|Genuine execution output and draft reports|2695|
|hw06-m5/reports/generator-demo/FR04.json|Genuine execution output and draft reports|48729|
|hw06-m5/reports/issue-drafts/M5-BUG-01.md|Genuine execution output and draft reports|1929|
|hw06-m5/reports/issue-drafts/M5-BUG-02.md|Genuine execution output and draft reports|2118|
|hw06-m5/reports/issue-drafts/M5-BUG-03.md|Genuine execution output and draft reports|1856|
|hw06-m5/reports/issue-drafts/M5-BUG-04.md|Genuine execution output and draft reports|1876|
|hw06-m5/reports/issue-drafts/M5-BUG-05.md|Genuine execution output and draft reports|2141|
|hw06-m5/reports/issue-drafts/M5-BUG-06.md|Genuine execution output and draft reports|2125|
|hw06-m5/reports/issue-drafts/M5-BUG-07.md|Genuine execution output and draft reports|2335|
|hw06-m5/reports/latest-run.json|Genuine execution output and draft reports|718|
|hw06-m5/reports/newman/2026-11-20T18-03-49-041Z/backend.log|Genuine execution output and draft reports|43|
|hw06-m5/reports/newman/2026-11-20T18-03-49-041Z/metadata.json|Genuine execution output and draft reports|482|
|hw06-m5/reports/newman/2026-11-20T18-03-49-041Z/runner-error.txt|Genuine execution output and draft reports|43|
|hw06-m5/reports/newman/2026-11-20T18-04-04-061Z/backend.log|Genuine execution output and draft reports|108|
|hw06-m5/reports/newman/2026-11-20T18-04-04-061Z/case-results.json|Genuine execution output and draft reports|55395|
|hw06-m5/reports/newman/2026-11-20T18-04-04-061Z/data-driven.html|Genuine execution output and draft reports|57163|
|hw06-m5/reports/newman/2026-11-20T18-04-04-061Z/data-driven.json|Genuine execution output and draft reports|31853|
|hw06-m5/reports/newman/2026-11-20T18-04-04-061Z/database-checks.json|Genuine execution output and draft reports|3422|
|hw06-m5/reports/newman/2026-11-20T18-04-04-061Z/header-console.log|Genuine execution output and draft reports|14820|
|hw06-m5/reports/newman/2026-11-20T18-04-04-061Z/metadata.json|Genuine execution output and draft reports|659|
|hw06-m5/reports/newman/2026-11-20T18-04-04-061Z/suite.html|Genuine execution output and draft reports|1957104|
|hw06-m5/reports/newman/2026-11-20T18-04-04-061Z/suite.json|Genuine execution output and draft reports|23255081|
|hw06-m5/reports/newman/2026-11-20T18-04-04-061Z/summary.json|Genuine execution output and draft reports|581|
|hw06-m5/reports/newman/2026-11-20T18-06-35-564Z/backend.log|Genuine execution output and draft reports|108|
|hw06-m5/reports/newman/2026-11-20T18-06-35-564Z/case-results.json|Genuine execution output and draft reports|33010|
|hw06-m5/reports/newman/2026-11-20T18-06-35-564Z/data-driven.html|Genuine execution output and draft reports|46400|
|hw06-m5/reports/newman/2026-11-20T18-06-35-564Z/data-driven.json|Genuine execution output and draft reports|15721|
|hw06-m5/reports/newman/2026-11-20T18-06-35-564Z/database-checks.json|Genuine execution output and draft reports|5517|
|hw06-m5/reports/newman/2026-11-20T18-06-35-564Z/header-console.log|Genuine execution output and draft reports|14820|
|hw06-m5/reports/newman/2026-11-20T18-06-35-564Z/metadata.json|Genuine execution output and draft reports|659|
|hw06-m5/reports/newman/2026-11-20T18-06-35-564Z/suite.html|Genuine execution output and draft reports|1244035|
|hw06-m5/reports/newman/2026-11-20T18-06-35-564Z/suite.json|Genuine execution output and draft reports|5367216|
|hw06-m5/reports/newman/2026-11-20T18-06-35-564Z/summary.json|Genuine execution output and draft reports|579|
|hw06-m5/reports/newman/2026-11-20T18-06-35-564Z/transmitted-headers.jsonl|Genuine execution output and draft reports|19560|
|hw06-m5/reports/newman/2026-11-20T18-07-23-660Z/backend.log|Genuine execution output and draft reports|108|
|hw06-m5/reports/newman/2026-11-20T18-07-23-660Z/case-results.json|Genuine execution output and draft reports|3454|
|hw06-m5/reports/newman/2026-11-20T18-07-23-660Z/data-driven.html|Genuine execution output and draft reports|46400|
|hw06-m5/reports/newman/2026-11-20T18-07-23-660Z/data-driven.json|Genuine execution output and draft reports|15721|
|hw06-m5/reports/newman/2026-11-20T18-07-23-660Z/database-checks.json|Genuine execution output and draft reports|3593|
|hw06-m5/reports/newman/2026-11-20T18-07-23-660Z/header-console.log|Genuine execution output and draft reports|1591|
|hw06-m5/reports/newman/2026-11-20T18-07-23-660Z/metadata.json|Genuine execution output and draft reports|659|
|hw06-m5/reports/newman/2026-11-20T18-07-23-660Z/suite.html|Genuine execution output and draft reports|156627|
|hw06-m5/reports/newman/2026-11-20T18-07-23-660Z/suite.json|Genuine execution output and draft reports|190139|
|hw06-m5/reports/newman/2026-11-20T18-07-23-660Z/summary.json|Genuine execution output and draft reports|572|
|hw06-m5/reports/newman/2026-11-20T18-07-23-660Z/transmitted-headers.jsonl|Genuine execution output and draft reports|2089|
|hw06-m5/reports/newman/2026-11-20T18-07-53-902Z/backend.log|Genuine execution output and draft reports|108|
|hw06-m5/reports/newman/2026-11-20T18-07-53-902Z/case-results.json|Genuine execution output and draft reports|33412|
|hw06-m5/reports/newman/2026-11-20T18-07-53-902Z/data-driven.html|Genuine execution output and draft reports|46400|
|hw06-m5/reports/newman/2026-11-20T18-07-53-902Z/data-driven.json|Genuine execution output and draft reports|15721|
|hw06-m5/reports/newman/2026-11-20T18-07-53-902Z/database-checks.json|Genuine execution output and draft reports|6379|
|hw06-m5/reports/newman/2026-11-20T18-07-53-902Z/header-console.log|Genuine execution output and draft reports|14820|
|hw06-m5/reports/newman/2026-11-20T18-07-53-902Z/metadata.json|Genuine execution output and draft reports|659|
|hw06-m5/reports/newman/2026-11-20T18-07-53-902Z/suite.html|Genuine execution output and draft reports|1244037|
|hw06-m5/reports/newman/2026-11-20T18-07-53-902Z/suite.json|Genuine execution output and draft reports|5350578|
|hw06-m5/reports/newman/2026-11-20T18-07-53-902Z/summary.json|Genuine execution output and draft reports|579|
|hw06-m5/reports/newman/2026-11-20T18-07-53-902Z/transmitted-headers.jsonl|Genuine execution output and draft reports|19560|
|hw06-m5/reports/newman/2026-11-20T18-08-37-483Z/backend.log|Genuine execution output and draft reports|108|
|hw06-m5/reports/newman/2026-11-20T18-08-37-483Z/case-results.json|Genuine execution output and draft reports|4166|
|hw06-m5/reports/newman/2026-11-20T18-08-37-483Z/data-driven.html|Genuine execution output and draft reports|46400|
|hw06-m5/reports/newman/2026-11-20T18-08-37-483Z/data-driven.json|Genuine execution output and draft reports|15717|
|hw06-m5/reports/newman/2026-11-20T18-08-37-483Z/database-checks.json|Genuine execution output and draft reports|2297|
|hw06-m5/reports/newman/2026-11-20T18-08-37-483Z/header-console.log|Genuine execution output and draft reports|1591|
|hw06-m5/reports/newman/2026-11-20T18-08-37-483Z/metadata.json|Genuine execution output and draft reports|659|
|hw06-m5/reports/newman/2026-11-20T18-08-37-483Z/suite.html|Genuine execution output and draft reports|156627|
|hw06-m5/reports/newman/2026-11-20T18-08-37-483Z/suite.json|Genuine execution output and draft reports|187899|
|hw06-m5/reports/newman/2026-11-20T18-08-37-483Z/summary.json|Genuine execution output and draft reports|571|
|hw06-m5/reports/newman/2026-11-20T18-08-37-483Z/transmitted-headers.jsonl|Genuine execution output and draft reports|2089|
|hw06-m5/reports/newman/2026-11-20T18-23-41-107Z/backend.log|Genuine execution output and draft reports|108|
|hw06-m5/reports/newman/2026-11-20T18-23-41-107Z/case-results.json|Genuine execution output and draft reports|32650|
|hw06-m5/reports/newman/2026-11-20T18-23-41-107Z/data-driven.html|Genuine execution output and draft reports|46400|
|hw06-m5/reports/newman/2026-11-20T18-23-41-107Z/data-driven.json|Genuine execution output and draft reports|15717|
|hw06-m5/reports/newman/2026-11-20T18-23-41-107Z/database-checks.json|Genuine execution output and draft reports|6379|
|hw06-m5/reports/newman/2026-11-20T18-23-41-107Z/header-console.log|Genuine execution output and draft reports|14122|
|hw06-m5/reports/newman/2026-11-20T18-23-41-107Z/metadata.json|Genuine execution output and draft reports|659|
|hw06-m5/reports/newman/2026-11-20T18-23-41-107Z/suite.html|Genuine execution output and draft reports|1179263|
|hw06-m5/reports/newman/2026-11-20T18-23-41-107Z/suite.json|Genuine execution output and draft reports|4488320|
|hw06-m5/reports/newman/2026-11-20T18-23-41-107Z/summary.json|Genuine execution output and draft reports|579|
|hw06-m5/reports/newman/2026-11-20T18-23-41-107Z/transmitted-headers.jsonl|Genuine execution output and draft reports|18652|
|hw06-m5/reports/pdf-validation.json|Genuine execution output and draft reports|354|
|hw06-m5/reports/reproduction-run.json|Genuine execution output and draft reports|710|
|hw06-m5/reports/test-summary.md|Genuine execution output and draft reports|966|
|hw06-m5/reports/workbook-validation.ndjson|Genuine execution output and draft reports|586|
|hw06-m5/reproduction-console.log|Dependency lock, README or execution console|15988|
|hw06-m5/scripts/build-cases.py|Reproducible local build/run/validation|14061|
|hw06-m5/scripts/build-collection.cjs|Reproducible local build/run/validation|7444|
|hw06-m5/scripts/build-pdfs.py|Reproducible local build/run/validation|4391|
|hw06-m5/scripts/design-stages.py|Reproducible local build/run/validation|5921|
|hw06-m5/scripts/enrich-contracts.py|Reproducible local build/run/validation|6122|
|hw06-m5/scripts/finalize-reports.py|Reproducible local build/run/validation|22628|
|hw06-m5/scripts/generator-demo.py|Reproducible local build/run/validation|1504|
|hw06-m5/scripts/inventory.py|Reproducible local build/run/validation|2120|
|hw06-m5/scripts/postman-session.cjs|Reproducible local build/run/validation|152|
|hw06-m5/scripts/run-suite.cjs|Reproducible local build/run/validation|11190|
|hw06-m5/scripts/verify-deliverables.py|Reproducible local build/run/validation|4777|
|hw06-m5/scripts/write-docs.py|Reproducible local build/run/validation|22360|
|hw06-m5/skills/api-test-generator/SKILL.md|Reusable test-generation skill|1891|
|hw06-m5/submission-checklist.md|Dependency lock, README or execution console|1317|
|hw06-m5/tests/cases.corrected.ai.json|Original/corrected cases/schema and audit proposals|178318|
|hw06-m5/tests/cases.execution-view.json|Original/corrected cases/schema and audit proposals|194831|
|hw06-m5/tests/cases.original.json|Original/corrected cases/schema and audit proposals|141988|
|hw06-m5/tests/corrections.proposed.json|Original/corrected cases/schema and audit proposals|63977|
|hw06-m5/tests/fixture-corrections.json|Original/corrected cases/schema and audit proposals|11700|
|hw06-m5/tests/schemas.json|Original/corrected cases/schema and audit proposals|2127|
