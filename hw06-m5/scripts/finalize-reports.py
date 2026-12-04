from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import json, hashlib, shutil
R=Path(__file__).resolve().parents[1]
def get(p):return json.loads((R/p).read_text('utf8'))
def put(p,s):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf8')
run=get('reports/latest-run.json'); d=run['directory']; metrics=run['metrics']; results=get(d+'/case-results.json')
original=get('tests/cases.original.json'); corrected=get('tests/cases.corrected.ai.json'); byid={c['id']:c for c in corrected}
repro=get('reports/reproduction-run.json'); rd=repro['directory']
table='|Feature|Generated|Human reviewed|Student authored|Executed|PASS|FAIL|BLOCKED|\n|---|---:|---:|---:|---:|---:|---:|---:|\n'
for f in ['FR04','FR11','FR16']:
 rows=[x for x in results if x['feature']==f];cnt=Counter(x.get('result',x['status']) for x in rows)
 table+=f"|{f}|35|0|0|{cnt['PASSED']+cnt['FAILED']}|{cnt['PASSED']}|{cnt['FAILED']}|{cnt['BLOCKED']}|\n"
table+=f"|Overall|105|0|0|{metrics['executed']}|{metrics['passed']}|{metrics['failed']}|{metrics['blocked']}|\n"
put('reports/test-summary.md','# Test summary\n\n'+table+f'\nPrimary run: {d}. Main HTTP requests115 (transport failures0), Newman assertions302:265 PASS/37 FAIL. Data-driven2 requests/4 assertions PASS. SQLite sidecar19 assertions:12 PASS/7 FAIL. Request/assertion counts khác test case counts: helper baseline/GET read-after-write không phải case mới. Reproduction7 selected cases,11 requests,27 assertions; không cộng vào unique executed77.\n\nPASS nghĩa là automation draft đáp ứng oracle hiện tại, không phải human approval. BLOCKED28 chưa gửi request, bao gồm phone null/empty optional policy chưa rõ. Unknown policy không tính PASS. Toàn suite exit1 vì lỗi thật, không có all-passing result.\n')

# Original/corrected versions: persist a visible, per-case diff without rewriting history.
diffs=[]
for a,b in zip(original,corrected):
 if a['input']!=b['input']:
  diffs.append({'id':a['id'],'issue':'Shared mutable fixture aliasing trong AI builder làm prefix bị ghi đè','original_input':a['input'],'corrected_ai_input':b['input'],'classification_proposed':'INVALID','human_classification':None,'approval':'PENDING_HUMAN_REVIEW'})
put('tests/fixture-corrections.json',json.dumps(diffs,ensure_ascii=False,indent=2))
audit=(R/'docs/02-ai-test-audit.md').read_text('utf8')
audit+='\n## Phát hiện sau execution: lỗi AI test data\n\nShared mutable object làm prefix name của một số original FR16 case sai; đây là test-data issue, không phải SUT bug. 2 case valid ban đầu fail DB check; sau deep-copy fixture cả2 PASS. Bản nguyên gốc giữ nguyên; bản sửa AI: tests/cases.corrected.ai.json; diff theo ID: tests/fixture-corrections.json. Chưa có human-reviewed final version.\n\n'
for c in diffs:
 audit+=f"- {c['id']}: đề xuất INVALID cho fixture original, sửa deep-copy và prefix theo case. Human classification/correction: trống. PENDING_HUMAN_REVIEW.\n"
put('docs/02-ai-test-audit.md',audit)
proposals=get('tests/corrections.proposed.json')
for c in proposals:
 if c['id'] in {x['id'] for x in diffs}:c.update(proposed_classification='INVALID',suggested_correction='Dùng per-case deep-copy fixture; xem fixture-corrections.json')
put('tests/corrections.proposed.json',json.dumps(proposals,ensure_ascii=False,indent=2))

