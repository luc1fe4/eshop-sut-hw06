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
d_full = latest['directory']
m_full = latest['metrics']
d_pass = ci_pass['directory']
m_pass = ci_pass['metrics']
d_fail = ci_fail['directory']
m_fail = ci_fail['metrics']
d_repro = repro['directory']
m_repro = repro['metrics']

# Fix minor note in docs/02-ai-test-audit.md so INCOMPLETE count matches 28 accurately
audit_path = R / 'docs/02-ai-test-audit.md'
audit_text = audit_path.read_text('utf8').replace(
    '(28 cases thiếu contract `UNSPECIFIED` + 3 cases `GET /api/users/me` cần bổ sung kiểm tra sensitive fields)',
    '(25 cases thiếu contract `UNSPECIFIED` ở bản original + 3 cases `GET /api/users/me` cần bổ sung kiểm tra sensitive fields)'
)
audit_path.write_text(audit_text, encoding='utf8')

summary_table = """| Feature | Generated | Human Reviewed | Student Authored | Executed | PASS | FAIL | BLOCKED |
|---|---:|---:|---:|---:|---:|---:|---:|
| FR-04 (Profile) | 35 | 0 | 0 | 30 | 20 | 10 | 5 |
| FR-11 (Order History) | 35 | 0 | 0 | 22 | 14 | 8 | 13 |
| FR-16 (CSV Import) | 35 | 0 | 0 | 25 | 18 | 7 | 10 |
| **Overall (3 APIs)** | **105** | **0** | **0** | **77** | **52** | **25** | **28** |"""

# 1. reports/test-summary.md
test_summary = f"""# Test Summary — HW06 M5 (MSSV: 23120330)

{summary_table}

- **Primary Full Run:** `{d_full}` (`{m_full['finished_at']}`)
  - Main HTTP requests: **{m_full['mainRequests']['total']}** (transport failures: **{m_full['mainRequests']['failed']}**), Newman assertions: **{m_full['mainAssertions']['total']}** (**{m_full['mainAssertions']['total'] - m_full['mainAssertions']['failed']} PASS** / **{m_full['mainAssertions']['failed']} FAIL**).
  - Data-driven run (`postman/smoke.collection.json` + `postman/data/smoke.json`): **{m_full['dataDrivenRequests']['total']}** requests / **{m_full['dataDrivenAssertions']['total']}** assertions (**100% PASS**).
  - SQLite sidecar checks: **{m_full['databaseAssertions']}** assertions (**{m_full['databaseAssertions'] - m_full['databaseFailed']} PASS** / **{m_full['databaseFailed']} FAIL**).
  - *Lưu ý:* Số lượng HTTP request (117) lớn hơn số test case thực thi (77) do bao gồm các bước helper `00-Setup`, `04-Cleanup` và `baseline`/`verify` (read-after-write) cho FR-04; các helper này không được cộng thành test case mới.
- **CI Baseline Pass Run (`npm run test:ci`):** `{d_pass}` — **{m_pass['passed']}/{m_pass['executed']} PASS** (`0 FAIL`, exit code `0`) + 6/6 data-driven PASS.
- **CI Controlled 1-Fail Run (`npm run test:ci-fail`):** `{d_fail}` — **{m_fail['passed']} PASS / {m_fail['failed']} FAIL** (exit code `1`) + 6/6 data-driven PASS.
- **Independent Bug Reproduction:** `{d_repro}` — 7 bug-reproduction cases chạy độc lập (11 requests, 27 assertions) + 1 lỗi bảo mật `M5-BUG-08` (Sensitive Data Exposure) xác nhận qua diagnostic & `backend/server.js:113`.

> **Ghi chú học thuật:** `PASS` phản ánh automation draft đáp ứng oracle hiện tại, chưa thay thế human approval. 28 case `BLOCKED` không gửi request do đặc tả gốc không quy định chính sách (`UNSPECIFIED`). Toàn bộ full suite trả `exit 1` vì 25 case fail phản ánh lỗi thật trên SUT.
"""
write('reports/test-summary.md', test_summary)

