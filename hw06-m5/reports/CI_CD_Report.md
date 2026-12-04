# CI/CD Report — HW06 M5 (MSSV: 23120330)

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
| **CI Baseline All-Passing** | `npm run test:ci` | `0` | 52 | 52 | 0 | 6/6 PASS (18/18 assertions) | `reports/newman/2026-11-25T03-11-14-342Z` |
| **CI Controlled 1-Failure** | `npm run test:ci-fail` | `1` | 52 | 51 | 1 | 6/6 PASS (18/18 assertions) | `reports/newman/2026-11-25T03-11-23-773Z` |
| **Full Bug-Discovery Suite** | `npm test` | `1` | 77 | 52 | 25 | 6/6 PASS (18/18 assertions) | `reports/newman/2026-11-25T03-11-00-372Z` |

## 3. Hai Commit mẫu trên GitHub Actions (Chờ sinh viên push lên repo cá nhân)

> **Trạng thái hiện tại:** Thư mục cục bộ chưa khởi tạo `.git` và chưa kết nối remote GitHub của sinh viên. Sinh viên cần thực hiện 2 commit thật trên public repo cá nhân và điền SHA, Run URL, Screenshot vào bảng dưới đây.

| Run theo yêu cầu đề (§6) | Commit SHA | GitHub Actions Run URL | Screenshot | Trạng thái |
|---|---|---|---|---|
| **Commit 1:** All API test cases passing (`ci-regression-gate` xanh — 52/52 + 6/6 PASS) | `NEEDS_EVIDENCE` | `NEEDS_EVIDENCE` | `NEEDS_EVIDENCE` | Đã kiểm chứng local (`exit 0`), chờ push GitHub |
| **Commit 2:** Exactly 1 test case failing (`DEMO_FAIL=1` trên `ci-regression-gate` — 51 PASS / 1 FAIL) | `NEEDS_EVIDENCE` | `NEEDS_EVIDENCE` | `NEEDS_EVIDENCE` | Đã kiểm chứng local (`exit 1`), chờ push GitHub |

### Hướng dẫn tạo 2 commit mẫu thật (không sửa SUT):
1. **Commit 1 (All Passing):** Push thư mục `hw06-m5/` và `.github/workflows/hw06-m5.yml` lên repo public. Job `ci-regression-gate` chạy tự động và trả màu xanh (52/52 PASS + 6/6 data-driven PASS). Chụp màn hình và lưu Commit SHA + Run URL.
2. **Commit 2 (1 Failing Test Case):** Trong `.github/workflows/hw06-m5.yml`, đổi tạm `DEMO_FAIL: '1'` (hoặc thêm 1 assertion sai ở `M5-FR04-TC001`), commit và push. Job `ci-regression-gate` trả màu đỏ với đúng **1 test case fail** (`51 PASS / 1 FAIL`). Chụp màn hình và lưu Commit SHA + Run URL.
