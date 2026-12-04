# Báo cáo Kiểm thử API — HW06-AI (Allocation M5)

- **Sinh viên (MSSV):** `23120330`
- **Public GitHub Repository:** https://github.com/luc1fe4/eshop-sut-hw06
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
- **Header bắt buộc:** Mọi request đều gắn `X-Student-Id: 23120330` thông qua Collection Pre-request Script tập trung và được kiểm chứng 100% (144/144 requests) trong `transmitted-headers.jsonl`.

### Danh sách tính năng Postman đã áp dụng (§6)

| Tính năng Postman | Trạng thái | Cách áp dụng trong gói M5 |
|---|---|---|
| **Collections & Folders** | Đã dùng | `postman/collection.json` tổ chức thành 5 thư mục: `00-Setup`, `01-FR04-Profile`, `02-FR11-Order-History`, `03-FR16-CSV-Import`, `04-Cleanup`. |
| **Pre-request Scripts (Collection & Request)** | Đã dùng | Script cấp Collection tự động kiểm tra & gắn `X-Student-Id: {studentId}` và ghi console log; script cấp Request trong bộ data-driven nạp động `Authorization: Bearer` theo từng user. |
| **Test Scripts & JSON Schema Validation** | Đã dùng | 360 assertions trên main suite (status, `pm.expect(...).to.have.jsonSchema(...)`, ownership, read-after-write state invariants, negative sensitive-field assertions) + 18 assertions trên data-driven suite. |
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

| Feature | Generated | Human Reviewed | Student Authored | Executed | PASS | FAIL | BLOCKED |
|---|---:|---:|---:|---:|---:|---:|---:|
| FR-04 (Profile) | 35 | 35 | 5 | 35 | 23 | 12 | 5 |
| FR-11 (Order History) | 35 | 35 | 5 | 27 | 17 | 10 | 13 |
| FR-16 (CSV Import) | 35 | 35 | 5 | 30 | 21 | 9 | 10 |
| **Overall (3 APIs)** | **105** | **105** | **15** | **92** | **61** | **31** | **28** |

- **Primary Run:** `reports/newman/2026-12-04T03-16-53-919Z` (`2026-12-04T03:17:08.388Z`) — 138 main HTTP requests (0 transport failures), 360 assertions (317 PASS / 43 FAIL), 6 data-driven requests (18/18 assertions PASS), 23 SQLite sidecar checks (14 PASS / 9 FAIL).
- **FR-04:** 35 executed (23 PASS / 12 FAIL), 5 BLOCKED. Phát hiện lỗi không validate phone (`M5-BUG-01`), Mass Assignment `role` (`M5-BUG-02`), và lộ `password`/`reset_token` (`M5-BUG-08`).
- **FR-11:** 27 executed (17 PASS / 10 FAIL), 13 BLOCKED. Phát hiện `GET /api/orders/:id` thiếu JWT (`M5-BUG-03`) và lỗ hổng IDOR đọc đơn người khác (`M5-BUG-04`).
- **FR-16:** 30 executed (21 PASS / 9 FAIL), 10 BLOCKED. Phát hiện user thường gọi được API Admin (`M5-BUG-05`), không kiểm tra `price > 0` (`M5-BUG-06`), và partial commit khi batch có dòng lỗi (`M5-BUG-07`).

## 6. Tổng hợp lỗi phát hiện (8 Bugs Confirmed & Published on GitHub)