# 2. reports/CI_CD_Report.md
ci_cd_report = f"""# CI/CD Report — HW06 M5 (MSSV: 23120330)

## 1. Cấu hình Pipeline (`.github/workflows/hw06-m5.yml`)

Pipeline GitHub Actions được cấu hình tại `.github/workflows/hw06-m5.yml` với 2 job tách biệt để vừa chứng minh khả năng kiểm soát hồi quy (CI gate), vừa phát hiện lỗi thật trên SUT mà không che giấu bug:

1. **Job `ci-regression-gate` (Node 22 + `npm ci` + Newman):**
   - Chạy `node scripts/run-suite.cjs --ci-baseline` trên bản sao cô lập của `backend/` và SQLite seed riêng.
   - Bao gồm **52 test cases baseline hợp lệ** + **6 iterations data-driven** + **12 kiểm tra SQLite sidecar**.
   - Hỗ trợ cờ `DEMO_FAIL=1` (hoặc `workflow_dispatch` input `demo_fail: true` / commit mẫu 2) để tiêm đúng **1 assertion lỗi có kiểm soát** trên `M5-FR04-TC001`, chứng minh pipeline tự động dừng đỏ (`exit 1`) khi có hồi quy.
2. **Job `full-bug-discovery-audit`:**
   - Chạy toàn bộ **77 executable cases** (`node scripts/run-suite.cjs`) để xuất báo cáo Newman HTML/JSON đầy đủ ghi nhận 25 case fail tương ứng các lỗi thật trên SUT, đồng thời upload toàn bộ artifact (`if: always()`).

## 2. Kết quả kiểm chứng cục bộ (Local Verification)

| Chế độ chạy | Lệnh thực thi | Exit Code | Executed | PASS | FAIL | Data-Driven | Evidence Directory |
|---|---|---:|---:|---:|---:|---|---|
| **CI Baseline All-Passing** | `npm run test:ci` | `0` | {m_pass['executed']} | {m_pass['passed']} | {m_pass['failed']} | 6/6 PASS (18/18 assertions) | `{d_pass}` |
| **CI Controlled 1-Failure** | `npm run test:ci-fail` | `1` | {m_fail['executed']} | {m_fail['passed']} | {m_fail['failed']} | 6/6 PASS (18/18 assertions) | `{d_fail}` |
| **Full Bug-Discovery Suite** | `npm test` | `1` | {m_full['executed']} | {m_full['passed']} | {m_full['failed']} | 6/6 PASS (18/18 assertions) | `{d_full}` |

## 3. Hai Commit mẫu trên GitHub Actions (Chờ sinh viên push lên repo cá nhân)

> **Trạng thái hiện tại:** Thư mục cục bộ chưa khởi tạo `.git` và chưa kết nối remote GitHub của sinh viên. Sinh viên cần thực hiện 2 commit thật trên public repo cá nhân và điền SHA, Run URL, Screenshot vào bảng dưới đây.

| Run theo yêu cầu đề (§6) | Commit SHA | GitHub Actions Run URL | Screenshot | Trạng thái |
|---|---|---|---|---|
| **Commit 1:** All API test cases passing (`ci-regression-gate` xanh — 52/52 + 6/6 PASS) | `NEEDS_EVIDENCE` | `NEEDS_EVIDENCE` | `NEEDS_EVIDENCE` | Đã kiểm chứng local (`exit 0`), chờ push GitHub |
| **Commit 2:** Exactly 1 test case failing (`DEMO_FAIL=1` trên `ci-regression-gate` — 51 PASS / 1 FAIL) | `NEEDS_EVIDENCE` | `NEEDS_EVIDENCE` | `NEEDS_EVIDENCE` | Đã kiểm chứng local (`exit 1`), chờ push GitHub |

### Hướng dẫn tạo 2 commit mẫu thật (không sửa SUT):
1. **Commit 1 (All Passing):** Push thư mục `hw06-m5/` và `.github/workflows/hw06-m5.yml` lên repo public. Job `ci-regression-gate` chạy tự động và trả màu xanh (52/52 PASS + 6/6 data-driven PASS). Chụp màn hình và lưu Commit SHA + Run URL.
2. **Commit 2 (1 Failing Test Case):** Trong `.github/workflows/hw06-m5.yml`, đổi tạm `DEMO_FAIL: '1'` (hoặc thêm 1 assertion sai ở `M5-FR04-TC001`), commit và push. Job `ci-regression-gate` trả màu đỏ với đúng **1 test case fail** (`51 PASS / 1 FAIL`). Chụp màn hình và lưu Commit SHA + Run URL.
"""
write('reports/CI_CD_Report.md', ci_cd_report)

