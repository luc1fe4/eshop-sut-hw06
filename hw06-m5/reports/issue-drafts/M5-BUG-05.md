# M5-BUG-05 — Broken Function Level Authorization: Tài khoản user thường vẫn import được sản phẩm Admin

- **Feature:** FR16 (`POST /api/admin/import-products`)
- **Severity / Priority:** High / P1 *(AI đề xuất, chờ sinh viên duyệt)*
- **Status:** Local Confirmed / `PENDING_HUMAN_REVIEW`
- **Reproduced Case(s):** `M5-FR16-TC007` (liên quan: M5-FR16-TC007)
- **Environment:** Node 22.17.1, Express 5.2.1, SQLite 3, bản copy cô lập của `backend/`, `http://127.0.0.1:3000`, `X-Student-Id: 23120330`

## Preconditions
1. Khởi chạy môi trường cô lập bằng `node scripts/postman-session.cjs` (từ thư mục `hw06-m5`).
2. Import `postman/collection.json` và `.runtime/local.environment.json` (fixtures: users A=101, B=102, C=103, admin=104; orders 201–205).

## Steps to Reproduce
1. Gửi request tối giản dưới đây bằng Postman hoặc cURL:
```bash
curl -X POST http://127.0.0.1:3000/api/admin/import-products -H "X-Student-Id: 23120330" -H "Authorization: Bearer <otherUserToken>" -H "Content-Type: application/json" -d '{"products": [{"name": "M5-FR16-TC007-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}'
```
2. Kiểm tra HTTP status, JSON response body và đối chiếu trạng thái dữ liệu qua `GET /api/users/me` (với FR-04) hoặc `database-checks.json` (với FR-16).

```json
{
  "method": "POST",
  "url": "http://127.0.0.1:3000/api/admin/import-products",
  "headers": {
    "X-Student-Id": "23120330",
    "Authorization": "Bearer <local otherUserToken>"
  },
  "body": {
    "products": [
      {
        "name": "M5-FR16-TC007-0-M5_IMPORT",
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
- **Nguồn đặc tả:** api_specification.md §6 (yêu cầu tài khoản có quyền Admin); README.md FR-12 & SEC-03.
- **Hành vi mong đợi:** Tài khoản có `role="user"` gọi POST /api/admin/import-products phải bị từ chối (HTTP 403) và không ghi dòng nào vào bảng products.

## Actual Result
- User B (id=102, role="user") gửi POST /api/admin/import-products nhận HTTP 200 với `inserted: 1`; kiểm tra SQLite sidecar xác nhận 1 bản ghi mới đã được thêm vào bảng products.

## Root Cause Analysis
- `backend/server.js:199 — Route chỉ gắn `authenticateToken` để kiểm tra đăng nhập mà không kiểm tra `req.user.role === "admin"`.`

## Suggested Fix
- Bổ sung middleware `requireAdmin` kiểm tra `if (req.user.role !== "admin") return res.status(403).json({ error: "Admin access required" });`.

## Impact
- Lỗ hổng phân quyền chức năng (OWASP API5:2023 BFLA): người dùng thường có thể chèn dữ liệu sản phẩm trái phép vào hệ thống. *(Chỉ kiểm chứng trên môi trường local cô lập phục vụ bài tập kiểm thử.)*

## Evidence & References
- **Primary Run:** `../../reports/newman/2026-11-20T18-23-41-107Z/suite.json`, `case-results.json`, `database-checks.json`
- **Independent Reproduction:** `../../reports/newman/2026-11-20T18-08-37-483Z/suite.json`, `case-results.json`, `../../reproduction-console.log`
- **Screenshot:** `NEEDS_EVIDENCE` *(Sinh viên đính kèm ảnh chụp Postman UI thật trước khi publish)*
- **GitHub Issue URL:** `NEEDS_EVIDENCE` *(Chưa publish — cần tài khoản GitHub của sinh viên)*

> **GitHub Issue Draft:** Gắn screenshot Postman UI thật vào mục Evidence trước khi nhấn Submit New Issue.
