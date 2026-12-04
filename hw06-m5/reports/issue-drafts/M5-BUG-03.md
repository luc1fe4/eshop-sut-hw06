# M5-BUG-03 — Thiếu xác thực JWT tại endpoint chi tiết đơn hàng GET /api/orders/:id

- **Feature:** FR11 (`GET /api/orders/:id`)
- **Severity / Priority:** High / P1 *(AI đề xuất, chờ sinh viên duyệt)*
- **Status:** Local Confirmed / `PENDING_HUMAN_REVIEW`
- **Reproduced Case(s):** `M5-FR11-TC008` (liên quan: M5-FR11-TC008..TC011 (4 cases: missing/invalid/expired/tampered JWT))
- **Environment:** Node 22.17.1, Express 5.2.1, SQLite 3, bản copy cô lập của `backend/`, `http://127.0.0.1:3000`, `X-Student-Id: 23120330`

## Preconditions
1. Khởi chạy môi trường cô lập bằng `node scripts/postman-session.cjs` (từ thư mục `hw06-m5`).
2. Import `postman/collection.json` và `.runtime/local.environment.json` (fixtures: users A=101, B=102, C=103, admin=104; orders 201–205).

## Steps to Reproduce
1. Gửi request tối giản dưới đây bằng Postman hoặc cURL:
```bash
curl -X GET http://127.0.0.1:3000/api/orders/201 -H "X-Student-Id: 23120330"
```
2. Kiểm tra HTTP status, JSON response body và đối chiếu trạng thái dữ liệu qua `GET /api/users/me` (với FR-04) hoặc `database-checks.json` (với FR-16).

```json
{
  "method": "GET",
  "url": "http://127.0.0.1:3000/api/orders/201",
  "headers": {
    "X-Student-Id": "23120330",
    "Authorization": "<absent>"
  },
  "body": null
}
```

## Expected Result
- **Nguồn đặc tả:** api_specification.md §4 (Yêu cầu Header Authorization: Bearer <token>); README.md SEC-02.
- **Hành vi mong đợi:** Request không có JWT hoặc JWT không hợp lệ phải bị từ chối (HTTP 401/403) và không trả về dữ liệu đơn hàng.

## Actual Result
- Request ẩn danh (không có Header Authorization) gửi GET /api/orders/201 vẫn nhận HTTP 200 kèm toàn bộ thông tin đơn hàng id=201 của user_id=101.

## Root Cause Analysis
- `backend/server.js:344-349 — Khai báo `app.get("/api/orders/:id", ...)` bị thiếu middleware `authenticateToken`.`

## Suggested Fix
- Gắn middleware `authenticateToken` vào route: `app.get("/api/orders/:id", authenticateToken, ...)`.

## Impact
- Người dùng chưa đăng nhập có thể truy cập trái phép thông tin đơn hàng và địa chỉ giao hàng của bất kỳ khách hàng nào. *(Chỉ kiểm chứng trên môi trường local cô lập phục vụ bài tập kiểm thử.)*

## Evidence & References
- **Primary Run:** `../../reports/newman/2026-11-20T18-23-41-107Z/suite.json`, `case-results.json`, `database-checks.json`
- **Independent Reproduction:** `../../reports/newman/2026-11-20T18-08-37-483Z/suite.json`, `case-results.json`, `../../reproduction-console.log`
- **Screenshot:** `NEEDS_EVIDENCE` *(Sinh viên đính kèm ảnh chụp Postman UI thật trước khi publish)*
- **GitHub Issue URL:** `NEEDS_EVIDENCE` *(Chưa publish — cần tài khoản GitHub của sinh viên)*

> **GitHub Issue Draft:** Gắn screenshot Postman UI thật vào mục Evidence trước khi nhấn Submit New Issue.
