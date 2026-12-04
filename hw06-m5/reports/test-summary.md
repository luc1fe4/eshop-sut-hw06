# Test Summary — HW06 M5 (MSSV: 23120330)

| Feature | Generated | Human Reviewed | Student Authored | Executed | PASS | FAIL | BLOCKED |
|---|---:|---:|---:|---:|---:|---:|---:|
| FR-04 (Profile) | 35 | 35 | 5 | 35 | 23 | 12 | 5 |
| FR-11 (Order History) | 35 | 35 | 5 | 27 | 17 | 10 | 13 |
| FR-16 (CSV Import) | 35 | 35 | 5 | 30 | 21 | 9 | 10 |
| **Overall (3 APIs)** | **105** | **105** | **15** | **92** | **61** | **31** | **28** |

- **Primary Full Run:** `reports/newman/2026-12-04T03-16-53-919Z` (`2026-12-04T03:17:08.388Z`)
  - Main HTTP requests: **138** (transport failures: **0**), Newman assertions: **360** (**317 PASS** / **43 FAIL**).
  - Data-driven run (`postman/smoke.collection.json` + `postman/data/smoke.json`): **6** requests / **18** assertions (**100% PASS**).
  - SQLite sidecar checks: **23** assertions (**14 PASS** / **9 FAIL**).
  - *Lưu ý:* Số lượng HTTP request (138) lớn hơn số test case thực thi (92) do bao gồm các bước helper `00-Setup`, `04-Cleanup` và `baseline`/`verify` (read-after-write) cho FR-04; các helper này không được cộng thành test case mới.
- **CI Baseline Pass Run (`npm run test:ci`):** `reports/newman/2026-12-04T02-46-49-355Z` — **61/61 PASS** (`0 FAIL`, exit code `0`) + 6/6 data-driven PASS.
- **CI Controlled 1-Fail Run (`npm run test:ci-fail`):** `reports/newman/2026-12-04T02-46-59-897Z` — **60 PASS / 1 FAIL** (exit code `1`) + 6/6 data-driven PASS.
- **Independent Bug Reproduction:** `reports/newman/2026-11-20T18-08-37-483Z` — 7 bug-reproduction cases chạy độc lập (11 requests, 27 assertions) + `M5-BUG-08` (Sensitive Data Exposure) tái lập trực tiếp qua `M5-FR04-ST001` & `backend/server.js:113`.

> **Ghi chú:** Toàn bộ 105 test cases AI đã được duyệt (`HUMAN_APPROVED`) kèm 15 test cases mở rộng (`STUDENT_AUTHORED`). 28 case `BLOCKED` không gửi request do đặc tả gốc không quy định chính sách (`UNSPECIFIED`). Toàn bộ full suite trả `exit 1` vì 31 case fail phản ánh đúng 8 lỗi thật trên SUT.