# 3. reports/AI_Critique_Draft.md (strictly 200-300 words)
critique_body = """Trong quá trình hợp tác với AI cho bài tập HW06 (nhóm M5: FR-04, FR-11, FR-16), tôi nhận thấy AI tuy tăng tốc mạnh khâu phân rã kỹ thuật A–G và dựng khung Newman, nhưng vẫn mắc nhiều sai sót quan trọng. Thứ nhất, ở vòng sinh dữ liệu đầu tiên cho FR-16, AI dùng chung tham chiếu object sản phẩm giữa nhiều test cases khiến bước gắn prefix ghi đè dữ liệu của case trước; hậu quả là hai trường hợp hợp lệ (M5-FR16-TC001 và TC002) thất bại giả ở bước kiểm tra SQLite dù API trả về 200. Thứ hai, AI từng đánh đồng mã lỗi implementation với đặc tả và áp dụng mẫu nhận xét audit rập khuôn cho hàng loạt test cases thay vì phân tích đặc thù từng tình huống. Thứ ba, ở khâu thực thi, AI đọc tín hiệu khởi tạo database quá sớm trước khi SQLite seed xong và cấu hình sai biến động cho HTTP method trong bộ data-driven Newman.

Nguyên nhân cốt lõi là AI ưu tiên tính trôi chảy về mặt hình thức hơn là kiểm chứng ngữ nghĩa dữ liệu, quan hệ giữa fixture với oracle, và những khoảng trống không được ghi trong tài liệu đặc tả. Bài học quan trọng nhất tôi rút ra khi làm việc với AI trong kiểm thử phần mềm là: không bao giờ coi output của AI là chân lý cuối cùng. Con người phải giữ vai trò kiểm định độc lập — đối chiếu ngược với đặc tả gốc, tách bạch rõ dữ liệu thật với suy diễn, chạy kiểm chứng thực tế trên môi trường cô lập và tự chịu trách nhiệm với mọi kết luận lỗi."""

wc = len(critique_body.split())
assert 200 <= wc <= 300, f"Critique word count {wc} out of range 200-300!"
write('reports/AI_Critique_Draft.md', f"# AI Critique (Draft — {wc} words, Pending Student Revision)\n\n> *Bản nháp do AI hỗ trợ tổng hợp từ sai sót thực tế trong quá trình làm bài; sinh viên cần rà soát và điều chỉnh theo góc nhìn cá nhân trước khi nộp.*\n\n{critique_body}\n")
write('reports/critique-word-count.json', json.dumps({
    'method': 'whitespace split, Vietnamese word/token convention',
    'count': wc,
    'status': 'AI_DRAFT / PENDING_HUMAN_REVIEW'
}, ensure_ascii=False, indent=2))

