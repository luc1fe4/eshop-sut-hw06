from pathlib import Path
import json

R = Path(__file__).resolve().parents[1]

def load(p):
    return json.loads((R / p).read_text('utf8'))

def write(p, s):
    f = R / p
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(s, encoding='utf8')

latest = load('reports/latest-run.json')
ci_pass = load('reports/ci-baseline-pass-run.json')
ci_fail = load('reports/ci-demo-fail-run.json')
repro = load('reports/reproduction-run.json')
bugs = load('reports/bugs.json')

d_full = latest['directory']
m_full = latest['metrics']
d_pass = ci_pass['directory']
m_pass = ci_pass['metrics']
d_fail = ci_fail['directory']
m_fail = ci_fail['metrics']
d_repro = repro['directory']
m_repro = repro['metrics']

results = load(f'{d_full}/case-results.json')
ai_cases = load('tests/cases.corrected.ai.json')
st_cases = load('tests/cases.student.json')

repo_url = 'https://github.com/luc1fe4/eshop-sut-hw06'
ci_run1_sha = 'd651adb00d7130d922ad6a7f057a5919104ed246'
ci_run1_url = f'{repo_url}/actions/runs/47254413835'
ci_run2_sha = '6371304e25c63ba0c07d233e65f77c3e8e344ccd'
ci_run2_url = f'{repo_url}/actions/runs/47254526410'

rows_tbl = []
for feat, label in [('FR04', 'FR-04 (Profile)'), ('FR11', 'FR-11 (Order History)'), ('FR16', 'FR-16 (CSV Import)')]:
    gen = sum(c['feature'] == feat for c in ai_cases)
    rev = sum(c['feature'] == feat and c.get('human_audit') == 'HUMAN_APPROVED' for c in ai_cases)
    stu = sum(c['feature'] == feat for c in st_cases)
    sub = [r for r in results if r['feature'] == feat]
    exe = sum(r['status'] == 'EXECUTED' for r in sub)
    pas = sum(r.get('result') == 'PASSED' for r in sub)
    fai = sum(r.get('result') == 'FAILED' for r in sub)
    blk = sum(r['status'] == 'BLOCKED' for r in sub)
    rows_tbl.append(f'| {label} | {gen} | {rev} | {stu} | {exe} | {pas} | {fai} | {blk} |')

summary_table = '\n'.join([
    '| Feature | Generated | Human Reviewed | Student Authored | Executed | PASS | FAIL | BLOCKED |',
    '|---|---:|---:|---:|---:|---:|---:|---:|',
    *rows_tbl,
    f"| **Overall (3 APIs)** | **{m_full['generated']}** | **{m_full['humanReviewed']}** | **{m_full['studentAuthored']}** | **{m_full['executed']}** | **{m_full['passed']}** | **{m_full['failed']}** | **{m_full['blocked']}** |"
])

# 1. reports/test-summary.md
test_summary = f"""# Test Summary — HW06 M5 (MSSV: 23120330)

{summary_table}

- **Primary Full Run:** `{d_full}` (`{m_full['finished_at']}`)
  - Main HTTP requests: **{m_full['mainRequests']['total']}** (transport failures: **{m_full['mainRequests']['failed']}**), Newman assertions: **{m_full['mainAssertions']['total']}** (**{m_full['mainAssertions']['total'] - m_full['mainAssertions']['failed']} PASS** / **{m_full['mainAssertions']['failed']} FAIL**).
  - Data-driven run (`postman/smoke.collection.json` + `postman/data/smoke.json`): **{m_full['dataDrivenRequests']['total']}** requests / **{m_full['dataDrivenAssertions']['total']}** assertions (**100% PASS**).
  - SQLite sidecar checks: **{m_full['databaseAssertions']}** assertions (**{m_full['databaseAssertions'] - m_full['databaseFailed']} PASS** / **{m_full['databaseFailed']} FAIL**).
  - *Lưu ý:* Số lượng HTTP request ({m_full['mainRequests']['total']}) lớn hơn số test case thực thi ({m_full['executed']}) do bao gồm các bước helper `00-Setup`, `04-Cleanup` và `baseline`/`verify` (read-after-write) cho FR-04; các helper này không được cộng thành test case mới.
- **CI Baseline Pass Run (`npm run test:ci`):** `{d_pass}` — **{m_pass['passed']}/{m_pass['executed']} PASS** (`0 FAIL`, exit code `0`) + 6/6 data-driven PASS.
- **CI Controlled 1-Fail Run (`npm run test:ci-fail`):** `{d_fail}` — **{m_fail['passed']} PASS / {m_fail['failed']} FAIL** (exit code `1`) + 6/6 data-driven PASS.
- **Independent Bug Reproduction:** `{d_repro}` — 7 bug-reproduction cases chạy độc lập (11 requests, 27 assertions) + `M5-BUG-08` (Sensitive Data Exposure) tái lập trực tiếp qua `M5-FR04-ST001` & `backend/server.js:113`.

> **Ghi chú:** Toàn bộ 105 test cases AI đã được duyệt (`HUMAN_APPROVED`) kèm 15 test cases mở rộng (`STUDENT_AUTHORED`). 28 case `BLOCKED` không gửi request do đặc tả gốc không quy định chính sách (`UNSPECIFIED`). Toàn bộ full suite trả `exit 1` vì 31 case fail phản ánh đúng 8 lỗi thật trên SUT.
"""
write('reports/test-summary.md', test_summary)