bugs=[
 ('M5-BUG-01','Phone không hợp lệ vẫn được lưu','FR04','Medium','P2','M5-FR04-TC019','README FR-04: phone bắt đầu0,10–11 digits','PUT phone="012345678" trả200, GET sau đó có phone9digits.','PUT không validate trước UPDATE.'),
 ('M5-BUG-02','User tự sửa role thành admin qua profile','FR04','High','P1','M5-FR04-TC032','README FR-04, SEC-06','PUT role="admin" trả200; GET role từ user thành admin. Token cũ không tự đổi role; report không khẳng định token cũ có quyền admin.','Destructure role từ req.body và append vào UPDATE.'),
 ('M5-BUG-03','Order detail trả dữ liệu khi không có JWT','FR11','High','P1','M5-FR11-TC008','api_specification §4; SEC-02','Anonymous GET /api/orders/201 trả200, order201/user_id101.','Route detail không authenticateToken.'),
 ('M5-BUG-04','Order detail cho đọc đơn người khác (IDOR)','FR11','High','P1','M5-FR11-TC017','README FR-11: chỉ xem own orders','Token A101 GET /api/orders/203 trả200, owner102.','Query chỉ WHERE id, không owner condition.'),
 ('M5-BUG-05','User thường import được sản phẩm','FR16','High','P1','M5-FR16-TC007','API spec §6; README FR-12, SEC-03','Token B102 role=user POST batch trả200 inserted1; DB có1 row của TC.','Import có JWT guard nhưng không role check.'),
 ('M5-BUG-06','Giá zero/âm/nonnumeric vẫn được import','FR16','Medium','P2','M5-FR16-TC008','README FR-16: price>0','POST price0 trả200 inserted1, DB row price0. Full run còn ghi nhận negative/alphabet/null cases.','Chỉ kiểm row.name trước stmt.run.'),
 ('M5-BUG-07','Batch có dòng lỗi vẫn commit dòng hợp lệ','FR16','High','P1','M5-FR16-TC026','README FR-16: rollback all-or-nothing','Batch valid+name empty trả200 inserted1 và errors có lỗi; DB giữ1 row valid thay vì0.','Không BEGIN/ROLLBACK transaction, từng INSERT autocommit.')]
bugrows=[]; alltext='# Bug reports — local confirmed, screenshots pending\n\n7 vấn đề được tái lập riêng. Severity/priority là AI đề xuất, chờ sinh viên duyệt. Không có issue đã publish. Missing screenshot không được thay bằng ảnh tạo từ log.\n'
for bid,title,f,sev,pri,cid,source,actual,cause in bugs:
 c=byid[cid];request={'method':c['method'],'url':'http://127.0.0.1:3000'+c['endpoint'],'headers':{'X-Student-Id':'23120330','Authorization':f'Bearer <local {c["token"]}>' if c['token'] else '<absent>'},'body':c['input']}
 text=f'''# {bid} — {title}

- Feature: {f}. Severity {sev}, Priority {pri} (AI đề xuất).
- Status: local reproduced / PENDING_HUMAN_REVIEW; screenshot NEEDS_EVIDENCE.
- Environment: Node22.17.1, Express5.2.1, SQLite, isolated copy backend; loopback:3000, MSSV23120330.
- Preconditions: chạy `node scripts/postman-session.cjs`; fixtures A101/B102/admin104, orders201–205; dùng environment ephemeral của session.
- Steps: gửi minimal request dưới đây; với profile đọc lại GET /api/users/me; với import xem response và database-checks.json; so requirement.
- Expected: {source}. {'Không persist phone sai.' if cid.endswith('FR04-TC019') else 'Không cho phép forbidden mutation/access; import invalid batch phải không có rows.' if f!='FR11' else 'Không trả order khi không hợp lệ quyền truy cập.'} Exact error code không quy định; 401/403 trong middleware chỉ implementation baseline.
- Actual: {actual}
- Evidence primary: ../../{d}/suite.json, case-results.json, database-checks.json.
- Independent reproduction: ../../{rd}/suite.json, case-results.json, database-checks.json; ../.. /reproduction-console.log (root hw06-m5).
- Root-cause hypothesis/source review: {cause}
- GitHub Issue URL: NEEDS_EVIDENCE (chưa publish, cần user authorization).
- Screenshot: NEEDS_EVIDENCE (Postman UI thật; không có ảnh giả).

```json
{json.dumps(request,ensure_ascii=False,indent=2)}
```

Impact: {'Có thể làm lộ dữ liệu khác chủ hoặc vượt ranh giới quyền.' if sev=='High' else 'Dữ liệu được persist trái ràng buộc business.'} Không claim production exposure; chỉ demo local có authorization.
'''
 put(f'reports/bugs/{bid}.md',text)
 put(f'reports/issue-drafts/{bid}.md',text+'\nDraft only: thêm screenshot thật trước khi publish GitHub issue.\n')
 alltext+=f'\n## {bid} — {title}\n\n{actual} Nguồn expected: {source}. Reproduced case {cid}. Xem bugs/{bid}.md. Screenshot và Issue URL: NEEDS_EVIDENCE.\n'
 bugrows.append({'id':bid,'title':title,'feature':f,'severity':sev,'priority':pri,'case':cid,'status':'LOCAL_REPRODUCED / PENDING_HUMAN_REVIEW','evidence':rd+'/case-results.json','issue':'NEEDS_EVIDENCE','screenshot':'NEEDS_EVIDENCE'})
