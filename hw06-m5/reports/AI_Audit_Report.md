# AI Audit Report (Mandatory Appendix)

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
| `reports/newman/2026-11-25T03-11-00-372Z` | `2026-11-25T03:11:12.649Z` | Full suite: 77 executed (52 PASS, 25 FAIL, 28 BLOCKED), 117 main + 6 data-driven requests, 19 SQLite checks |
| `reports/newman/2026-11-25T03-11-14-342Z` | `2026-11-25T03:11:22.372Z` | CI Baseline Pass (`--ci-baseline`): 52/52 PASS + 6/6 data-driven PASS (`exit 0`) |
| `reports/newman/2026-11-25T03-11-23-773Z` | `2026-11-25T03:11:31.749Z` | CI Controlled 1-Fail (`--ci-baseline --demo-fail`): 51 PASS / 1 FAIL (`exit 1`) |
| `reports/newman/2026-11-20T18-08-37-483Z` | `2026-11-20T18:08:39.771Z` | Tái lập độc lập 7 lỗi business/security (11 requests, 27 assertions) |
| `reports/generator-demo/FR04.json` | `executed_at` trong JSON | Deterministic replay validation 35 cases FR-04 |

## 4. Các lỗi AI gặp phải và cách khắc phục

1. **Shared mutable fixture aliasing (Phiên 1):** 11 case FR-16 dùng chung object sản phẩm khiến prefix bị ghi đè, làm 2 case hợp lệ fail giả ở SQLite. Đã giữ bản gốc tại `tests/cases.original.json`, lưu diff tại `tests/fixture-corrections.json` và sửa bằng deep-copy tại `tests/cases.corrected.ai.json`.
2. **Startup race condition & sandbox EACCES (Phiên 1):** Sửa harness chờ bảng `coupons` seed đủ 4 dòng thay vì chỉ đọc chuỗi `Database initialized`; đánh dấu transport error là `BLOCKED` thay vì `FAIL`.
3. **Boilerplate audit proposals & lỗi `{method}` trong data-driven (Phiên 2):** Đã thay thế nhận xét audit rập khuôn bằng phân loại chi tiết theo từng nhóm oracle; sửa `method: 'GET'` trong `smoke.collection.json` sau khi chạy thực tế phát hiện 6/6 request data-driven bị lỗi HTTP verb.
4. **Ranh giới không giả mạo (Anti-AI-Cheat):** AI không tự ký human approval, không tự vẽ sơ đồ generator, không tự viết 15 student-authored cases, không tạo screenshot giả và không tạo lịch sử Git giả. Sinh viên cần đính kèm transcript chat gốc khi nộp bài.