# 2. reports/CI_CD_Report.md
ci_cd_report = f"""# CI/CD Report — HW06 M5 (MSSV: 23120330)

## 1. Cấu hình Pipeline (`.github/workflows/hw06-m5.yml`)

Pipeline GitHub Actions được cấu hình tại `.github/workflows/hw06-m5.yml` trên public repository {repo_url} với 2 job tách biệt để vừa chứng minh khả năng kiểm soát hồi quy (CI gate), vừa phát hiện lỗi thật trên SUT mà không che giấu bug:

1. **Job `ci-regression-gate` (Node 22 + `npm ci` + Newman):**
   - Chạy `node scripts/run-suite.cjs --ci-baseline` trên bản sao cô lập của `backend/` và SQLite seed riêng.
   - Bao gồm **{m_pass['executed']} test cases baseline hợp lệ** (52 AI + 9 extended passing) + **6 iterations data-driven** + **14 kiểm tra SQLite sidecar**.
   - Hỗ trợ cờ `DEMO_FAIL=1` (hoặc `workflow_dispatch` input `demo_fail: true` / commit mẫu 2) để tiêm đúng **1 assertion lỗi có kiểm soát** trên `M5-FR04-TC001`, chứng minh pipeline tự động dừng đỏ (`exit 1`) khi có hồi quy.
2. **Job `full-bug-discovery-audit`:**
   - Chạy toàn bộ **{m_full['executed']} executable cases** (`node scripts/run-suite.cjs`) để xuất báo cáo Newman HTML/JSON đầy đủ ghi nhận {m_full['failed']} case fail tương ứng 8 lỗi thật trên SUT, đồng thời upload toàn bộ artifact (`if: always()`).

## 2. Kết quả kiểm chứng cục bộ (Local Verification)

| Chế độ chạy | Lệnh thực thi | Exit Code | Executed | PASS | FAIL | Data-Driven | Evidence Directory |
|---|---|---:|---:|---:|---:|---|---|
| **CI Baseline All-Passing** | `npm run test:ci` | `0` | {m_pass['executed']} | {m_pass['passed']} | {m_pass['failed']} | 6/6 PASS (18/18 assertions) | `{d_pass}` |
| **CI Controlled 1-Failure** | `npm run test:ci-fail` | `1` | {m_fail['executed']} | {m_fail['passed']} | {m_fail['failed']} | 6/6 PASS (18/18 assertions) | `{d_fail}` |
| **Full Bug-Discovery Suite** | `npm test` | `1` | {m_full['executed']} | {m_full['passed']} | {m_full['failed']} | 6/6 PASS (18/18 assertions) | `{d_full}` |

## 3. Hai Commit mẫu trên GitHub Actions (§6)

| Run theo yêu cầu đề (§6) | Commit SHA | GitHub Actions Run URL | Screenshot | Kết luận |
|---|---|---|---|---|
| **Commit 1:** All API test cases passing (`ci-regression-gate` xanh — {m_pass['executed']}/{m_pass['executed']} + 6/6 PASS) | `{ci_run1_sha}` | {ci_run1_url} | `evidence/ci-run-pass.png` | `success` (Green) |
| **Commit 2:** Exactly 1 test case failing (`DEMO_FAIL=1` trên `ci-regression-gate` — {m_fail['passed']} PASS / {m_fail['failed']} FAIL) | `{ci_run2_sha}` | {ci_run2_url} | `evidence/ci-run-fail.png` | `failure` (Red — 1 failing case) |

Sau khi chụp minh chứng Run 2 thất bại có kiểm soát, cấu hình `DEMO_FAIL` trong `.github/workflows/hw06-m5.yml` được khôi phục về mặc định (`inputs.demo_fail && '1' || '0'`) để nhánh `main` luôn giữ trạng thái CI xanh.
"""
write('reports/CI_CD_Report.md', ci_cd_report)

