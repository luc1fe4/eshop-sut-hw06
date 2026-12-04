# M5-BUG-07 — Vi phạm tính toàn vẹn giao dịch (All-or-Nothing Rollback) khi batch import có dòng lỗi

- **Feature:** FR16 (`POST /api/admin/import-products`)
- **Severity / Priority:** High / P1 *(AI đề xuất, chờ sinh viên duyệt)*
- **Status:** Local Confirmed / `PENDING_HUMAN_REVIEW`
- **Reproduced Case(s):** `M5-FR16-TC026` (liên quan: M5-FR16-TC026, M5-FR16-TC027)
- **Environment:** Node 22.17.1, Express 5.2.1, SQLite 3, bản copy cô lập của `backend/`, `http://127.0.0.1:3000`, `X-Student-Id: 23120330`

## Preconditions
1. Khởi chạy môi trường cô lập bằng `node scripts/postman-session.cjs` (từ thư mục `hw06-m5`).
2. Import `postman/collection.json` và `.runtime/local.environment.json` (fixtures: users A=101, B=102, C=103, admin=104; orders 201–205).

## Steps to Reproduce
1. Gửi request tối giản dưới đây bằng Postman hoặc cURL:
```bash
curl -X POST http://127.0.0.1:3000/api/admin/import-products -H "X-Student-Id: 23120330" -H "Authorization: Bearer <adminToken>" -H "Content-Type: application/json" -d '{"products": [{"name": "M5-FR16-TC026-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}, {"name": "", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}'
```
2. Kiểm tra HTTP status, JSON response body và đối chiếu trạng thái dữ liệu qua `GET /api/users/me` (với FR-04) hoặc `database-checks.json` (với FR-16).

```json
{
  "method": "POST",
  "url": "http://127.0.0.1:3000/api/admin/import-products",
  "headers": {
    "X-Student-Id": "23120330",
    "Authorization": "Bearer <local adminToken>"
  },
  "body": {
    "products": [
      {
        "name": "M5-FR16-TC026-0-M5_IMPORT",
        "price": 10000,
        "description": "Mô tả",
        "imageUrl": "",
        "category_id": 1
      },
      {
        "name": "",
        "price": 10000,
        "description": "Mô tả",
        "imageUrl": "",
        "category_id": 1
      }
    ]
  }
}
```

## Expected Result
- **Nguồn đặc tả:** README.md FR-16: Nếu có dòng không hợp lệ, rollback toàn bộ batch (all-or-nothing) và báo chi tiết lỗi.
- **Hành vi mong đợi:** Khi batch chứa 1 dòng hợp lệ và 1 dòng lỗi (thiếu `name`), toàn bộ batch phải bị hủy (`inserted: 0`) và DB có 0 dòng mới được ghi.

## Actual Result
- POST batch gồm 1 dòng hợp lệ + 1 dòng thiếu `name` trả về HTTP 200 với `inserted: 1` và `errors` có 1 phần tử; SQLite sidecar xác nhận dòng hợp lệ đã bị commit một phần (partial commit).

## Root Cause Analysis
- `backend/server.js:209-240 — Code không kiểm tra trước toàn bộ mảng `rows` và không bọc quá trình `INSERT` trong transaction `BEGIN TRANSACTION` / `ROLLBACK` / `COMMIT`.`

## Suggested Fix
- Validate toàn bộ `rows` trước; nếu `errors.length > 0` trả về HTTP 400 với `inserted: 0` và mảng `errors`. Bọc lệnh insert trong SQLite transaction để rollback khi có lỗi DB.

## Impact
- Gây dữ liệu bán phần (partial import), khiến admin khó đối soát hoặc bị trùng lặp dữ liệu khi import lại file đã sửa. *(Chỉ kiểm chứng trên môi trường local cô lập phục vụ bài tập kiểm thử.)*

## Evidence & References
- **Primary Run:** `../../reports/newman/2026-11-20T18-23-41-107Z/suite.json`, `case-results.json`, `database-checks.json`
- **Independent Reproduction:** `../../reports/newman/2026-11-20T18-08-37-483Z/suite.json`, `case-results.json`, `../../reproduction-console.log`
- **Screenshot:** `NEEDS_EVIDENCE` *(Sinh viên đính kèm ảnh chụp Postman UI thật trước khi publish)*
- **GitHub Issue URL:** `NEEDS_EVIDENCE` *(Chưa publish — cần tài khoản GitHub của sinh viên)*

> **GitHub Issue Draft:** Gắn screenshot Postman UI thật vào mục Evidence trước khi nhấn Submit New Issue.
