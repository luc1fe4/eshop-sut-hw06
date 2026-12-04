# Test Summary — HW06 M5 (MSSV: 23120330)

| Feature | Generated | Human Reviewed | Student Authored | Executed | PASS | FAIL | BLOCKED |
|---|---:|---:|---:|---:|---:|---:|---:|
| FR-04 (Profile) | 35 | 0 | 0 | 30 | 20 | 10 | 5 |
| FR-11 (Order History) | 35 | 0 | 0 | 22 | 14 | 8 | 13 |
| FR-16 (CSV Import) | 35 | 0 | 0 | 25 | 18 | 7 | 10 |
| **Overall (3 APIs)** | **105** | **0** | **0** | **77** | **52** | **25** | **28** |

- **Primary Full Run:** `reports/newman/2026-11-25T03-11-00-372Z` (`2026-11-25T03:11:12.649Z`)
  - Main HTTP requests: **117** (transport failures: **0**), Newman assertions: **306** (**269 PASS** / **37 FAIL**).
  - Data-driven run (`postman/smoke.collection.json` + `postman/data/smoke.json`): **6** requests / **18** assertions (**100% PASS**).
  - SQLite sidecar checks: **19** assertions (**12 PASS** / **7 FAIL**).
  - *Lưu ý:* Số lượng HTTP request (117) lớn hơn số test case thực thi (77) do bao gồm các bước helper `00-Setup`, `04-Cleanup` và `baseline`/`verify` (read-after-write) cho FR-04; các helper này không được cộng thành test case mới.
- **CI Baseline Pass Run (`npm run test:ci`):** `reports/newman/2026-11-25T03-11-14-342Z` — **52/52 PASS** (`0 FAIL`, exit code `0`) + 6/6 data-driven PASS.
- **CI Controlled 1-Fail Run (`npm run test:ci-fail`):** `reports/newman/2026-11-25T03-11-23-773Z` — **51 PASS / 1 FAIL** (exit code `1`) + 6/6 data-driven PASS.
- **Independent Bug Reproduction:** `reports/newman/2026-11-20T18-08-37-483Z` — 7 bug-reproduction cases chạy độc lập (11 requests, 27 assertions) + 1 lỗi bảo mật `M5-BUG-08` (Sensitive Data Exposure) xác nhận qua diagnostic & `backend/server.js:113`.

> **Ghi chú học thuật:** `PASS` phản ánh automation draft đáp ứng oracle hiện tại, chưa thay thế human approval. 28 case `BLOCKED` không gửi request do đặc tả gốc không quy định chính sách (`UNSPECIFIED`). Toàn bộ full suite trả `exit 1` vì 25 case fail phản ánh lỗi thật trên SUT.