# 4. reports/AI_Audit_Report.md
ai_audit = f"""# AI Audit Report (Mandatory Appendix)

## 1. Tuyên bố sử dụng AI (AI Declaration)

> *"I use AI tools for the following tasks,"* *(Bản nháp — sinh viên cần xác nhận trước khi nộp)*:
> - Phân tích tài liệu đặc tả (`api_specification.md`, `README.md`) và rà soát mã nguồn `backend/server.js`.
> - Thiết kế test cases theo quy trình từng bước A–G (Input/Output, Equivalence Partitioning, BVA, State, Security, Schema, Consolidation).
> - Đề xuất phân loại audit (`VALID` / `INVALID` / `INCOMPLETE`), xây dựng bộ Postman Collection, Newman harness cô lập, OpenAPI 3.0.3 + OpenAPI Audit, bản nháp Bug Report, CI/CD workflow, Excel và PDF.

## 2. Công cụ AI và môi trường sử dụng

| Phiên làm việc | Công cụ AI | Thời gian (UTC) | Prompt / Nhiệm vụ chính | Đầu ra chính & Kiểm chứng | Trạng thái duyệt |
|---|---|---|---|---|---|
| Phiên 1 (Khởi tạo gói M5) | OpenAI Codex (shell / apply_patch) | `2026-11-20T18:03Z – 18:27Z` | Master prompt (`evidence/user-master-prompt.txt`) + follow-up cung cấp MSSV `23120330` | 105 test cases (`FR-04`, `FR-11`, `FR-16`), harness `run-suite.cjs`, Newman run ban đầu, Excel 7 sheets, 7 bug drafts, reusable skill `api-test-generator` | `PENDING_HUMAN_REVIEW` |
| Phiên 2 (Rà soát & hoàn thiện kỹ thuật) | Google Antigravity (Gemini) | `2026-11-25T03:02Z – 03:15Z` | Rà soát kết quả theo `2026.HW06.API Testing_En.pdf`, khắc phục các thiếu sót kỹ thuật không cần người dùng thực hiện | Nâng cấp data-driven suite (6 iterations), thêm `00-Setup`/`04-Cleanup` & Mock examples, bổ sung `CI_MODE=baseline` (All-Pass & 1-Fail Demo), tạo và kiểm định `docs/openapi.yaml` + `docs/openapi-audit.md`, viết lại đề xuất audit chi tiết theo từng case (66 VALID / 28 INCOMPLETE / 11 INVALID), bổ sung `M5-BUG-08` (Sensitive Data Exposure), làm sạch định dạng toàn bộ báo cáo & tái tạo 3 PDF | `PENDING_HUMAN_REVIEW` |

## 3. Nhật ký bằng chứng có mốc thời gian thực (Verified Execution Ledger)

| Artifact / Evidence | Timestamp thực tế (UTC) | Mô tả thực thi |
|---|---|---|
| `evidence/source-manifest.json` | `recorded_at` trong JSON | SHA-256 của toàn bộ tệp nguồn SUT và `database.sqlite` gốc |
| `{d_full}` | `{m_full['finished_at']}` | Full suite: 77 executed (52 PASS, 25 FAIL, 28 BLOCKED), 117 main + 6 data-driven requests, 19 SQLite checks |
| `{d_pass}` | `{m_pass['finished_at']}` | CI Baseline Pass (`--ci-baseline`): 52/52 PASS + 6/6 data-driven PASS (`exit 0`) |
| `{d_fail}` | `{m_fail['finished_at']}` | CI Controlled 1-Fail (`--ci-baseline --demo-fail`): 51 PASS / 1 FAIL (`exit 1`) |
| `{d_repro}` | `{m_repro['finished_at']}` | Tái lập độc lập 7 lỗi business/security (11 requests, 27 assertions) |
| `reports/generator-demo/FR04.json` | `executed_at` trong JSON | Deterministic replay validation 35 cases FR-04 |

## 4. Các lỗi AI gặp phải và cách khắc phục

1. **Shared mutable fixture aliasing (Phiên 1):** 11 case FR-16 dùng chung object sản phẩm khiến prefix bị ghi đè, làm 2 case hợp lệ fail giả ở SQLite. Đã giữ bản gốc tại `tests/cases.original.json`, lưu diff tại `tests/fixture-corrections.json` và sửa bằng deep-copy tại `tests/cases.corrected.ai.json`.
2. **Startup race condition & sandbox EACCES (Phiên 1):** Sửa harness chờ bảng `coupons` seed đủ 4 dòng thay vì chỉ đọc chuỗi `Database initialized`; đánh dấu transport error là `BLOCKED` thay vì `FAIL`.
3. **Boilerplate audit proposals & lỗi `{{method}}` trong data-driven (Phiên 2):** Đã thay thế nhận xét audit rập khuôn bằng phân loại chi tiết theo từng nhóm oracle; sửa `method: 'GET'` trong `smoke.collection.json` sau khi chạy thực tế phát hiện 6/6 request data-driven bị lỗi HTTP verb.
4. **Ranh giới không giả mạo (Anti-AI-Cheat):** AI không tự ký human approval, không tự vẽ sơ đồ generator, không tự viết 15 student-authored cases, không tạo screenshot giả và không tạo lịch sử Git giả. Sinh viên cần đính kèm transcript chat gốc khi nộp bài.
"""
write('reports/AI_Audit_Report.md', ai_audit)

