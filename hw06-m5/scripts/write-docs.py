from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, shutil
R=Path(__file__).resolve().parents[1]; REPO=R.parent
def put(p,s):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
audit='''# 00 — Repository audit

Trạng thái: EXECUTED (kiểm tra read-only); nội dung AI_DRAFT / PENDING_HUMAN_REVIEW.

## Nguồn và phạm vi

Đã đọc PDF `2026.HW06.API Testing_En.pdf` (8 trang), không tìm thấy file có suffix `(7)`. Chưa thể khẳng định hai bản giống nhau. PDF trang 3–5 xác nhận 3 nhóm feature, target ≥35 case/nhóm, human audit, ≥5 case tự viết/nhóm, Newman, CI hai kết quả; trang 6–8 quy định evidence, critique, Git log và package. Không có AGENTS.md trong checkout hoặc các thư mục cha kiểm tra được. Không có SRS.md riêng; README.md có tiêu đề System Requirements Specification, version 2.0 ngày 2026-05-14. SEC nằm ở README §9, không ở api_specification.md như PDF nói.

Repository nguồn https://github.com/ttbhanh/eshop-sut đã truy cập read-only. Thư mục local là source export, không có .git: git status/branch/remote/log đều trả `fatal: not a git repository`. Không suy đoán local bằng một commit upstream. Không init một lịch sử mới để thay thế lịch sử thiếu. Branch và meaningful commits hiện BLOCKED; cần đưa artifacts vào clone/fork thực của sinh viên.

## Kiến trúc và dependency

Backend Node CommonJS / Express 5 / body-parser / JWT / sqlite3, server.js nguyên khối, port hardcoded 3000; DB SQLite cục bộ. Web và admin React/Vite/Tailwind, mobile Expo. Không cần khởi động UI cho API suite. Không có migration framework, CI/Postman/Newman artifacts ban đầu. backend/test_profile.js là script cũ, không sửa/chạy vì có thể tác động DB gốc. backend package không có start script; chạy `node server.js`, npm test chỉ in lỗi placeholder. Node đã kiểm tra v22.17.1, npm10.9.2, Python3.14.4. Dependency test cài riêng trong hw06-m5; package-lock khóa graph.

## Endpoint M5 thực tế

| FR | Method/path | Middleware/input | State |
|---|---|---|---|
|04|GET /api/users/me|authenticateToken; SELECT * users|read|
|04|PUT /api/users/me|authenticateToken; name,shipping_address,phone,role|UPDATE own id from JWT|
|11|GET /api/orders/my-orders|authenticateToken|WHERE user_id JWT; id DESC|
|11|GET /api/orders/:id|không middleware|SELECT theo id, không owner|
|16|POST /api/admin/import-products|authenticateToken, không admin guard; JSON products[]|stmt INSERT từng dòng, không transaction|

## Fixture và môi trường

Chỉ loopback http://127.0.0.1:3000, JWT white-box được ký từ secret có sẵn trong source, không kiểm thử login. DB fixture có A101/B102/C103/admin104, orders201–205 nhiều chủ/trạng thái. Không gọi registration/checkout/product CRUD để tạo fixture. Mỗi run copy nguyên server.js/database.js vào `.runtime/<timestamp>`; sqlite mới chỉ trong thư mục đó. Harness không đổi backend/source/database gốc. Port đã có dịch vụ thì BLOCKED, không kill tiến trình người dùng. Setup và cleanup ở harness, Postman folders setup/cleanup để trống có giải thích.

## Rủi ro và sai khác

1. `database.js` DROP tất cả bảng ngay khi require, khác setup guide nói chỉ seed lần đầu. Không chạy backend gốc.
2. PUT cho sửa role, không validate phone: trái FR04/SEC06.
3. Detail không JWT/owner: trái API spec §4, FR11, SEC02.
4. Import không role guard: trái spec §6/FR12/SEC03.
5. Import không validate price/transaction: trái FR16; missing-name batch bị partial commit.
6. JSON import hoàn toàn phù hợp api_specification §6.3. CSV upload thuộc frontend, không phát minh multipart field. Frontend split(',') không RFC4180, chỉ static finding chưa có browser reproduction.
7. Exact success/error schemas và nhiều HTTP codes chưa được đặc tả; dùng minimum derived schema có ghi nhãn, không khẳng định exact-spec validation.
8. GET profile trả password/reset_token: observation exposure, không mở rộng FR01/password-storage audit.

## Giữ nguyên / blockers

Giữ nguyên toàn bộ backend, frontend, database, spec, PDF và test_profile.js; source hashes trước/sau được kiểm tra. Không xóa/reset DB. Git history/commit, human audit, 15 student cases, diagram, screenshots console/bugs, public issues và CI URLs còn thiếu. Không push/publish/submit. npm trong sandbox không resolve DNS registry; retry được phép ngoài sandbox thành công, chỉ dependency trong hw06-m5. PDF extraction ban đầu thiếu pymupdf rồi stdout cp1252 gây lỗi; dùng pypdf và UTF-8 thành công.
'''
put('docs/00-repository-audit.md',audit)
contract='''# 01 — API contract analysis

AI_DRAFT / PENDING_HUMAN_REVIEW. Priority: PDF cho nghĩa vụ học thuật; README(SRS)/api_specification cho expected; source chỉ observed behavior. Source định vị máy đọc: evidence/source-locations.json.

## FR-04

SPECIFIED: auth Bearer JWT, own profile; editable name/shipping_address/phone; phone bắt đầu 0 dài 10–11 chữ số; role không được client sửa. API spec §2.2 chỉ thông tin cơ bản; email SRS chỉ cấm qua UI nên oracle API email/password immutable là suy luận từ allowlist, cần human review. Required/optional, name/address max/min, null policy, partial PUT/concurrency policy UNSPECIFIED. Phone được suy ra string để giữ leading zero, exact type error status UNSPECIFIED. IMPLEMENTATION_ONLY: thiếu token401, sai/hết hạn403, GET200 và SELECT *, PUT200 {message:'Profile updated'}, undefined binding thành null; DB không CHECK constraint. CONFLICTING: role mass assignment và phone không validate. Successful full update có GET verification; invalid phone phải giữ state. No role change là business invariant dù server trả 2xx hay4xx; không bịa code403 cho mass assignment. GET schema tối thiểu derived, không exact response schema.

## FR-11

SPECIFIED: chỉ đơn chính mình, auth ở spec §4, thông tin mã/ngày/tổng/trạng thái. UI màu/tiếng Việt không kiểm bằng JSON API. IMPLEMENTATION_ONLY: list200 array, fields từ orders table, list DESC; detail200 object hoặc404 {error:'Order not found'}. CONFLICTING: detail không auth/owner. UNSPECIFIED: ID integer domain/status malformed, pagination/filter/sort, ownership-change API. Fixtures nhiều owner, empty history và 5 states, không gọi state transitions FR10. Schema derived: id,user_id integer,total_amount number,status string,created_at string. Ownership kiểm ở cả list và detail. List/detail fixture consistency kiểm các giá trị, DB orders phải nguyên vẹn.

## FR-16

SPECIFIED: Admin only, CSV .csv header name,price,description,imageUrl,category_id, RFC4180 quoted comma, name nonempty, price>0, all-or-nothing, báo số thành công/lỗi/lý do. API spec §6.3 xác định application/json {products:[]} sau frontend parsing. Không có multipart form field. Encoding/duplicate policy/idempotency/max row/max file/name max/category existence trong import UNSPECIFIED; không lấy FR15 thành requirement FR16 khi chưa làm rõ. IMPLEMENTATION_ONLY: body-parser JSON default limit, products missing/null/nonarray/[] =>400 error string; từng row thiếu name bị bỏ qua, response200 {message,inserted,errors}; default description/image '', category1; không transaction. CONFLICTING: price sai vẫn insert, mixed invalid partial commit, user role vẫn import được. DB sidecar đếm prefix TC và so giá trị persisted với input. Formula-like literal chỉ kiểm storage, không kết luận formula execution. CSV frontend parser static split(',') không đúng RFC4180; genuine UI evidence chưa có.

## Security applicability

| ID | M5 applicability | Evidence / giới hạn |
|---|---|---|
|SEC-01|Không kiểm storage như feature độc lập|GET profile password exposure ghi observation, không claim FR01 coverage|
|SEC-02|Áp dụng cả3|JWT missing/invalid/expired/tampered; detail thiếu guard|
|SEC-03|Áp dụng FR16|admin/user token; token fixture có role xác định|
|SEC-04|UNVERIFIED tại UI|API nhận literal không chứng minh escape UI; chưa chạy browser|
|SEC-05|Áp dụng SQL paths M5|source parameterized; SQL-like literal profile/import; malformed order ID chưa có exact expected|
|SEC-06|Áp dụng FR04|role invariant bằng GET sau PUT|
|SEC-07|Inapplicable|OTP thuộc FR03 ngoài scope|

## Response schema policy

Không có exact JSON schema trong spec cho M5. Collection dùng minimum schemas với additional properties cho phép, kèm value/ownership assertions. Exact-schema gate còn NEEDS_EVIDENCE/spec clarification. Không dùng observed response bất kỳ làm oracle. HTTP401/403/200 dùng nhãn IMPLEMENTATION_ONLY; invalid business input chủ yếu assert business state và rejection-class, không suy diễn400/422. Diagnostics thời gian không có SLA nên không assert ngưỡng tự đặt.
'''
put('docs/01-api-contract-analysis.md',contract)
cases=json.loads((R/'tests/cases.original.json').read_text('utf8'))
loc={}
for filename in ['README.md','api_specification.md','backend/server.js','backend/database.js','frontend-admin/src/App.jsx']:
 lines=(REPO/filename).read_text('utf8').splitlines()
 loc[filename]=[{'line':i+1,'text':line.strip()} for i,line in enumerate(lines) if any(t in line for t in ['FR-04','FR-11','FR-16','SEC-0','/api/users/me','/api/orders/my-orders','app.get("/api/orders/:id"','/api/admin/import-products','const authenticateToken','DROP TABLE','split(",")'])]
