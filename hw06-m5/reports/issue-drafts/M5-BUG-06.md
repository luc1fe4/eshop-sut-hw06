# M5-BUG-06 — Thiếu kiểm tra miền giá trị price > 0 khi import sản phẩm

- **Feature:** FR16 (`POST /api/admin/import-products`)
- **Severity / Priority:** Medium / P2 *(AI đề xuất, chờ sinh viên duyệt)*
- **Status:** Local Confirmed / `PENDING_HUMAN_REVIEW`
- **Reproduced Case(s):** `M5-FR16-TC008` (liên quan: M5-FR16-TC008..TC011 (price = 0, -1, "abc", null))
- **Environment:** Node 22.17.1, Express 5.2.1, SQLite 3, bản copy cô lập của `backend/`, `http://127.0.0.1:3000`, `X-Student-Id: 23120330`

## Preconditions
1. Khởi chạy môi trường cô lập bằng `node scripts/postman-session.cjs` (từ thư mục `hw06-m5`).
2. Import `postman/collection.json` và `.runtime/local.environment.json` (fixtures: users A=101, B=102, C=103, admin=104; orders 201–205).

## Steps to Reproduce
1. Gửi request tối giản dưới đây bằng Postman hoặc cURL:
```bash
curl -X POST http://127.0.0.1:3000/api/admin/import-products -H "X-Student-Id: 23120330" -H "Authorization: Bearer <adminToken>" -H "Content-Type: application/json" -d '{"products": [{"name": "M5-FR16-TC008-0-M5_IMPORT", "price": 0, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}'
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
        "name": "M5-FR16-TC008-0-M5_IMPORT",
        "price": 0,
        "description": "Mô tả",
        "imageUrl": "",
        "category_id": 1
      }
    ]
  }
}
```

## Expected Result
- **Nguồn đặc tả:** README.md FR-16: Giá sản phẩm (`price`) phải lớn hơn 0.
- **Hành vi mong đợi:** Các dòng có `price <= 0`, chuỗi không phải số hoặc `null` phải bị từ chối và không được ghi vào database.

## Actual Result
- POST /api/admin/import-products với `price: 0` trả về HTTP 200 (`inserted: 1`); SQLite sidecar xác nhận sản phẩm với `price = 0` đã được lưu. Tương tự với giá âm, chuỗi chữ và null.

## Root Cause Analysis
- `backend/server.js:213-220 — Vòng lặp chỉ kiểm tra `if (!row.name)` mà không kiểm tra `typeof row.price === "number" && Number.isFinite(row.price) && row.price > 0`.`

## Suggested Fix
- Kiểm tra nghiêm ngặt `const p = Number(row.price); if (!Number.isFinite(p) || p <= 0)` trước khi thêm vào batch.

## Impact
- Cho phép tạo sản phẩm giá 0đ, giá âm hoặc sai kiểu dữ liệu, làm sai lệch tính toán giỏ hàng và doanh thu. *(Chỉ kiểm chứng trên môi trường local cô lập phục vụ bài tập kiểm thử.)*

## Evidence & References
- **Primary Run:** `../../reports/newman/2026-11-20T18-23-41-107Z/suite.json`, `case-results.json`, `database-checks.json`
- **Independent Reproduction:** `../../reports/newman/2026-11-20T18-08-37-483Z/suite.json`, `case-results.json`, `../../reproduction-console.log`
- **Screenshot:** `NEEDS_EVIDENCE` *(Sinh viên đính kèm ảnh chụp Postman UI thật trước khi publish)*
- **GitHub Issue URL:** `NEEDS_EVIDENCE` *(Chưa publish — cần tài khoản GitHub của sinh viên)*

> **GitHub Issue Draft:** Gắn screenshot Postman UI thật vào mục Evidence trước khi nhấn Submit New Issue.