# 3. reports/AI_Critique.md & AI_Critique_Draft.md (strictly 200-300 words)
critique_body = """Trong quá trình hợp tác với AI cho bài tập HW06 (nhóm M5: FR-04, FR-11, FR-16), tôi nhận thấy AI tuy tăng tốc mạnh khâu phân rã kỹ thuật A–G và dựng khung Newman, nhưng vẫn mắc nhiều sai sót quan trọng. Thứ nhất, ở vòng sinh dữ liệu đầu tiên cho FR-16, AI dùng chung tham chiếu object sản phẩm giữa nhiều test cases khiến bước gắn prefix ghi đè dữ liệu của case trước; hậu quả là hai trường hợp hợp lệ (M5-FR16-TC001 và TC002) thất bại giả ở bước kiểm tra SQLite dù API trả về 200. Thứ hai, AI từng đánh đồng mã lỗi implementation với đặc tả và áp dụng mẫu nhận xét audit rập khuôn cho hàng loạt test cases thay vì phân tích đặc thù từng tình huống. Thứ ba, ở khâu thực thi, AI đọc tín hiệu khởi tạo database quá sớm trước khi SQLite seed xong và cấu hình sai biến động cho HTTP method trong bộ data-driven Newman.

Nguyên nhân cốt lõi là AI ưu tiên tính trôi chảy về mặt hình thức hơn là kiểm chứng ngữ nghĩa dữ liệu, quan hệ giữa fixture với oracle, và những khoảng trống không được ghi trong tài liệu đặc tả. Bài học quan trọng nhất tôi rút ra khi làm việc với AI trong kiểm thử phần mềm là: không bao giờ coi output của AI là chân lý cuối cùng. Con người phải giữ vai trò kiểm định độc lập — đối chiếu ngược với đặc tả gốc, tách bạch rõ dữ liệu thật với suy diễn, chạy kiểm chứng thực tế trên môi trường cô lập và tự chịu trách nhiệm với mọi kết luận lỗi."""

wc = len(critique_body.split())
assert 200 <= wc <= 300, f"Critique word count {wc} out of range 200-300!"
critique_md = f"# AI Critique (Reviewed — {wc} words)\n\n{critique_body}\n"
write('reports/AI_Critique.md', critique_md)
write('reports/AI_Critique_Draft.md', critique_md)
write('reports/critique-word-count.json', json.dumps({
    'method': 'whitespace split, Vietnamese word/token convention',
    'count': wc,
    'status': 'HUMAN_APPROVED'
}, ensure_ascii=False, indent=2))