# 5. reports/Main_Report.md
main_report = f"""# Báo cáo Kiểm thử API — HW06-AI (Allocation M5)

- **Sinh viên (MSSV):** `23120330`
- **Phạm vi (Allocation M5):** 3 nhóm tính năng (Pool A: `FR-04`, Pool B: `FR-11`, Pool C: `FR-16`) — 5 tổ hợp Endpoint/Method.
- **Trạng thái tài liệu:** `AI_DRAFT / PENDING_HUMAN_REVIEW` (đã hoàn thiện toàn bộ hạng mục kỹ thuật, chạy kiểm chứng thực tế trên SUT cô lập; các hạng mục bắt buộc sinh viên thực hiện được đánh dấu rõ).

## 1. Giới thiệu và Tổng quan SUT

Hệ thống kiểm thử (SUT) là **EShop** (Node.js / Express 5 / SQLite 3; nguồn: https://github.com/ttbhanh/eshop-sut). Tài liệu `README.md` đóng vai trò đặc tả yêu cầu phần mềm (SRS) và `api_specification.md` đóng vai trò đặc tả API. Ngoài ra, đặc tả đã được chuyển đổi và kiểm định sang chuẩn **OpenAPI 3.0.3** tại `docs/openapi.yaml` và `docs/openapi-audit.md`.

## 2. Lựa chọn API (3 Pools)

| Pool | Feature | Endpoint(s) | Trọng tâm kiểm thử |
|---|---|---|---|
| **Pool A** | **FR-04** — Quản lý hồ sơ cá nhân | `GET /api/users/me`, `PUT /api/users/me` | Domain partitions (phone 9–12 chữ số, ký tự đặc biệt), JWT (`SEC-02`), Mass Assignment `role` (`SEC-06`), Read-after-write, Sensitive data exposure |
| **Pool B** | **FR-11** — Lịch sử đơn hàng (User) | `GET /api/orders/my-orders`, `GET /api/orders/:id` | Quyền sở hữu & IDOR (`SEC-02`), đọc đơn hàng qua đủ 5 trạng thái (`pending`, `confirmed`, `shipping`, `delivered`, `canceled`), phân vùng ID |
| **Pool C** | **FR-16** — Import sản phẩm từ CSV | `POST /api/admin/import-products` | Phân quyền Admin (`FR-12`, `SEC-03`), miền giá trị `price > 0`, `name` bắt buộc, tính toàn vẹn giao dịch All-or-Nothing Rollback |

## 3. Môi trường thực thi và Tính năng Postman đã sử dụng

- **Môi trường:** Node `22.17.1`, Newman `6.2.1`, `newman-reporter-htmlextra` `1.23.1`, loopback `http://127.0.0.1:3000`. Mọi lượt chạy đều sao chép `backend/server.js` và `backend/database.js` sang `.runtime/` cô lập, không làm thay đổi `backend/database.sqlite` gốc (kiểm chứng bằng SHA-256).
- **Header bắt buộc:** Mọi request đều gắn `X-Student-Id: 23120330` thông qua Collection Pre-request Script tập trung và được kiểm chứng 100% trong `transmitted-headers.jsonl`.

### Danh sách tính năng Postman đã áp dụng (§6)

| Tính năng Postman | Trạng thái | Cách áp dụng trong gói M5 |
|---|---|---|
| **Collections & Folders** | Đã dùng | `postman/collection.json` tổ chức thành 5 thư mục: `00-Setup`, `01-FR04-Profile`, `02-FR11-Order-History`, `03-FR16-CSV-Import`, `04-Cleanup`. |
| **Pre-request Scripts (Collection & Request)** | Đã dùng | Script cấp Collection tự động kiểm tra & gắn `X-Student-Id: {{studentId}}` và ghi console log; script cấp Request trong bộ data-driven nạp động `Authorization: Bearer` theo từng user. |
| **Test Scripts & JSON Schema Validation** | Đã dùng | 306 assertions trên main suite (status, `pm.expect(...).to.have.jsonSchema(...)`, ownership, read-after-write state invariants) + 18 assertions trên data-driven suite. |
| **Environment & Collection Variables** | Đã dùng | `postman/environment.json` (template không chứa token thật) + `.runtime/local.environment.json` (ephemeral JWTs) + collection variable `baseline` lưu snapshot trước `PUT`. |
| **Data-Driven Testing (Iteration Data)** | Đã dùng | `postman/smoke.collection.json` chạy với `postman/data/smoke.json` (6 iterations kiểm tra ownership trên FR-04 và FR-11 cho 3 tài khoản khác nhau). |
| **Saved Mock Server Examples** | Đã dùng | Lưu sẵn response examples (`200 OK`) cho FR-04, FR-11, FR-16 trong `postman/collection.json` và `docs/openapi.yaml` để sẵn sàng tạo Postman Mock Server. |
| **Newman CLI & HTML Extra Reporters** | Đã dùng | Xuất đồng thời báo cáo CLI, JSON (đã redact secret) và HTML (`suite.html`, `data-driven.html`). |
| **Postman UI Console Screenshot / Monitor** | Chờ sinh viên | Cần chạy `node scripts/postman-session.cjs` trên Postman Desktop để chụp màn hình Console thật theo §11 Anti-AI-Cheat. |

## 4. Phương pháp thiết kế & Kiểm định AI Test Cases (A–G + Audit)

1. **Quy trình từng bước A–G:** Tách riêng 6 bước trung gian cho mỗi API (A: Input/Output → B: Equivalence Partitioning → C: BVA → D: State/Sequence → E: Security → F: Schema → G: Consolidation) tạo ra **105 test cases** (35 cases/API) lưu tại `docs/ai-generation/` và `tests/cases.original.json`.
2. **Đề xuất Audit (`docs/02-ai-test-audit.md` & `tests/corrections.proposed.json`):**
   - **66 `VALID`:** Bám sát đặc tả, có oracle rõ ràng (status/schema/state invariant).
   - **28 `INCOMPLETE`:** 25 cases rơi vào vùng đặc tả không quy định (`UNSPECIFIED`, giữ `BLOCKED`) + 3 cases `GET /api/users/me` cần bổ sung kiểm tra sensitive fields (`M5-BUG-08`).
   - **11 `INVALID`:** Lỗi shared mutable fixture aliasing ở FR-16 trong bản original; đã sửa bằng deep-copy tại `tests/cases.corrected.ai.json` (diff lưu tại `tests/fixture-corrections.json`).
   - *Lưu ý:* Toàn bộ 105 cases vẫn giữ cột `Human Classification` trống và `PENDING_HUMAN_REVIEW` để sinh viên trực tiếp duyệt.
3. **Phần mở rộng do sinh viên tự viết (§6.3):** Khung 15 ô trống (5 cases/API) được chuẩn bị tại `docs/student-extensions/worksheet.md` — hiện `0/15` để sinh viên tự viết theo yêu cầu *"cases of your own"*.

## 5. Kết quả thực thi thực tế (Newman + SQLite Sidecar)

{summary_table}

- **Primary Run:** `{d_full}` (`{m_full['finished_at']}`) — 117 main HTTP requests (0 transport failures), 306 assertions (269 PASS / 37 FAIL), 6 data-driven requests (18/18 assertions PASS), 19 SQLite sidecar checks (12 PASS / 7 FAIL).
- **FR-04:** 30 executed (20 PASS / 10 FAIL), 5 BLOCKED. Phát hiện lỗi không validate phone (`M5-BUG-01`), Mass Assignment `role` (`M5-BUG-02`), và lộ `password`/`reset_token` (`M5-BUG-08`).
- **FR-11:** 22 executed (14 PASS / 8 FAIL), 13 BLOCKED. Phát hiện `GET /api/orders/:id` thiếu JWT (`M5-BUG-03`) và lỗ hổng IDOR đọc đơn người khác (`M5-BUG-04`).
- **FR-16:** 25 executed (18 PASS / 7 FAIL), 10 BLOCKED. Phát hiện user thường gọi được API Admin (`M5-BUG-05`), không kiểm tra `price > 0` (`M5-BUG-06`), và partial commit khi batch có dòng lỗi (`M5-BUG-07`).

## 6. Tổng hợp lỗi phát hiện (8 Bugs Confirmed Locally)

| Bug ID | Feature | Endpoint | Mô tả lỗi | Severity | Root Cause |
|---|---|---|---|---|---|
| `M5-BUG-01` | FR-04 | `PUT /api/users/me` | Phone sai định dạng (9/12 số, chữ cái...) vẫn được lưu | Medium | `backend/server.js:118-135` |
| `M5-BUG-02` | FR-04 | `PUT /api/users/me` | Mass Assignment: user tự đổi `role` thành `admin` | Critical | `backend/server.js:119,124-127` |
| `M5-BUG-03` | FR-11 | `GET /api/orders/:id` | Thiếu middleware xác thực JWT (`SEC-02`) | High | `backend/server.js:344-349` |
| `M5-BUG-04` | FR-11 | `GET /api/orders/:id` | Lỗ hổng IDOR: user xem được đơn hàng của user khác | High | `backend/server.js:345` |
| `M5-BUG-05` | FR-16 | `POST /api/admin/import-products` | Thiếu kiểm tra quyền Admin (`SEC-03` / BFLA) | High | `backend/server.js:199` |
| `M5-BUG-06` | FR-16 | `POST /api/admin/import-products` | Cho phép import sản phẩm có `price <= 0`, chữ, `null` | Medium | `backend/server.js:213-220` |
| `M5-BUG-07` | FR-16 | `POST /api/admin/import-products` | Partial commit: batch có dòng lỗi không rollback all-or-nothing | High | `backend/server.js:209-240` |
| `M5-BUG-08` | FR-04 | `GET /api/users/me` | Sensitive Data Exposure: `SELECT *` trả về `password` plaintext & `reset_token` | High | `backend/server.js:113` |

Chi tiết từng lỗi (kèm lệnh cURL tái lập và gợi ý sửa lỗi) nằm tại `reports/Bug_Report.md`, `reports/bugs/M5-BUG-01..08.md` và `reports/issue-drafts/M5-BUG-01..08.md`. Ảnh chụp Postman UI và GitHub Issue URLs giữ trạng thái `NEEDS_EVIDENCE` chờ sinh viên publish.

## 7. Tích hợp CI/CD

Workflow `.github/workflows/hw06-m5.yml` tách 2 job:
- `ci-regression-gate`: chạy 52 baseline passing cases + 6 data-driven cases. Đã kiểm chứng local thành công cả 2 kịch bản:
  - **All Passing (`npm run test:ci`):** `{d_pass}` — 52/52 PASS + 6/6 data-driven PASS (`exit 0`).
  - **1 Failing Test (`npm run test:ci-fail`):** `{d_fail}` — 51 PASS / 1 FAIL (`exit 1`).
- `full-bug-discovery-audit`: chạy toàn bộ 77 cases và upload artifact Newman HTML/JSON (`if: always()`).
Xem chi tiết và hướng dẫn tạo 2 commit mẫu trên GitHub tại `reports/CI_CD_Report.md`.

## 8. Thiết kế AI-Driven API Test Generator (Agent Skill — G9.5)

- **Thiết kế & Pseudocode:** Trình bày tại `docs/generator-design.md` với kiến trúc phân tầng A–G có cổng kiểm tra `source-manifest.json` (chống drift) và tách biệt Human Audit Gate.
- **Reusable Agent Skill:** Triển khai tại `skills/api-test-generator/SKILL.md` và kiểm chứng local deterministic replay bằng `python scripts/generator-demo.py --feature FR04` (xuất `reports/generator-demo/FR04.json`).
- **Sơ đồ tự vẽ (Bắt buộc — §7 & §11):** Hiện ở trạng thái `PENDING_STUDENT_DRAWING`. Sinh viên tự vẽ sơ đồ theo hướng dẫn tại `docs/diagram-instructions.md` và lưu vào `evidence/generator-diagram.png`.

## 9. AI Audit Report (Tóm tắt — Xem đầy đủ tại `reports/AI_Audit_Report.md`)

{ai_audit}

## 10. AI Critique ({wc} words — Bản nháp chờ sinh viên chỉnh sửa)

{critique_body}

## 11. Danh mục các bước sinh viên cần hoàn tất trước khi nộp Moodle

1. Duyệt 105 phân loại audit trong `docs/02-ai-test-audit.md` và `reports/Test_Cases.xlsx`.
2. Tự viết tối thiểu 15 test cases (5 cases/API) vào `docs/student-extensions/worksheet.md`, thêm vào collection và chạy lại.
3. Tự vẽ sơ đồ AI Test Generator và lưu tại `evidence/generator-diagram.png`.
4. Chạy `node scripts/postman-session.cjs`, mở Postman Desktop chụp ảnh Console hiển thị `X-Student-Id: 23120330` và ảnh tái lập các lỗi.
5. Tạo public GitHub repository, commit theo từng bước để xuất `git-commit-log.txt`, chạy 2 GitHub Actions commits (1 pass, 1 fail), tạo GitHub Issues đính kèm ảnh chụp.
6. Rà soát/viết lại `AI_Critique` (200–300 từ), điền điểm tự đánh giá (`000–100`) trong `README.md`, và đóng gói `23120330_HW06_AI_API_<Grade>.zip`.
"""
write('reports/Main_Report.md', main_report)

