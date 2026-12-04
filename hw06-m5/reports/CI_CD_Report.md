# CI/CD Report — HW06 M5 (MSSV: 23120330)

## 1. Cấu hình Pipeline (`.github/workflows/hw06-m5.yml`)

Pipeline GitHub Actions được cấu hình tại `.github/workflows/hw06-m5.yml` trên public repository https://github.com/luc1fe4/eshop-sut-hw06 với 2 job tách biệt để vừa chứng minh khả năng kiểm soát hồi quy (CI gate), vừa phát hiện lỗi thật trên SUT mà không che giấu bug:

1. **Job `ci-regression-gate` (Node 22 + `npm ci` + Newman):**
   - Chạy `node scripts/run-suite.cjs --ci-baseline` trên bản sao cô lập của `backend/` và SQLite seed riêng.
   - Bao gồm **61 test cases baseline hợp lệ** (52 AI + 9 extended passing) + **6 iterations data-driven** + **14 kiểm tra SQLite sidecar**.
   - Hỗ trợ cờ `DEMO_FAIL=1` (hoặc `workflow_dispatch` input `demo_fail: true` / commit mẫu 2) để tiêm đúng **1 assertion lỗi có kiểm soát** trên `M5-FR04-TC001`, chứng minh pipeline tự động dừng đỏ (`exit 1`) khi có hồi quy.
2. **Job `full-bug-discovery-audit`:**
   - Chạy toàn bộ **92 executable cases** (`node scripts/run-suite.cjs`) để xuất báo cáo Newman HTML/JSON đầy đủ ghi nhận 31 case fail tương ứng 8 lỗi thật trên SUT, đồng thời upload toàn bộ artifact (`if: always()`).

## 2. Kết quả kiểm chứng cục bộ (Local Verification)

| Chế độ chạy | Lệnh thực thi | Exit Code | Executed | PASS | FAIL | Data-Driven | Evidence Directory |
|---|---|---:|---:|---:|---:|---|---|
| **CI Baseline All-Passing** | `npm run test:ci` | `0` | 61 | 61 | 0 | 6/6 PASS (18/18 assertions) | `reports/newman/2026-12-04T02-46-49-355Z` |
| **CI Controlled 1-Failure** | `npm run test:ci-fail` | `1` | 61 | 60 | 1 | 6/6 PASS (18/18 assertions) | `reports/newman/2026-12-04T02-46-59-897Z` |
| **Full Bug-Discovery Suite** | `npm test` | `1` | 92 | 61 | 31 | 6/6 PASS (18/18 assertions) | `reports/newman/2026-12-04T03-16-53-919Z` |

## 3. Hai Commit mẫu trên GitHub Actions (§6)

| Run theo yêu cầu đề (§6) | Commit SHA | GitHub Actions Run URL | Screenshot | Kết luận |
|---|---|---|---|---|
| **Commit 1:** All API test cases passing (`ci-regression-gate` xanh — 61/61 + 6/6 PASS) | `d651adb00d7130d922ad6a7f057a5919104ed246` | https://github.com/luc1fe4/eshop-sut-hw06/actions/runs/47254413835 | `evidence/ci-run-pass.png` | `success` (Green) |
| **Commit 2:** Exactly 1 test case failing (`DEMO_FAIL=1` trên `ci-regression-gate` — 60 PASS / 1 FAIL) | `6371304e25c63ba0c07d233e65f77c3e8e344ccd` | https://github.com/luc1fe4/eshop-sut-hw06/actions/runs/47254526410 | `evidence/ci-run-fail.png` | `failure` (Red — 1 failing case) |

Sau khi chụp minh chứng Run 2 thất bại có kiểm soát, cấu hình `DEMO_FAIL` trong `.github/workflows/hw06-m5.yml` được khôi phục về mặc định (`inputs.demo_fail && '1' || '0'`) để nhánh `main` luôn giữ trạng thái CI xanh.