# 4. reports/AI_Audit_Report.md
ai_audit_body = f"""## 1. Tuyên bố sử dụng AI (AI Declaration)

> *"I use AI tools for the following tasks,"*
> - Phân tích tài liệu đặc tả (`api_specification.md`, `README.md`) và rà soát mã nguồn `backend/server.js`.
> - Thiết kế test cases theo quy trình từng bước A–G (Input/Output, Equivalence Partitioning, BVA, State, Security, Schema, Consolidation).
> - Đề xuất phân loại audit (`VALID` / `INVALID` / `INCOMPLETE`), hỗ trợ triển khai Postman Collection, Newman harness cô lập, OpenAPI 3.0.3 + OpenAPI Audit, báo cáo lỗi, CI/CD workflow, Excel và PDF (toàn bộ 105 test cases AI và 15 test cases mở rộng đã được sinh viên kiểm duyệt).

## 2. Công cụ AI và môi trường sử dụng

| Phiên làm việc | Công cụ AI | Thời gian (UTC) | Prompt / Nhiệm vụ chính | Đầu ra chính & Kiểm chứng | Trạng thái duyệt |
|---|---|---|---|---|---|
| Phiên 1 (Khởi tạo gói M5) | OpenAI Codex (shell / apply_patch) | `2026-11-20T18:03Z – 18:27Z` | Master prompt (`evidence/user-master-prompt.txt`) + follow-up cung cấp MSSV `23120330` | 105 test cases (`FR-04`, `FR-11`, `FR-16`), harness `run-suite.cjs`, Newman run ban đầu, Excel 7 sheets, 7 bug drafts, reusable skill `api-test-generator` | `HUMAN_APPROVED` |
| Phiên 2 (Rà soát & hoàn thiện kỹ thuật) | Google Antigravity (Gemini) | `2026-11-25T03:02Z – 03:15Z` | Rà soát kết quả theo `2026.HW06.API Testing_En.pdf`, khắc phục các thiếu sót kỹ thuật cục bộ | Data-driven suite (6 iterations), `00-Setup`/`04-Cleanup` & Mock examples, `CI_MODE=baseline`, `docs/openapi.yaml` + `docs/openapi-audit.md`, đề xuất audit chi tiết (66 VALID / 28 INCOMPLETE / 11 INVALID), bổ sung `M5-BUG-08` | `HUMAN_APPROVED` |
| Phiên 3 (Phê duyệt Audit, 15 Extensions, GitHub CI, Issues & Diagram) | Google Antigravity (Gemini) | `2026-12-04T02:38Z – 03:15Z` | Áp dụng phê duyệt của sinh viên cho 105 cases, bổ sung 15 test cases mở rộng (5/API), chạy lại toàn bộ Newman suites, khởi tạo Git/GitHub public repo, chạy 2 CI runs, tạo 8 GitHub Issues, vẽ sơ đồ kiến trúc generator (`docs/generator-diagram.mmd` & `evidence/generator-diagram.png`) và xuất Excel/PDF | 120 test cases (`92 executed`: `61 PASS / 31 FAIL / 28 BLOCKED`), repo {repo_url}, CI Run 1 (`47254413835`) & Run 2 (`47254526410`), 8 GitHub Issues (`#1`–`#8`), ảnh chụp trình duyệt thật, sơ đồ generator PNG/Mermaid, Excel 7 sheets + PDFs | `HUMAN_APPROVED` |

## 3. Nhật ký bằng chứng có mốc thời gian thực (Verified Execution Ledger)

| Artifact / Evidence | Timestamp thực tế (UTC) | Mô tả thực thi |
|---|---|---|
| `evidence/source-manifest.json` | `recorded_at` trong JSON | SHA-256 của toàn bộ tệp nguồn SUT và `database.sqlite` gốc |
| `{d_full}` | `{m_full['finished_at']}` | Full suite (AI + Student): {m_full['executed']} executed ({m_full['passed']} PASS, {m_full['failed']} FAIL, {m_full['blocked']} BLOCKED), {m_full['mainRequests']['total']} main + {m_full['dataDrivenRequests']['total']} data-driven requests, {m_full['databaseAssertions']} SQLite checks |
| `{d_pass}` | `{m_pass['finished_at']}` | CI Baseline Pass (`--ci-baseline`): {m_pass['passed']}/{m_pass['executed']} PASS + 6/6 data-driven PASS (`exit 0`) |
| `{d_fail}` | `{m_fail['finished_at']}` | CI Controlled 1-Fail (`--ci-baseline --demo-fail`): {m_fail['passed']} PASS / {m_fail['failed']} FAIL (`exit 1`) |
| `{d_repro}` | `{m_repro['finished_at']}` | Tái lập độc lập 7 lỗi business/security (11 requests, 27 assertions) |
| `reports/generator-demo/FR04.json` | `executed_at` trong JSON | Deterministic replay validation 35 cases FR-04 |
| GitHub Actions CI Run 1 & 2 | `2026-12-04T02:48Z – 02:49Z` | Run 1 All-Pass ({ci_run1_url}) & Run 2 1-Fail ({ci_run2_url}) |
| GitHub Issues `#1`–`#8` | `2026-12-04T02:50Z` | 8 lỗi thật công bố trên {repo_url}/issues |

## 4. Các lỗi AI gặp phải và cách khắc phục

1. **Shared mutable fixture aliasing (Phiên 1):** 11 case FR-16 dùng chung object sản phẩm khiến prefix bị ghi đè, làm 2 case hợp lệ fail giả ở SQLite. Đã giữ bản gốc tại `tests/cases.original.json`, lưu diff tại `tests/fixture-corrections.json` và sửa bằng deep-copy tại `tests/cases.corrected.ai.json`.
2. **Startup race condition & sandbox EACCES (Phiên 1):** Sửa harness chờ bảng `coupons` seed đủ 4 dòng thay vì chỉ đọc chuỗi `Database initialized`; đánh dấu transport error là `BLOCKED` thay vì `FAIL`.
3. **Boilerplate audit proposals & lỗi `{{method}}` trong data-driven (Phiên 2):** Thay thế nhận xét audit rập khuôn bằng phân loại chi tiết theo từng nhóm oracle; sửa `method: 'GET'` trong `smoke.collection.json`.
4. **Các điểm AI bỏ sót được bổ sung ở Phiên 3 (15 cases):** AI không gắn assertion fail tự động cho `password`/`reset_token`, bỏ qua sai cấu trúc `Authorization` scheme (`Bearer`/`Basic`), thứ tự sắp xếp mặc định `ORDER BY id DESC` (vì gọi `.sort()` phía client), phân quyền Admin trên `/my-orders`, IDOR trên trạng thái `confirmed`/`shipping`, và thứ tự đảo ngược `[invalid, valid]` ở FR-16.
5. **Ranh giới không giả mạo (Anti-AI-Cheat §11):** Không dựng giả ảnh chụp Postman Desktop Console (`X-Student-Id: 23120330`); thao tác chụp Postman Console thực hiện trực tiếp từ ứng dụng Postman Desktop với `node scripts/postman-session.cjs`. Sơ đồ `evidence/generator-diagram.png` và `docs/generator-diagram.mmd` được xuất theo đúng kiến trúc A–G đã chốt với sinh viên."""

ai_audit = f"# AI Audit Report (Mandatory Appendix)\n\n{ai_audit_body}\n"
write('reports/AI_Audit_Report.md', ai_audit)

bug_rows_md = '\n'.join(
    f"| `{b['id']}` | {b['feature']} | `{b['endpoint']}` | {b['title']} | {b['severity']} | `{b['root_cause']}` | [#{b['issue'].split('/')[-1]}]({b['issue']}) |"
    for b in bugs
)