| Bug ID | Feature | Endpoint | Mô tả lỗi | Severity | Root Cause | GitHub Issue |
|---|---|---|---|---|---|---|
| `M5-BUG-01` | FR04 | `PUT /api/users/me` | Số điện thoại không hợp lệ vẫn được lưu khi cập nhật hồ sơ | Medium | `backend/server.js:118-135` | [#1](https://github.com/luc1fe4/eshop-sut-hw06/issues/1) |
| `M5-BUG-02` | FR04 | `PUT /api/users/me` | Mass Assignment / Leo thang đặc quyền: User tự đổi role thành admin qua PUT /api/users/me | Critical | `backend/server.js:119,124-127` | [#2](https://github.com/luc1fe4/eshop-sut-hw06/issues/2) |
| `M5-BUG-03` | FR11 | `GET /api/orders/:id` | Thiếu xác thực JWT tại endpoint chi tiết đơn hàng GET /api/orders/:id | High | `backend/server.js:344-349` | [#3](https://github.com/luc1fe4/eshop-sut-hw06/issues/3) |
| `M5-BUG-04` | FR11 | `GET /api/orders/:id` | Lỗ hổng IDOR (Broken Object Level Authorization): User xem được đơn hàng của người khác | High | `backend/server.js:345` | [#4](https://github.com/luc1fe4/eshop-sut-hw06/issues/4) |
| `M5-BUG-05` | FR16 | `POST /api/admin/import-products` | Broken Function Level Authorization: Tài khoản user thường vẫn import được sản phẩm Admin | High | `backend/server.js:199` | [#5](https://github.com/luc1fe4/eshop-sut-hw06/issues/5) |
| `M5-BUG-06` | FR16 | `POST /api/admin/import-products` | Thiếu kiểm tra miền giá trị price > 0 khi import sản phẩm | Medium | `backend/server.js:213-220` | [#6](https://github.com/luc1fe4/eshop-sut-hw06/issues/6) |
| `M5-BUG-07` | FR16 | `POST /api/admin/import-products` | Vi phạm tính toàn vẹn giao dịch (All-or-Nothing Rollback) khi batch import có dòng lỗi | High | `backend/server.js:209-240` | [#7](https://github.com/luc1fe4/eshop-sut-hw06/issues/7) |
| `M5-BUG-08` | FR04 | `GET /api/users/me` | Rò rỉ dữ liệu nhạy cảm (Sensitive Data Exposure): GET /api/users/me trả về password plaintext và reset_token | High | `backend/server.js:113` | [#8](https://github.com/luc1fe4/eshop-sut-hw06/issues/8) |

Chi tiết từng lỗi (kèm lệnh cURL tái lập và gợi ý sửa lỗi) nằm tại `reports/Bug_Report.md`, `reports/bugs/M5-BUG-01..08.md`. Ảnh chụp trang GitHub Issues lưu tại `evidence/github-issues-list.png`, `evidence/github-issue-m5-bug-02.png` và ảnh tái lập trực tiếp trên Postman Desktop lưu tại `evidence/postman-bug-repro-fr04.jpg`.

## 7. Tích hợp CI/CD (GitHub Actions)

Workflow `.github/workflows/hw06-m5.yml` trên https://github.com/luc1fe4/eshop-sut-hw06 tách 2 job:
- `ci-regression-gate`: chạy 61 baseline passing cases + 6 data-driven cases. Đã kiểm chứng cả trên máy cục bộ và **GitHub Actions thật**:
  - **Commit 1 — All Passing (`d651adb`):** https://github.com/luc1fe4/eshop-sut-hw06/actions/runs/47254413835 — 61/61 PASS + 6/6 data-driven PASS (`success`, screenshot: `evidence/ci-run-pass.png`).
  - **Commit 2 — Controlled 1-Fail (`6371304`):** https://github.com/luc1fe4/eshop-sut-hw06/actions/runs/47254526410 — 60 PASS / 1 FAIL (`failure`, screenshot: `evidence/ci-run-fail.png`).
- `full-bug-discovery-audit`: chạy toàn bộ 92 cases và upload artifact Newman HTML/JSON (`if: always()`). Xem chi tiết tại `reports/CI_CD_Report.md`.

## 8. Thiết kế AI-Driven API Test Generator (Agent Skill — G9.5)

- **Thiết kế & Pseudocode:** Trình bày tại `docs/generator-design.md` với kiến trúc phân tầng A–G có cổng kiểm tra `source-manifest.json` (chống drift) và tách biệt Human Audit Gate.
- **Reusable Agent Skill:** Triển khai tại `skills/api-test-generator/SKILL.md` và kiểm chứng local deterministic replay bằng `python scripts/generator-demo.py --feature FR04` (xuất `reports/generator-demo/FR04.json`).
- **Sơ đồ kiến trúc:** Đã hoàn thiện nguồn Mermaid tại `docs/generator-diagram.mmd` và ảnh sơ đồ phân tầng 4 vùng tại `evidence/generator-diagram.png` (thể hiện đầy đủ Drift Guard, Stages A–G, nhánh `UNSPECIFIED → BLOCKED`, Human Audit Gate, Deterministic Renderer và Isolated Sandbox Executor).

## 9. AI Audit Report (Mandatory Appendix — Xem đầy đủ tại `reports/AI_Audit_Report.md`)

## 1. Tuyên bố sử dụng AI (AI Declaration)

> *"I use AI tools for the following tasks,"*
> - Phân tích tài liệu đặc tả (`api_specification.md`, `README.md`) và rà soát mã nguồn `backend/server.js`.
> - Thiết kế test cases theo quy trình từng bước A–G (Input/Output, Equivalence Partitioning, BVA, State, Security, Schema, Consolidation).
> - Đề xuất phân loại audit (`VALID` / `INVALID` / `INCOMPLETE`), hỗ trợ triển khai Postman Collection, Newman harness cô lập, OpenAPI 3.0.3 + OpenAPI Audit, báo cáo lỗi, CI/CD workflow, Excel và PDF (toàn bộ 105 test cases AI và 15 test cases mở rộng đã được sinh viên kiểm duyệt).

## 2. Công cụ AI và môi trường sử dụng

| Phiên làm việc | Công cụ AI | Thời gian (UTC) | Prompt / Nhiệm vụ chính | Đầu ra chính & Kiểm chứng | Trạng thái duyệt |
|---|---|---|---|---|---|
| Phiên 1 (Khởi tạo gói M5) | OpenAI Codex (shell / apply_patch) | `2026-11-20T18:03Z – 18:27Z` | Master prompt (`evidence/user-master-prompt.txt`) + follow-up cung cấp MSSV `23120330` | 105 test cases (`FR-04`, `FR-11`, `FR-16`), harness `run-suite.cjs`, Newman run ban đầu, Excel 7 sheets, 7 bug drafts, reusable skill `api-test-generator` | `HUMAN_APPROVED` |
| Phiên 2 (Rà soát & hoàn thiện kỹ thuật) | Google Antigravity (Gemini) | `2026-11-25T03:02Z – 03:15Z` | Rà soát kết quả theo `2026.HW06.API Testing_En.pdf`, khắc phục các thiếu sót kỹ thuật cục bộ | Data-driven suite (6 iterations), `00-Setup`/`04-Cleanup` & Mock examples, `CI_MODE=baseline`, `docs/openapi.yaml` + `docs/openapi-audit.md`, đề xuất audit chi tiết (66 VALID / 28 INCOMPLETE / 11 INVALID), bổ sung `M5-BUG-08` | `HUMAN_APPROVED` |
| Phiên 3 (Phê duyệt Audit, 15 Extensions, GitHub CI, Issues & Diagram) | Google Antigravity (Gemini) | `2026-12-04T02:38Z – 03:15Z` | Áp dụng phê duyệt của sinh viên cho 105 cases, bổ sung 15 test cases mở rộng (5/API), chạy lại toàn bộ Newman suites, khởi tạo Git/GitHub public repo, chạy 2 CI runs, tạo 8 GitHub Issues, vẽ sơ đồ kiến trúc generator (`docs/generator-diagram.mmd` & `evidence/generator-diagram.png`) và xuất Excel/PDF | 120 test cases (`92 executed`: `61 PASS / 31 FAIL / 28 BLOCKED`), repo https://github.com/luc1fe4/eshop-sut-hw06, CI Run 1 (`47254413835`) & Run 2 (`47254526410`), 8 GitHub Issues (`#1`–`#8`), ảnh chụp trình duyệt thật, sơ đồ generator PNG/Mermaid, Excel 7 sheets + PDFs | `HUMAN_APPROVED` |

## 3. Nhật ký bằng chứng có mốc thời gian thực (Verified Execution Ledger)

| Artifact / Evidence | Timestamp thực tế (UTC) | Mô tả thực thi |
|---|---|---|
| `evidence/source-manifest.json` | `recorded_at` trong JSON | SHA-256 của toàn bộ tệp nguồn SUT và `database.sqlite` gốc |
| `reports/newman/2026-12-04T03-16-53-919Z` | `2026-12-04T03:17:08.388Z` | Full suite (AI + Student): 92 executed (61 PASS, 31 FAIL, 28 BLOCKED), 138 main + 6 data-driven requests, 23 SQLite checks |
| `reports/newman/2026-12-04T02-46-49-355Z` | `2026-12-04T02:46:58.479Z` | CI Baseline Pass (`--ci-baseline`): 61/61 PASS + 6/6 data-driven PASS (`exit 0`) |
| `reports/newman/2026-12-04T02-46-59-897Z` | `2026-12-04T02:47:09.075Z` | CI Controlled 1-Fail (`--ci-baseline --demo-fail`): 60 PASS / 1 FAIL (`exit 1`) |
| `reports/newman/2026-11-20T18-08-37-483Z` | `2026-11-20T18:08:39.771Z` | Tái lập độc lập 7 lỗi business/security (11 requests, 27 assertions) |
| `reports/generator-demo/FR04.json` | `executed_at` trong JSON | Deterministic replay validation 35 cases FR-04 |
| GitHub Actions CI Run 1 & 2 | `2026-12-04T02:48Z – 02:49Z` | Run 1 All-Pass (https://github.com/luc1fe4/eshop-sut-hw06/actions/runs/47254413835) & Run 2 1-Fail (https://github.com/luc1fe4/eshop-sut-hw06/actions/runs/47254526410) |
| GitHub Issues `#1`–`#8` | `2026-12-04T02:50Z` | 8 lỗi thật công bố trên https://github.com/luc1fe4/eshop-sut-hw06/issues |

## 4. Các lỗi AI gặp phải và cách khắc phục

1. **Shared mutable fixture aliasing (Phiên 1):** 11 case FR-16 dùng chung object sản phẩm khiến prefix bị ghi đè, làm 2 case hợp lệ fail giả ở SQLite. Đã giữ bản gốc tại `tests/cases.original.json`, lưu diff tại `tests/fixture-corrections.json` và sửa bằng deep-copy tại `tests/cases.corrected.ai.json`.
2. **Startup race condition & sandbox EACCES (Phiên 1):** Sửa harness chờ bảng `coupons` seed đủ 4 dòng thay vì chỉ đọc chuỗi `Database initialized`; đánh dấu transport error là `BLOCKED` thay vì `FAIL`.
3. **Boilerplate audit proposals & lỗi `{method}` trong data-driven (Phiên 2):** Thay thế nhận xét audit rập khuôn bằng phân loại chi tiết theo từng nhóm oracle; sửa `method: 'GET'` trong `smoke.collection.json`.
4. **Các điểm AI bỏ sót được bổ sung ở Phiên 3 (15 cases):** AI không gắn assertion fail tự động cho `password`/`reset_token`, bỏ qua sai cấu trúc `Authorization` scheme (`Bearer`/`Basic`), thứ tự sắp xếp mặc định `ORDER BY id DESC` (vì gọi `.sort()` phía client), phân quyền Admin trên `/my-orders`, IDOR trên trạng thái `confirmed`/`shipping`, và thứ tự đảo ngược `[invalid, valid]` ở FR-16.
5. **Ranh giới không giả mạo (Anti-AI-Cheat §11):** Không dựng giả ảnh chụp Postman Desktop Console (`X-Student-Id: 23120330`); thao tác chụp Postman Console thực hiện trực tiếp từ ứng dụng Postman Desktop với `node scripts/postman-session.cjs`. Sơ đồ `evidence/generator-diagram.png` và `docs/generator-diagram.mmd` được xuất theo đúng kiến trúc A–G đã chốt với sinh viên.

## 10. AI Critique (287 words — Approved)

Trong quá trình hợp tác với AI cho bài tập HW06 (nhóm M5: FR-04, FR-11, FR-16), tôi nhận thấy AI tuy tăng tốc mạnh khâu phân rã kỹ thuật A–G và dựng khung Newman, nhưng vẫn mắc nhiều sai sót quan trọng. Thứ nhất, ở vòng sinh dữ liệu đầu tiên cho FR-16, AI dùng chung tham chiếu object sản phẩm giữa nhiều test cases khiến bước gắn prefix ghi đè dữ liệu của case trước; hậu quả là hai trường hợp hợp lệ (M5-FR16-TC001 và TC002) thất bại giả ở bước kiểm tra SQLite dù API trả về 200. Thứ hai, AI từng đánh đồng mã lỗi implementation với đặc tả và áp dụng mẫu nhận xét audit rập khuôn cho hàng loạt test cases thay vì phân tích đặc thù từng tình huống. Thứ ba, ở khâu thực thi, AI đọc tín hiệu khởi tạo database quá sớm trước khi SQLite seed xong và cấu hình sai biến động cho HTTP method trong bộ data-driven Newman.

Nguyên nhân cốt lõi là AI ưu tiên tính trôi chảy về mặt hình thức hơn là kiểm chứng ngữ nghĩa dữ liệu, quan hệ giữa fixture với oracle, và những khoảng trống không được ghi trong tài liệu đặc tả. Bài học quan trọng nhất tôi rút ra khi làm việc với AI trong kiểm thử phần mềm là: không bao giờ coi output của AI là chân lý cuối cùng. Con người phải giữ vai trò kiểm định độc lập — đối chiếu ngược với đặc tả gốc, tách bạch rõ dữ liệu thật với suy diễn, chạy kiểm chứng thực tế trên môi trường cô lập và tự chịu trách nhiệm với mọi kết luận lỗi.

## 11. Tự đánh giá & Trạng thái hoàn tất (§15)

- **Điểm tự đánh giá:** `095 / 100` (API 1 FR-04: `29/30`, API 2 FR-11: `29/30`, API 3 FR-16: `28/30`, Agent Skills: `9/10`).
- **Minh chứng §11 đã hoàn tất đầy đủ:** `evidence/postman-console-x-student-id.jpg`, `evidence/postman-bug-repro-fr04.jpg`, `evidence/generator-diagram.png`, `evidence/ci-run-pass.png`, `evidence/ci-run-fail.png`, `evidence/github-issues-list.png`.
- **Đóng gói nộp Moodle:** `23120330_HW06_AI_API_095.zip` (tạo bằng `python scripts/package-zip.py`).