put('evidence/source-locations.json',json.dumps(loc,ensure_ascii=False,indent=2))
trace='# Requirements traceability\n\n105 dòng, source và certainty nằm trong cases.original.json; execution join bằng stable ID.\n\n|Feature|Requirement/SEC|Method endpoint|Input|DB|Case|Evidence|\n|---|---|---|---|---|---|---|\n'
for c in cases:
 trace+=f"|{c['feature']}|{c['requirement']}|{c['method']} {c['endpoint']}|{('JWT; JSON body' if c['input'] else 'JWT; path/query')}|{dict(FR04='users',FR11='orders',FR16='products')[c['feature']]}|{c['id']}|reports/newman/<run>/case-results.json hoặc BLOCKED|\n"
put('docs/requirements-traceability.md',trace)
put('docs/diagram-instructions.md','''# Sơ đồ sinh viên tự vẽ

PENDING_STUDENT_DRAWING. Chưa có final PNG/Mermaid. Không có diagram do AI vẽ trong gói.

Thành phần gợi ý: source loader; source/version registry; contract extractor; uncertainty register; EP/BVA/state/security/schema designers; consolidator/deduplicator; human audit gate; approved exporter; fixture runner; evidence collector. Quan hệ: loader cấp nguồn cho extractor; contract và uncertainties cấp từng designer; consolidator liên kết source với case; gate quyết định approved subset; exporter cấp collection cho runner; collector trả result về RTM. Đây là mô tả hỗ trợ, không phải thiết kế đã được sinh viên quyết định.

Bạn cần tự quyết định: một agent hay nhiều stage? Người duyệt can thiệp ở đâu? Thiếu contract thì block hay exploratory? Lưu provenance bằng JSON hay DB? Tách executor ra sao? Deterministic renderer so với LLM generation trực tiếp có tradeoff gì?

Checklist: tự chọn thành phần/quan hệ; tự vẽ bằng công cụ tùy ý; thể hiện input/output, gate và nhánh uncertainty; giải thích lựa chọn bằng lời của bạn; lưu evidence/generator-diagram.png; ghi ngày/công cụ/tác giả; đối chiếu pseudocode; không tính các gợi ý trên là quyết định cá nhân đã thực hiện.
''')
put('docs/generator-design.md','''# AI-driven API test generator — design

AI_DRAFT / PENDING_HUMAN_REVIEW. Agent Skill điều phối AI bằng source-grounded stages A–G. Script local chỉ validate/render bộ case đã tạo, không giả vờ gọi một LLM trong runtime.

Input: spec paths, selected FR IDs, security requirements từ SRS, min35, constraints và source SHA256. Output: A–F Markdown, structured case JSON với source/certainty/oracle, corrections riêng, blocked register và Postman export. Data contract sử dụng tests/cases.original.json. Human fields ban đầu null/pending; không có code tự duyệt.

Design alternatives: LLM single-pass nhanh nhưng mất intermediate reasoning; sequential stages giữ provenance và giảm schema hallucination. Direct text-to-collection dễ sai status; structured cases + deterministic renderer kiểm được count và request headers. Separate executor cô lập state và không cho generator sửa SUT. Source drift phải làm reanalysis, không silently tái dùng suite.

Pseudocode:
```text
load sources and compute hashes
for each selected feature:
  extract inputs, outputs, constraints and unknowns; save A
  partition every meaningful parameter; save B
  derive only sourced boundaries; save C
  derive sequences within feature scope; save D
  map applicable security requirements; save E
  separate specified schema from minimum derived schema; save F
  consolidate cases with IDs, sources, oracle and provenance; save G
validate unique IDs, min count, scope, required fields, review states
block cases without a defensible oracle
write human audit proposals separately
export draft collection, marking it unreviewed
run only on isolated authorized fixtures; preserve raw evidence locally
join actual results to IDs; never infer review/authoring from execution
```

Demo: `python scripts/generator-demo.py --feature FR04` từ hw06-m5. Demo kiểm source fingerprints, validates dataset, xuất FR04 case/schema/analysis artifacts; đây là deterministic replay của AI outputs thật trong phiên này, không phải demo một LLM API chưa chạy. Muốn generation cho spec mới: invoke skill trong phiên AI, chạy A–F theo nguồn mới trước khi render. Video YouTube còn NEEDS_EVIDENCE, không bịa URL.
''')
put('skills/api-test-generator/SKILL.md','''---
name: api-test-generator
description: Generate source-grounded API test designs and Postman drafts from selected EShop features, with explicit uncertainty and human audit evidence.
---

Read selected API spec and SRS before source. Apply academic requirements from supplied assignment PDF. Keep selected feature groups explicit; dependencies are fixtures, not additional assigned features.

For each feature save separate intermediate outputs: A input/output identification, B equivalence classes, C sourced boundaries, D state sequences, E security applicability, F schema analysis. Only then consolidate G structured cases. Use >=35 meaningful cases per feature when the assignment requires it; do not pad with duplicates. Distinguish SPECIFIED, IMPLEMENTATION_ONLY, UNSPECIFIED and CONFLICTING. Unknown expected behavior becomes BLOCKED or exploratory, never a passing business test.

Use the case contract in ../../tests/cases.original.json and workflow rationale in ../../docs/generator-design.md. Preserve original content; corrections and human approval are separate records. Never mark human approval or student authorship based on execution. Keep five student extension slots blank per feature until actually authored. Require student ID on every HTTP request. Never run original EShop database.js: it drops tables on import. Copy unmodified server/database source into a disposable isolated directory.

Export with ../../scripts/build-collection.cjs only after validating the selected contract. Execute with ../../scripts/run-suite.cjs on loopback fixtures. Existing generation replay validation: ../../scripts/generator-demo.py. For changed source hashes reanalyze, do not bypass source drift. Preserve real command output and separate requests/assertions/case counts. Do not generate the student's self-drawn diagram or publish issues/push without authorization.
''')
put('scripts/generator-demo.py','''from pathlib import Path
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
''')
put('reports/CI_CD_Report.md','''# CI/CD report

Workflow: ../.github/workflows/hw06-m5.yml (repository root). Node22, npm ci + lockfile, backend source copy, isolated SQLite fixtures, Newman + JSON/HTML/CLI, pipefail, artifact upload always, no real account credentials. Tests có business failure phải trả exit1; config/startup failure exit2. Không continue-on-error.

Chưa push, chưa có GitHub Actions runs, SHA, screenshot hoặc URL. Không có .git local. Không thể tuyên bố workflow đã pass trên runner GitHub. Local evidence nằm reports/newman và execution-console.log.

| Run dự kiến | Commit SHA | Run URL | Screenshot | Status |
|---|---|---|---|---|
|Baseline toàn bộ suite pass|NEEDS_EVIDENCE|NEEDS_EVIDENCE|NEEDS_EVIDENCE|BLOCKED nếu SUT còn bug|
|Controlled one-failure demonstration|NEEDS_EVIDENCE|NEEDS_EVIDENCE|NEEDS_EVIDENCE|PENDING authorization to push|

DEMO_FAIL=1 thêm đúng một assertion sai (1==2), không thay sản phẩm. Nếu baseline còn lỗi, run sẽ có các lỗi thật cộng một lỗi demo, không được gọi là exactly-one-failure. Muốn two commits như PDF: trước hết giải quyết baseline hợp lệ trên branch riêng với thay đổi được duyệt, commit thực rồi chạy; sau đó commit thêm assertion demo và ghi run URL/SHA. Không loại test đang fail để dựng all-passing full-suite evidence. Không sửa SUT trong bài test này để che lỗi.
''')
put('evidence/README.md','''# Evidence register

Có thật: source-manifest, source-locations, reports/newman/<timestamp>, CLI execution-console.log, generator-demo. Suite JSON/HTML là output thật từ Newman, đã redact secrets fixture local; originals chỉ trong .runtime, không commit. Header wire evidence từ Newman request event có trong transmitted-headers.jsonl; đây không thay thế screenshot Postman.

PENDING / NEEDS_EVIDENCE: authentic Postman console screenshot, bug screenshots, GitHub issues URLs, passing/failing Actions URLs/screenshots/commit hashes, student-drawn diagram, full original Codex transcript export, optional generator demo video.

Capture Postman: chạy harness rồi import collection+environment template; token fixture ephemeral ở .runtime/local.environment.json chỉ dùng với đúng run database. Vì harness kết thúc server sau test, dùng lệnh `node scripts/postman-session.cjs` để giữ môi trường tương tác. Mở Postman Console, send một M5 request, mở request headers và console log X-Student-Id:23120330, chụp màn hình ứng dụng thật. Không chụp một ảnh dựng từ log HTML. Sau capture dừng session bằng Ctrl+C.

Capture bugs: dùng cùng session isolated, reproduce request theo report, mở raw request/status/response + GET verification rồi chụp. Chỉ upload issue khi sinh viên cho phép; attach screenshot thật vào issue và lưu URL.
''')
put('git-commit-log.txt','BLOCKED: source export has no .git.\nActual commands git status --short, git branch --show-current, git remote -v, git log -5 --oneline returned: fatal: not a git repository (or any of the parent directories): .git\nNo commit hashes were generated or fabricated.\n')
put('submission-checklist.md','''# Submission checklist

- [x] MSSV được user cung cấp: 23120330.
- [x] PDF local đọc được; xác minh bản (7) nếu có bản khác.
- [ ] Đọc lại lecture API testing (sinh viên tự xác nhận).
- [ ] Review từng AI case, classification/correction và explicit approval.
- [ ] Tự viết >=5 case mới/feature, giải thích gap; chưa có15 cases tự viết.
- [ ] Sau approval, implement và chạy các student cases.
- [ ] Tự quyết định và tự vẽ generator diagram.
- [ ] Sửa/duyệt critique200–300 words và xuất transcript Codex thật.
- [ ] Chụp Postman Console có transmitted X-Student-Id.
- [ ] Chụp bug reproduction; cho phép tạo GitHub issues và attach ảnh thật.
- [ ] Cung cấp clone/fork với .git và cho phép push khi sẵn sàng.
- [ ] Thực hiện2 CI runs đúng điều kiện, lưu SHA/URL/screenshots.
- [ ] Hoàn thiện Git commit log từ commit thật, không backdate.
- [ ] Cung cấp public repository link của sinh viên (upstream không phải bài nộp cá nhân).
- [ ] Duyệt self-assessment: API1 /30; API2 /30; API3 /30; AgentSkill /10.
- [ ] Chỉ tạo ZIP 23120330_HW06_AI_API_<grade000–100>.zip sau grade được duyệt.
- [ ] Sinh viên tự submit Moodle, kiểm deadline trên Moodle.
''')
print('Audit, contract, RTM, audit gate, generator skill/design and pending-evidence documents saved.')
