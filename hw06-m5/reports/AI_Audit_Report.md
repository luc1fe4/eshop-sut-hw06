# AI Audit Report (Mandatory Appendix)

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
| `reports/newman/2026-12-04T02-46-21-016Z` | `2026-12-04T02:46:38.128Z` | Full suite (AI + Student): 92 executed (61 PASS, 31 FAIL, 28 BLOCKED), 138 main + 6 data-driven requests, 23 SQLite checks |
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