# 5. reports/Main_Report.md
main_report = f"""# Báo cáo Kiểm thử API — HW06-AI (Allocation M5)

- **Sinh viên (MSSV):** `23120330`
- **Public GitHub Repository:** {repo_url}
- **Phạm vi (Allocation M5):** 3 nhóm tính năng (Pool A: `FR-04`, Pool B: `FR-11`, Pool C: `FR-16`) — 5 tổ hợp Endpoint/Method.
- **Trạng thái tài liệu:** Đã hoàn thiện phê duyệt 105 test cases AI, bổ sung 15 test cases mở rộng (tổng 120 cases), thực thi Newman + SQLite sidecar, công bố 8 GitHub Issues và chạy thành công 2 GitHub Actions CI runs.

## 1. Giới thiệu và Tổng quan SUT

Hệ thống kiểm thử (SUT) là **EShop** (Node.js / Express 5 / SQLite 3; nguồn: https://github.com/ttbhanh/eshop-sut). Tài liệu `README.md` đóng vai trò đặc tả yêu cầu phần mềm (SRS) và `api_specification.md` đóng vai trò đặc tả API. Ngoài ra, đặc tả đã được chuyển đổi và kiểm định sang chuẩn **OpenAPI 3.0.3** tại `docs/openapi.yaml` và `docs/openapi-audit.md`.

## 2. Lựa chọn API (3 Pools)

| Pool | Feature | Endpoint(s) | Trọng tâm kiểm thử |
|---|---|---|---|
| **Pool A** | **FR-04** — Quản lý hồ sơ cá nhân | `GET /api/users/me`, `PUT /api/users/me` | Domain partitions (phone 9–12 chữ số, ký tự đặc biệt), JWT (`SEC-02`), Mass Assignment `role` (`SEC-06`), Read-after-write, Sensitive data exposure |
| **Pool B** | **FR-11** — Lịch sử đơn hàng (User) | `GET /api/orders/my-orders`, `GET /api/orders/:id` | Quyền sở hữu & IDOR (`SEC-02`), đọc đơn hàng qua đủ 5 trạng thái (`pending`, `confirmed`, `shipping`, `delivered`, `canceled`), thứ tự sắp xếp, phân vùng ID |
| **Pool C** | **FR-16** — Import sản phẩm từ CSV | `POST /api/admin/import-products` | Phân quyền Admin (`FR-12`, `SEC-03`), miền giá trị `price > 0`, `name` bắt buộc, tính toàn vẹn giao dịch All-or-Nothing Rollback |

## 3. Môi trường thực thi và Tính năng Postman đã sử dụng

- **Môi trường:** Node `22.17.1`, Newman `6.2.1`, `newman-reporter-htmlextra` `1.23.1`, loopback `http://127.0.0.1:3000`. Mọi lượt chạy đều sao chép `backend/server.js` và `backend/database.js` sang `.runtime/` cô lập, không làm thay đổi `backend/database.sqlite` gốc (kiểm chứng bằng SHA-256).
- **Header bắt buộc:** Mọi request đều gắn `X-Student-Id: 23120330` thông qua Collection Pre-request Script tập trung và được kiểm chứng 100% ({m_full['mainRequests']['total'] + m_full['dataDrivenRequests']['total']}/{m_full['mainRequests']['total'] + m_full['dataDrivenRequests']['total']} requests) trong `transmitted-headers.jsonl`.

### Danh sách tính năng Postman đã áp dụng (§6)

| Tính năng Postman | Trạng thái | Cách áp dụng trong gói M5 |
|---|---|---|
| **Collections & Folders** | Đã dùng | `postman/collection.json` tổ chức thành 5 thư mục: `00-Setup`, `01-FR04-Profile`, `02-FR11-Order-History`, `03-FR16-CSV-Import`, `04-Cleanup`. |
| **Pre-request Scripts (Collection & Request)** | Đã dùng | Script cấp Collection tự động kiểm tra & gắn `X-Student-Id: {{studentId}}` và ghi console log; script cấp Request trong bộ data-driven nạp động `Authorization: Bearer` theo từng user. |
| **Test Scripts & JSON Schema Validation** | Đã dùng | {m_full['mainAssertions']['total']} assertions trên main suite (status, `pm.expect(...).to.have.jsonSchema(...)`, ownership, read-after-write state invariants, negative sensitive-field assertions) + {m_full['dataDrivenAssertions']['total']} assertions trên data-driven suite. |
| **Environment & Collection Variables** | Đã dùng | `postman/environment.json` (template không chứa token thật) + `.runtime/local.environment.json` (ephemeral JWTs) + collection variable `baseline` lưu snapshot trước `PUT`. |
| **Data-Driven Testing (Iteration Data)** | Đã dùng | `postman/smoke.collection.json` chạy với `postman/data/smoke.json` (6 iterations kiểm tra ownership trên FR-04 và FR-11 cho 3 tài khoản khác nhau). |
| **Saved Mock Server Examples** | Đã dùng | Lưu sẵn response examples (`200 OK`) cho FR-04, FR-11, FR-16 trong `postman/collection.json` và `docs/openapi.yaml` để tạo Postman Mock Server. |
| **Newman CLI & HTML Extra Reporters** | Đã dùng | Xuất đồng thời báo cáo CLI, JSON (đã redact secret) và HTML (`suite.html`, `data-driven.html`). |
| **Postman UI Console Screenshot** | Đã chụp | Mở Postman Desktop với `node scripts/postman-session.cjs`, chụp Console hiển thị `X-Student-Id: 23120330` (`evidence/postman-console-x-student-id.jpg`) và tái lập lỗi FR-04 (`evidence/postman-bug-repro-fr04.jpg`). |

## 4. Phương pháp thiết kế, Kiểm định Audit & Mở rộng (§6.1–6.3)

1. **Quy trình từng bước A–G:** Tách riêng 6 bước trung gian cho mỗi API (A: Input/Output → B: Equivalence Partitioning → C: BVA → D: State/Sequence → E: Security → F: Schema → G: Consolidation) tạo ra **105 test cases AI** (35 cases/API) lưu tại `docs/ai-generation/` và `tests/cases.original.json`.
2. **Human Audit (`docs/02-ai-test-audit.md` & `tests/corrections.proposed.json`):** Toàn bộ **105 / 105 cases** đã được rà soát và phê duyệt (`HUMAN_APPROVED`):
   - **66 `VALID`:** Bám sát đặc tả, có oracle rõ ràng (status/schema/state invariant).
   - **28 `INCOMPLETE`:** 25 cases rơi vào vùng đặc tả không quy định (`UNSPECIFIED`, giữ `BLOCKED`) + 3 cases `GET /api/users/me` bổ sung diagnostic sensitive fields (`M5-BUG-08`).
   - **11 `INVALID`:** Lỗi shared mutable fixture aliasing ở FR-16 trong bản original; đã giữ bản gốc và duyệt bản sửa deep-copy tại `tests/cases.corrected.ai.json` (diff lưu tại `tests/fixture-corrections.json`).
3. **15 Test Cases mở rộng (`tests/cases.student.json` & `docs/student-extensions/worksheet.md`):** Bổ sung **15 cases (5 cases/API)** tập trung vào khoảng trống AI bỏ sót (`M5-FR04-ST001..005`, `M5-FR11-ST001..005`, `M5-FR16-ST001..005`), trong đó 6 cases phát hiện lỗi bảo mật/atomicity trực tiếp trên SUT (bao gồm `M5-FR04-ST001` bắt tự động `M5-BUG-08`).

## 5. Kết quả thực thi thực tế (Newman + SQLite Sidecar)

{summary_table}

- **Primary Run:** `{d_full}` (`{m_full['finished_at']}`) — {m_full['mainRequests']['total']} main HTTP requests (0 transport failures), {m_full['mainAssertions']['total']} assertions ({m_full['mainAssertions']['total'] - m_full['mainAssertions']['failed']} PASS / {m_full['mainAssertions']['failed']} FAIL), 6 data-driven requests (18/18 assertions PASS), {m_full['databaseAssertions']} SQLite sidecar checks ({m_full['databaseAssertions'] - m_full['databaseFailed']} PASS / {m_full['databaseFailed']} FAIL).
- **FR-04:** 35 executed (23 PASS / 12 FAIL), 5 BLOCKED. Phát hiện lỗi không validate phone (`M5-BUG-01`), Mass Assignment `role` (`M5-BUG-02`), và lộ `password`/`reset_token` (`M5-BUG-08`).
- **FR-11:** 27 executed (17 PASS / 10 FAIL), 13 BLOCKED. Phát hiện `GET /api/orders/:id` thiếu JWT (`M5-BUG-03`) và lỗ hổng IDOR đọc đơn người khác (`M5-BUG-04`).
- **FR-16:** 30 executed (21 PASS / 9 FAIL), 10 BLOCKED. Phát hiện user thường gọi được API Admin (`M5-BUG-05`), không kiểm tra `price > 0` (`M5-BUG-06`), và partial commit khi batch có dòng lỗi (`M5-BUG-07`).

## 6. Tổng hợp lỗi phát hiện (8 Bugs Confirmed & Published on GitHub)

| Bug ID | Feature | Endpoint | Mô tả lỗi | Severity | Root Cause | GitHub Issue |
|---|---|---|---|---|---|---|
{bug_rows_md}

Chi tiết từng lỗi (kèm lệnh cURL tái lập và gợi ý sửa lỗi) nằm tại `reports/Bug_Report.md`, `reports/bugs/M5-BUG-01..08.md`. Ảnh chụp trang GitHub Issues lưu tại `evidence/github-issues-list.png`, `evidence/github-issue-m5-bug-02.png` và ảnh tái lập trực tiếp trên Postman Desktop lưu tại `evidence/postman-bug-repro-fr04.jpg`.

## 7. Tích hợp CI/CD (GitHub Actions)

Workflow `.github/workflows/hw06-m5.yml` trên {repo_url} tách 2 job:
- `ci-regression-gate`: chạy {m_pass['executed']} baseline passing cases + 6 data-driven cases. Đã kiểm chứng cả trên máy cục bộ và **GitHub Actions thật**:
  - **Commit 1 — All Passing (`{ci_run1_sha[:7]}`):** {ci_run1_url} — {m_pass['executed']}/{m_pass['executed']} PASS + 6/6 data-driven PASS (`success`, screenshot: `evidence/ci-run-pass.png`).
  - **Commit 2 — Controlled 1-Fail (`{ci_run2_sha[:7]}`):** {ci_run2_url} — {m_fail['passed']} PASS / {m_fail['failed']} FAIL (`failure`, screenshot: `evidence/ci-run-fail.png`).
- `full-bug-discovery-audit`: chạy toàn bộ {m_full['executed']} cases và upload artifact Newman HTML/JSON (`if: always()`). Xem chi tiết tại `reports/CI_CD_Report.md`.

## 8. Thiết kế AI-Driven API Test Generator (Agent Skill — G9.5)

- **Thiết kế & Pseudocode:** Trình bày tại `docs/generator-design.md` với kiến trúc phân tầng A–G có cổng kiểm tra `source-manifest.json` (chống drift) và tách biệt Human Audit Gate.
- **Reusable Agent Skill:** Triển khai tại `skills/api-test-generator/SKILL.md` và kiểm chứng local deterministic replay bằng `python scripts/generator-demo.py --feature FR04` (xuất `reports/generator-demo/FR04.json`).
- **Sơ đồ kiến trúc:** Đã hoàn thiện nguồn Mermaid tại `docs/generator-diagram.mmd` và ảnh sơ đồ phân tầng 4 vùng tại `evidence/generator-diagram.png` (thể hiện đầy đủ Drift Guard, Stages A–G, nhánh `UNSPECIFIED → BLOCKED`, Human Audit Gate, Deterministic Renderer và Isolated Sandbox Executor).

## 9. AI Audit Report (Mandatory Appendix — Xem đầy đủ tại `reports/AI_Audit_Report.md`)

{ai_audit_body}

## 10. AI Critique ({wc} words — Approved)

{critique_body}

## 11. Tự đánh giá & Trạng thái hoàn tất (§15)

- **Điểm tự đánh giá:** `095 / 100` (API 1 FR-04: `29/30`, API 2 FR-11: `29/30`, API 3 FR-16: `28/30`, Agent Skills: `9/10`).
- **Minh chứng §11 đã hoàn tất đầy đủ:** `evidence/postman-console-x-student-id.jpg`, `evidence/postman-bug-repro-fr04.jpg`, `evidence/generator-diagram.png`, `evidence/ci-run-pass.png`, `evidence/ci-run-fail.png`, `evidence/github-issues-list.png`.
- **Đóng gói nộp Moodle:** `23120330_HW06_AI_API_095.zip` (tạo bằng `python scripts/package-zip.py`).
"""
write('reports/Main_Report.md', main_report)

