# HW06-AI API Testing — Allocation M5 (MSSV: 23120330)

- **Hệ thống kiểm thử (SUT):** EShop (`https://github.com/ttbhanh/eshop-sut`)
- **Public GitHub Repository bài nộp cá nhân:** https://github.com/luc1fe4/eshop-sut-hw06
- **Phạm vi:** 3 APIs từ 3 Pools — **FR-04** (`GET/PUT /api/users/me`), **FR-11** (`GET /api/orders/my-orders`, `GET /api/orders/:id`), **FR-16** (`POST /api/admin/import-products`).
- **Trạng thái hiện tại:** Đã hoàn thiện toàn bộ hạng mục theo yêu cầu: phê duyệt 105 test cases AI, bổ sung 15 test cases mở rộng (tổng 120 cases), thực thi Newman + SQLite sidecar, chụp Postman Desktop Console (`X-Student-Id: 23120330`) & tái lập lỗi FR-04, công bố 8 GitHub Issues (`#1`–`#8`), hoàn tất 2 GitHub Actions CI runs (All-Pass & 1-Fail), hoàn thiện sơ đồ kiến trúc generator (`docs/generator-diagram.mmd` & `evidence/generator-diagram.png`), tái tạo Excel 7 sheets, 3 PDFs và gói nộp `23120330_HW06_AI_API_095.zip`.

## 1. Test Summary Report (§14)

- **Số lượng APIs (Feature Groups):** 3 (`FR-04`, `FR-11`, `FR-16` — 5 endpoint-method combinations)
- **Test cases AI tạo & đã duyệt:** 105 (35/API, `105/105 HUMAN_APPROVED`)
- **Test cases sinh viên bổ sung:** 15 / 15 (5/API, `STUDENT_AUTHORED`)
- **Tổng số test cases:** 120 (92 executed, 28 `BLOCKED` do đặc tả `UNSPECIFIED`)
- **Kết quả thực thi:** **61 PASS** / **31 FAIL** (Full suite) | **61/61 PASS** (CI Baseline Pass) | **60 PASS / 1 FAIL** (CI Controlled 1-Fail)
- **Số lượng lỗi phát hiện:** **8 lỗi thật** trên SUT (`M5-BUG-01` .. `M5-BUG-08`, đã tạo đủ 8 GitHub Issues)

| Feature | Generated | Human Reviewed | Student Authored | Executed | PASS | FAIL | BLOCKED |
|---|---:|---:|---:|---:|---:|---:|---:|
| FR-04 (Profile) | 35 | 35 | 5 | 35 | 23 | 12 | 5 |
| FR-11 (Order History) | 35 | 35 | 5 | 27 | 17 | 10 | 13 |
| FR-16 (CSV Import) | 35 | 35 | 5 | 30 | 21 | 9 | 10 |
| **Overall (3 APIs)** | **105** | **105** | **15** | **92** | **61** | **31** | **28** |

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
- **Bug Reports & GitHub Issues:** `reports/Bug_Report.md`, `reports/bugs/M5-BUG-01..08.md`, https://github.com/luc1fe4/eshop-sut-hw06/issues
- **CI/CD:** `../.github/workflows/hw06-m5.yml`, `reports/CI_CD_Report.md`, `evidence/ci-run-pass.png`, `evidence/ci-run-fail.png`
- **Agent Skill & Generator:** `skills/api-test-generator/SKILL.md`, `docs/generator-design.md`, `docs/generator-diagram.mmd`, `evidence/generator-diagram.png`
- **Git Commit Log:** `git-commit-log.txt`
- **Checklist hoàn tất trước khi nộp:** `submission-checklist.md`