put('reports/Bug_Report.md',alltext);put('reports/bugs.json',json.dumps(bugrows,ensure_ascii=False,indent=2))

critique='''Bản nháp AI, cần sinh viên tự sửa và duyệt; đây không phải lời phản ánh cá nhân đã được xác nhận.

Trong quá trình hỗ trợ bài M5, AI đã tạo một lỗi fixture có thể làm sai kết luận kiểm thử. Các request import dùng chung object sản phẩm, nên thao tác gắn prefix theo test case ghi đè dữ liệu của case trước. Hai trường hợp hợp lệ M5-FR16-TC001 và TC002 vì vậy thất bại ở bước kiểm tra database, dù Newman không báo lỗi response. Việc dùng deep copy đã sửa nguyên nhân này; bản đầu được giữ lại và bản sửa được lưu riêng để người học đánh giá.

AI cũng đọc tín hiệu khởi tạo database quá sớm. Thông báo initialized xuất hiện trước khi hàng đợi SQLite hoàn tất, khiến lần chạy đầu gặp lỗi bảng chưa tồn tại. Harness sau đó phải chờ seed thực sự sẵn sàng. Một lần chạy khác bị sandbox từ chối kết nối loopback; các kết quả ấy là lỗi môi trường, không chứng minh lỗi sản phẩm.

Các ví dụ cho thấy output hợp lý về hình thức vẫn cần kiểm tra quan hệ giữa fixture, request và oracle. Với tài liệu thiếu HTTP status hoặc exact schema, AI phải công khai khoảng trống thay vì biến hành vi implementation thành yêu cầu. Sinh viên cần đối chiếu từng classification, tự viết phần mở rộng, tự thiết kế sơ đồ và phân tích những quyết định đã thực sự đưa ra. Chạy automation thành công không thay thế human review, còn assertion thất bại chỉ là điểm bắt đầu điều tra.'''
put('reports/AI_Critique_Draft.md','# AI Critique Draft\n\n'+critique+'\n')
put('reports/critique-word-count.json',json.dumps({'method':'whitespace split, Vietnamese word/token convention','count':len(critique.split()),'status':'AI_DRAFT / PENDING_HUMAN_REVIEW'}))
prompt=Path('C:/Users/Admin/.codex/attachments/a4d75fd6-81a2-45b5-8c30-583da9143a31/Pasted text.txt')
if prompt.exists():shutil.copyfile(prompt,R/'evidence/user-master-prompt.txt')
ai=f'''# AI Audit Report

Tuyên bố bản nháp: “I use AI tools for the following tasks”: phân tích nguồn, A–G test design, audit proposals, fixture/collection/harness, Newman execution và diagnostics, draft bug/CI/report, Excel/PDF, reusable skill. Sinh viên chưa duyệt câu tuyên bố này. Tool: Codex (OpenAI), functions shell/apply_patch, web read-only GitHub, Newman6.2.1 + htmlextra1.23.1. Không có transcript của model khác.

Prompt gốc do user cung cấp đã copy nguyên văn tại evidence/user-master-prompt.txt; followup thật cung cấp MSSV23120330. Không có timestamp gốc của message trong file attachment, nên timestamp message là UNAVAILABLE, không lấy filemtime thay lịch sử. Không thể export toàn bộ conversation/tool transcript bằng API hiện có. Audit này là artifact/command ledger, không phải transcript dựng lại. Sinh viên cần export chat Codex thật khi chuẩn bị bài nộp.

Chronology có nguồn thời gian thực:

| Evidence | Actual timestamp/source | Task/output | Review |
|---|---|---|---|
|evidence/source-manifest.json|recorded_at trong JSON|hash nguồn và A–F saved outputs|PENDING_HUMAN_REVIEW|
|reports/newman/*/metadata.json|started_at,finished_at|thực chạy harness; log lỗi nếu có|PENDING_HUMAN_REVIEW|
|{d}|{metrics['finished_at']} UTC|primary suite77 cases;52 PASS25 FAIL|PENDING_HUMAN_REVIEW|
|{rd}|{repro['metrics']['finished_at']} UTC|7 independent reproductions|PENDING_HUMAN_REVIEW|
|reports/generator-demo/FR04.json|executed_at|35-case deterministic replay validation|PENDING_HUMAN_REVIEW|

Lỗi thật và corrections: startup race -> wait seed; network EACCES -> rerun allowed outside sandbox; shared fixture alias -> per-case deep copy. Bản original giữ trong tests/cases.original.json, diff ở fixture-corrections.json; corrected AI case set chưa phải student-approved. Python thiếu pymupdf/PyYAML và cp1252 stdout error được ghi nhận; dùng pypdf + UTF8, skill validator còn blocked nếu thiếu yaml. Original EACCES run ban đầu đã có lỗi phân loại79 cases thành FAIL mặc dù không nhận HTTP response; run đó invalid cho business metrics, không dùng tổng kết. Runner mới đánh dấu transport error BLOCKED.

Ảnh screenshot, human review, authored extension, diagram, personal reflection và issue/CI URLs không được AI chứng nhận. Không có Moodle submission, push, public issue creation. Trạng thái chung AI_DRAFT/PENDING_HUMAN_REVIEW; thực thi có evidence EXECUTED.
'''
put('reports/AI_Audit_Report.md',ai)
completion='''|Giai đoạn|Trạng thái|Còn thiếu|
|---|---|---|
|1 Repository audit|Completed|Git history không tồn tại local|
|2 Contract/RTM|Completed với unknowns rõ|exact schemas và unspecified policies|
|3 AI generation|Completed|105 original + corrected draft, chưa human-approved|
|4 Human audit|Pending human action|105 classifications/corrections cần sinh viên duyệt|
|5 Student extensions|Pending human action|15 cases tự viết chưa có|
|6 Postman automation|Completed draft|chưa implement student cases chưa được viết|
|7 Real execution|Partially completed|77/105 run;28 contract-blocked; full suite FAIL|
|8 Bug investigation|Partially completed|7 local reproduced; screenshots/issues chưa có|
|9 CI/CD|Partially completed|workflow có; GitHub runs/commits/URLs/screenshots thiếu|
|10 Generator|Partially completed|skill/pseudocode/local demo có; student diagram thiếu|
|11 AI audit/critique|Partially completed|ledger/draft có; full transcript và personal revision|
|12 Excel|Completed; export/formulas/render verified|draft review status giữ pending|
|13 Report/submission|Partially completed|report MD/PDF có; grade/ZIP/public links pending|
|Git discipline|Blocked|không có .git; không tạo lịch sử giả|
'''
sections=[
('Giới thiệu','Bài HW06-AI API Testing cá nhân, MSSV23120330, allocation M5. Đây là gói kỹ thuật AI-assisted để review, chưa phải bài nộp hoàn chỉnh. Đề local8 trang đã đọc; chưa xác nhận bản suffix(7).'),
('Tổng quan SUT','EShop Node/Express/SQLite; frontend React/Expo. README là SRS, api_specification là endpoint contract. Xem docs/00-repository-audit.md.'),
('Phạm vi và lựa chọn API','3 functional groups,5 endpoint-method combinations: FR04 GET/PUT users/me, FR11 GET orders/my-orders và orders/:id, FR16 POST admin/import-products. Không test độc lập features của thành viên khác. Fixture trực tiếp là prerequisite.'),
('Môi trường và công cụ','Node22.17.1; Newman6.2.1; htmlextra1.23.1; dependency lock; cloned source files trong .runtime. HTTP127.0.0.1:3000, X-Student-Id23120330. Original DB SHA256 giữ nguyên. Không chạy production.'),
('Phương pháp thiết kế','A input/output → B EP → C BVA → D state → E security → F schema → G consolidation; 18 intermediate outputs +3 case designs. 105 cases có provenance. Xem docs/ai-generation và cases.original.json; corrected AI version tách riêng.'),
('FR-04 phân tích và thực thi','35 AI cases;30 executed;20 PASS10 FAIL;5 BLOCKED. Phone boundaries9/10/11/12, JWT classes, read-after-update, role invariant và own mutation. Phone validation/role failures đã reproduce riêng. Null/empty phone chưa có optional policy nên BLOCKED.'),
('FR-11 phân tích và thực thi','35 AI cases;22 executed;14 PASS8 FAIL;13 BLOCKED. List owner/empty/multiple và detail across5 fixture states. Detail thiếu JWT và ownership gây failure; không kiểm state-machine transitions FR10.'),
('FR-16 phân tích và thực thi','35 AI cases;25 executed;18 PASS7 FAIL;10 BLOCKED. JSON API theo spec, không multipart. Admin/price/atomicity bugs; CSV quoting trên UI mới có static finding, chưa browser evidence.2 initial valid-case DB failures là fixture bug đã sửa.'),
('Audit AI test cases','Tất cả105 vẫn PENDING_HUMAN_REVIEW. Mỗi case có AI classification proposal. Original/corrected AI/human final được tách; human final chưa tồn tại. docs/02-ai-test-audit.md và tests/fixture-corrections.json.'),
('Student-authored extensions','0 authored,15 ô trống theo3 features. Gợi ý gap riêng, không tính là sinh viên tự viết. Đề PDF yêu cầu cases of your own; phê duyệt gợi ý AI không tự chứng minh authorship.'),
('Security testing','SEC02,03,05,06 có analysis/tests theo applicability. SEC01 storage/SEC07 OTP ngoài scope. SEC04 UI unverified. Role escalation ở DB được chứng minh, không claim JWT cũ tự có admin quyền. Xem contract security table.'),
('Schema validation','Minimum derived schemas + ownership/value assertions, error shape implementation-only. Không có exact schemas trong contract nên chưa hoàn thành exact-schema guarantee. Đây là limitation cần nêu rõ.'),
('Postman/Newman execution',table+'\n'+f'Run {d};115 main HTTP requests,302 assertions(37 fail);2 data-driven requests/4 assertions pass. SQLite19 sidecar checks(7 fail). Không cộng helper/reproduction thành cases mới. Dùng collection/folders, central pre-request, console, environment+collection variables, data-driven Newman, assertions và reporters. Chưa dùng Postman workspace/monitor/mock/UI Runner. Console wire log thật không thay authentic Postman screenshot. Postman launch qua Computer Use bị unknown or expired node_repl continuation; sau reset không có target window.'),
('Bug analysis','7 local reproduced issues, AI-proposed severity. Chi tiết reports/Bug_Report.md, bugs/*.md và issue-drafts/*.md. Screenshot và GitHub URL vẫn NEEDS_EVIDENCE. Static CSV parser và password exposure được ghi observations, không tăng confirmed bug count.'),
('CI/CD','Workflow .github/workflows/hw06-m5.yml chuẩn bị, backend isolation/npm ci/report artifact/exitcode. Không có actual Actions run. Baseline có lỗi thật nên không claim all passing. DEMO_FAIL thêm assertion an toàn, không tính là exactly-one-fail khi baseline còn lỗi. Xem CI_CD_Report.md.'),
('AI-driven generator','Skill, architecture decisions, pseudocode và local deterministic replay35FR04 đã chạy. Không có LLM API call trong replay. Source hash gate chặn drift. Sơ đồ PENDING_STUDENT_DRAWING; hướng dẫn không phải diagram.'),
('AI Audit Report',ai),
('AI Critique',critique),
('Giới hạn','Thiếu human review,15 authored cases, authentic screenshots, tự vẽ diagram, Git clone/history/commits, public student repo/Issues, actual CI2 runs, self-assessed grade và final ZIP. Exact schema/status thiếu; không suy diễn implementation thành expected. Historical failures không bị xóa.'),
('Kết luận','Bộ draft có khả năng chạy lặp lại trên SUT cô lập và giữ provenance/evidence thật.77 cases đã chạy,52 PASS25 FAIL,28 BLOCKED. Bài nộp chưa đạt toàn bộ academic gates; không tự chấm điểm.'),
('Phụ lục và evidence',completion+f'\nPrimary {d}; reproduction {rd}; CLI execution-console.log/reproduction-console.log; source-manifest.json; testcase workbook và PDF cùng reports. Upstream https://github.com/ttbhanh/eshop-sut chỉ là nguồn SUT, không phải public repo bài nộp của sinh viên.\n')]
main='# HW06-AI API Testing — M5\n\nAI_DRAFT / PENDING_HUMAN_REVIEW. MSSV23120330.\n'
for i,(title,body) in enumerate(sections,1):main+=f'\n## {i}. {title}\n\n{body}\n'
put('reports/Main_Report.md',main)
readme=f'''# HW06 M5 — 23120330

Gói AI-assisted draft, chưa final submission. Nguồn SUT: https://github.com/ttbhanh/eshop-sut . Public repository bài nộp cá nhân: NEEDS_EVIDENCE. Chỉ M5,3 groups/5 endpoint-method combinations. Vietnamese reports; chưa human approval.

## Chạy lại

Node22 và npm. Từ thư mục hw06-m5:

```powershell
npm ci --no-audit --no-fund
node scripts/run-suite.cjs
```

Sẽ có exit1 nếu business assertions fail; exit2 khi môi trường/startup lỗi. Port3000 cần trống; không cần chạy backend gốc. Harness copy source bất biến vào .runtime, seed database riêng, tạo ephemeral JWT fixture, luôn gắn X-Student-Id23120330 và dừng child server sau run. Đừng chạy backend/database.js gốc vì DROP TABLE. Cleanup không xóa DB gốc; mỗi run mới thư mục riêng. Reports mỗi timestamp không ghi đè nhau. node_modules/.runtime/.npm-cache không đưa lên Git.

Postman UI session: `node scripts/postman-session.cjs`, import postman/collection.json và .runtime/local.environment.json; chụp console thật; Ctrl+C để dừng. Không commit token environment. Main suite không cần login API vì dùng white-box local fixture JWT, không phải FR02 coverage.

Collection export tái tạo: `node scripts/build-collection.cjs` đọc corrected AI case data. Generator demo: `python scripts/generator-demo.py --feature FR04`. Build scripts design-stages/build-cases là provenance nguồn tạo draft; không chạy lại design-stages để ghi đè mốc source-manifest cũ. Original cases được giữ, corrections không phải human approval.

## Kết quả thật

{table}

Evidence: {d}; Newman JSON/HTML thực đã redact local secrets, CLI execution-console.log. Assertions302/37fail; DB19/7fail; data-driven4/0fail. 7 vấn đề đã tái lập riêng, chưa screenshots/issues. Xem reports/Main_Report.md/.pdf, Test_Cases.xlsx, AI_Audit_Report và AI_Critique_Draft.

## Self-assessment chưa duyệt

|Tiêu chí|Tối đa|Sinh viên tự chấm|
|---|---:|---|
|API1 FR04|30|PENDING|
|API2 FR11|30|PENDING|
|API3 FR16|30|PENDING|
|Agent Skill|10|PENDING|
|Total|100|PENDING|

Chưa tạo ZIP vì chưa được grade approval. Xem submission-checklist.md để hoàn thiện review,15 tự viết, diagram, screenshot, Git/CI/issues. Không push/publish/submit đã thực hiện.

## Completion matrix

{completion}
'''
put('README.md',readme)
put('reports/completion-matrix.md',completion)
print(json.dumps({'finalRun':d,'bugs':len(bugs),'fixtureCorrections':len(diffs),'critiqueWords':len(critique.split())}))