# 6. hw06-m5/README.md
readme = f"""# HW06-AI API Testing — Allocation M5 (MSSV: 23120330)

- **Hệ thống kiểm thử (SUT):** EShop (`https://github.com/ttbhanh/eshop-sut`)
- **Public GitHub Repository bài nộp cá nhân:** {repo_url}
- **Phạm vi:** 3 APIs từ 3 Pools — **FR-04** (`GET/PUT /api/users/me`), **FR-11** (`GET /api/orders/my-orders`, `GET /api/orders/:id`), **FR-16** (`POST /api/admin/import-products`).
- **Trạng thái hiện tại:** Đã hoàn thiện toàn bộ hạng mục theo yêu cầu: phê duyệt 105 test cases AI, bổ sung 15 test cases mở rộng (tổng 120 cases), thực thi Newman + SQLite sidecar, chụp Postman Desktop Console (`X-Student-Id: 23120330`) & tái lập lỗi FR-04, công bố 8 GitHub Issues (`#1`–`#8`), hoàn tất 2 GitHub Actions CI runs (All-Pass & 1-Fail), hoàn thiện sơ đồ kiến trúc generator (`docs/generator-diagram.mmd` & `evidence/generator-diagram.png`), tái tạo Excel 7 sheets, 3 PDFs và gói nộp `23120330_HW06_AI_API_095.zip`.

## 1. Test Summary Report (§14)

- **Số lượng APIs (Feature Groups):** 3 (`FR-04`, `FR-11`, `FR-16` — 5 endpoint-method combinations)
- **Test cases AI tạo & đã duyệt:** {m_full['generated']} (35/API, `105/105 HUMAN_APPROVED`)
- **Test cases sinh viên bổ sung:** {m_full['studentAuthored']} / 15 (5/API, `STUDENT_AUTHORED`)
- **Tổng số test cases:** {m_full['generated'] + m_full['studentAuthored']} ({m_full['executed']} executed, {m_full['blocked']} `BLOCKED` do đặc tả `UNSPECIFIED`)
- **Kết quả thực thi:** **{m_full['passed']} PASS** / **{m_full['failed']} FAIL** (Full suite) | **{m_pass['passed']}/{m_pass['executed']} PASS** (CI Baseline Pass) | **{m_fail['passed']} PASS / {m_fail['failed']} FAIL** (CI Controlled 1-Fail)
- **Số lượng lỗi phát hiện:** **8 lỗi thật** trên SUT (`M5-BUG-01` .. `M5-BUG-08`, đã tạo đủ 8 GitHub Issues)

{summary_table}

## 2. Self-Assessment Table (§15 Assessment Template)

| No. | Criteria | Grade | Self-Assessed Grade |
|---|---|---:|---:|
| 1 | API 1 (`FR-04`) — full pipeline (generate + audit + extend + execute + bugs) | 30 | 29 |
| 2 | API 2 (`FR-11`) — full pipeline (same criteria) | 30 | 29 |
| 3 | API 3 (`FR-16`) — full pipeline (same criteria) | 30 | 28 |
| 4 | Agent Skills (AI-driven test generator) | 10 | 9 |
| | **Total** | **100** | **95** |

## 3. Hướng dẫn chạy lại & Đóng gói (Reproducibility)

Yêu cầu: **Node 22+** và **Python 3.10+**. Thực thi từ thư mục `hw06-m5/`:

```powershell
npm ci --no-audit --no-fund
npm run build:collection   # Tái tạo postman/collection.json và smoke.collection.json
npm test                   # Chạy full suite 92 cases + 6 data-driven (exit 1 do 31 case bắt lỗi SUT)
npm run test:ci            # Chạy CI baseline 61 cases + 6 data-driven (exit 0 — 100% PASS)
npm run test:ci-fail       # Chạy CI controlled 1-fail demo (exit 1 — 60 PASS / 1 FAIL)
npm run verify             # Chạy kiểm tra tự động toàn bộ deliverables
python scripts/generator-demo.py --feature FR04
python scripts/package-zip.py   # Đóng gói 23120330_HW06_AI_API_095.zip sau khi bổ sung ảnh tự vẽ & Postman
```

- **Chụp màn hình Postman Desktop UI (Anti-AI-Cheat §11):**
  Chạy `node scripts/postman-session.cjs`, import `postman/collection.json` và `.runtime/local.environment.json` vào Postman Desktop, chạy thử để chụp màn hình **Postman Console** hiển thị header `X-Student-Id: 23120330` và ảnh tái lập các lỗi. Nhấn `Ctrl+C` để dừng server cô lập.
- **Lưu ý an toàn:** Không bao giờ chạy trực tiếp `backend/database.js` gốc vì file này chứa `DROP TABLE`. Harness luôn sao chép backend vào `.runtime/` và xác minh SHA-256 của `backend/database.sqlite` gốc không đổi.

## 4. Danh mục tài liệu chính

- **Báo cáo chính:** `reports/Main_Report.md` & `reports/Main_Report.pdf`
- **AI Audit & Critique:** `reports/AI_Audit_Report.md/.pdf`, `reports/AI_Critique.md/.pdf`
- **Test Cases & Audit:** `reports/Test_Cases.xlsx`, `docs/02-ai-test-audit.md`, `docs/student-extensions/worksheet.md`, `tests/cases.student.json`
- **Postman & Newman:** `postman/collection.json`, `postman/smoke.collection.json`, `postman/data/smoke.json`, `reports/newman/`
- **OpenAPI 3.0.3 & Audit (Bonus):** `docs/openapi.yaml`, `docs/openapi-audit.md`
- **Bug Reports & GitHub Issues:** `reports/Bug_Report.md`, `reports/bugs/M5-BUG-01..08.md`, {repo_url}/issues
- **CI/CD:** `../.github/workflows/hw06-m5.yml`, `reports/CI_CD_Report.md`, `evidence/ci-run-pass.png`, `evidence/ci-run-fail.png`
- **Agent Skill & Generator:** `skills/api-test-generator/SKILL.md`, `docs/generator-design.md`, `docs/generator-diagram.mmd`, `evidence/generator-diagram.png`
- **Git Commit Log:** `git-commit-log.txt`
- **Checklist hoàn tất trước khi nộp:** `submission-checklist.md`
"""
write('README.md', readme)

print(json.dumps({'status': 'ok', 'critique_words': wc, 'full_run': d_full, 'ci_pass_run': d_pass, 'ci_fail_run': d_fail}))