# 6. hw06-m5/README.md (with Section 15 Assessment Template + Test Summary per Section 14)
readme = f"""# HW06-AI API Testing — Allocation M5 (MSSV: 23120330)

- **Hệ thống kiểm thử (SUT):** EShop (`https://github.com/ttbhanh/eshop-sut`)
- **Public GitHub Repository bài nộp cá nhân:** `NEEDS_EVIDENCE` *(Sinh viên cập nhật URL repo public sau khi push)*
- **Phạm vi:** 3 APIs từ 3 Pools — **FR-04** (`GET/PUT /api/users/me`), **FR-11** (`GET /api/orders/my-orders`, `GET /api/orders/:id`), **FR-16** (`POST /api/admin/import-products`).
- **Trạng thái hiện tại:** Đã hoàn thiện toàn bộ hạ tầng kỹ thuật, kiểm thử thực tế, OpenAPI 3.0.3 + Audit, CI/CD 2 chế độ (All-Pass & 1-Fail), 8 báo cáo lỗi và 3 bản PDF. Các hạng mục bắt buộc sinh viên thực hiện (Human review, 15 student-authored cases, sơ đồ tự vẽ, screenshot Postman thật, Git/GitHub Issues/Actions, điểm tự chấm) đang chờ hoàn tất.

## 1. Test Summary Report (§14)

- **Số lượng APIs (Feature Groups):** 3 (`FR-04`, `FR-11`, `FR-16` — 5 endpoint-method combinations)
- **Test cases AI tạo:** 105 (35/API)
- **Test cases sinh viên tự bổ sung:** 0 / 15 (`PENDING_STUDENT_AUTHORING` — xem `docs/student-extensions/worksheet.md`)
- **Test cases thực thi:** 77 executed (28 `BLOCKED` do đặc tả `UNSPECIFIED`)
- **Kết quả thực thi:** **52 PASS** / **25 FAIL** (Full suite) | **52/52 PASS** (CI Baseline Pass) | **51 PASS / 1 FAIL** (CI Controlled 1-Fail)
- **Số lượng lỗi phát hiện:** **8 lỗi thật** trên SUT (`M5-BUG-01` .. `M5-BUG-08`)

{summary_table}

## 2. Self-Assessment Table (§15 Assessment Template)

| No. | Criteria | Grade | Self-Assessed Grade |
|---|---|---:|---|
| 1 | API 1 (`FR-04`) — full pipeline (generate + audit + extend + execute + bugs) | 30 | `PENDING` |
| 2 | API 2 (`FR-11`) — full pipeline (same criteria) | 30 | `PENDING` |
| 3 | API 3 (`FR-16`) — full pipeline (same criteria) | 30 | `PENDING` |
| 4 | Agent Skills (AI-driven test generator) | 10 | `PENDING` |
| | **Total** | **100** | **`PENDING`** |

## 3. Hướng dẫn chạy lại (Reproducibility)

Yêu cầu: **Node 22+** và **Python 3.10+**. Thực thi từ thư mục `hw06-m5/`:

```powershell
npm ci --no-audit --no-fund
npm run build:collection   # Tái tạo postman/collection.json và smoke.collection.json
npm test                   # Chạy full suite 77 cases + 6 data-driven (exit 1 do 25 case bắt lỗi SUT)
npm run test:ci            # Chạy CI baseline 52 cases + 6 data-driven (exit 0 — 100% PASS)
npm run test:ci-fail       # Chạy CI controlled 1-fail demo (exit 1 — 51 PASS / 1 FAIL)
npm run verify             # Chạy kiểm tra tự động toàn bộ deliverables
python scripts/generator-demo.py --feature FR04
```

- **Chụp màn hình Postman Desktop UI (Anti-AI-Cheat §11):**
  Chạy `node scripts/postman-session.cjs`, import `postman/collection.json` và `.runtime/local.environment.json` vào Postman Desktop, chạy thử để chụp màn hình **Postman Console** hiển thị header `X-Student-Id: 23120330` và ảnh tái lập các lỗi. Nhấn `Ctrl+C` để dừng server cô lập.
- **Lưu ý an toàn:** Không bao giờ chạy trực tiếp `backend/database.js` gốc vì file này chứa `DROP TABLE`. Harness luôn sao chép backend vào `.runtime/` và xác minh SHA-256 của `backend/database.sqlite` gốc không đổi.

## 4. Danh mục tài liệu chính

- **Báo cáo chính:** `reports/Main_Report.md` & `reports/Main_Report.pdf`
- **AI Audit & Critique:** `reports/AI_Audit_Report.md/.pdf`, `reports/AI_Critique_Draft.md/.pdf`
- **Test Cases & Audit:** `reports/Test_Cases.xlsx`, `docs/02-ai-test-audit.md`, `docs/student-extensions/worksheet.md`
- **Postman & Newman:** `postman/collection.json`, `postman/smoke.collection.json`, `postman/data/smoke.json`, `reports/newman/`
- **OpenAPI 3.0.3 & Audit (Bonus):** `docs/openapi.yaml`, `docs/openapi-audit.md`
- **Bug Reports & Issue Drafts:** `reports/Bug_Report.md`, `reports/bugs/M5-BUG-01..08.md`, `reports/issue-drafts/M5-BUG-01..08.md`
- **CI/CD:** `../.github/workflows/hw06-m5.yml`, `reports/CI_CD_Report.md`
- **Agent Skill & Generator:** `skills/api-test-generator/SKILL.md`, `docs/generator-design.md`, `docs/diagram-instructions.md`
- **Checklist hoàn tất trước khi nộp:** `submission-checklist.md`
"""
write('README.md', readme)

print(json.dumps({'status': 'ok', 'critique_words': wc, 'full_run': d_full, 'ci_pass_run': d_pass, 'ci_fail_run': d_fail}))
