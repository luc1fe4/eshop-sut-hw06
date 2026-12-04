# HW06-AI API Testing — Allocation M5 (MSSV: 23120330)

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

| Feature | Generated | Human Reviewed | Student Authored | Executed | PASS | FAIL | BLOCKED |
|---|---:|---:|---:|---:|---:|---:|---:|
| FR-04 (Profile) | 35 | 0 | 0 | 30 | 20 | 10 | 5 |
| FR-11 (Order History) | 35 | 0 | 0 | 22 | 14 | 8 | 13 |
| FR-16 (CSV Import) | 35 | 0 | 0 | 25 | 18 | 7 | 10 |
| **Overall (3 APIs)** | **105** | **0** | **0** | **77** | **52** | **25** | **28** |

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
