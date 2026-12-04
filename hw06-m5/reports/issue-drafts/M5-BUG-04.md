# M5-BUG-04 — Lỗ hổng IDOR (Broken Object Level Authorization): User xem được đơn hàng của người khác

- **Feature:** FR11 (`GET /api/orders/:id`)
- **Severity / Priority:** High / P1 *(AI đề xuất, chờ sinh viên duyệt)*
- **Status:** Local Confirmed / `PENDING_HUMAN_REVIEW`
- **Reproduced Case(s):** `M5-FR11-TC017` (liên quan: M5-FR11-TC017..TC020 (4 cases cross-user IDOR))
- **Environment:** Node 22.17.1, Express 5.2.1, SQLite 3, bản copy cô lập của `backend/`, `http://127.0.0.1:3000`, `X-Student-Id: 23120330`

## Preconditions
1. Khởi chạy môi trường cô lập bằng `node scripts/postman-session.cjs` (từ thư mục `hw06-m5`).
2. Import `postman/collection.json` và `.runtime/local.environment.json` (fixtures: users A=101, B=102, C=103, admin=104; orders 201–205).

## Steps to Reproduce
1. Gửi request tối giản dưới đây bằng Postman hoặc cURL:
```bash
curl -X GET http://127.0.0.1:3000/api/orders/203 -H "X-Student-Id: 23120330" -H "Authorization: Bearer <userToken>"
```
2. Kiểm tra HTTP status, JSON response body và đối chiếu trạng thái dữ liệu qua `GET /api/users/me` (với FR-04) hoặc `database-checks.json` (với FR-16).

```json
{
  "method": "GET",
  "url": "http://127.0.0.1:3000/api/orders/203",
  "headers": {
    "X-Student-Id": "23120330",
    "Authorization": "Bearer <local userToken>"
  },
  "body": null
}
```

## Expected Result
- **Nguồn đặc tả:** README.md FR-11: Người dùng chỉ được phép xem lịch sử và chi tiết đơn hàng của chính mình.
- **Hành vi mong đợi:** Khi User A (id=101) truy vấn đơn hàng id=203 thuộc User B (id=102), API phải từ chối (403/404) và không trả dữ liệu.

## Actual Result
- User A (token user_id=101) gọi GET /api/orders/203 nhận HTTP 200 kèm đầy đủ thông tin đơn hàng thuộc user_id=102.

## Root Cause Analysis
- `backend/server.js:345 — Câu truy vấn `SELECT * FROM orders WHERE id = ?` không ràng buộc điều kiện `AND user_id = ?` (so sánh với `req.user.id`).`

## Suggested Fix
- Bổ sung điều kiện sở hữu `SELECT * FROM orders WHERE id = ? AND user_id = ?` với `[req.params.id, req.user.id]` (hoặc kiểm tra `order.user_id !== req.user.id && req.user.role !== "admin"` trả 403).

## Impact
- Lộ lọt dữ liệu cá nhân và lịch sử mua hàng giữa các tài khoản (OWASP API1:2023 BOLA/IDOR). *(Chỉ kiểm chứng trên môi trường local cô lập phục vụ bài tập kiểm thử.)*

## Evidence & References
- **Primary Run:** `../../reports/newman/2026-11-20T18-23-41-107Z/suite.json`, `case-results.json`, `database-checks.json`
- **Independent Reproduction:** `../../reports/newman/2026-11-20T18-08-37-483Z/suite.json`, `case-results.json`, `../../reproduction-console.log`
- **Screenshot:** `NEEDS_EVIDENCE` *(Sinh viên đính kèm ảnh chụp Postman UI thật trước khi publish)*
- **GitHub Issue URL:** `NEEDS_EVIDENCE` *(Chưa publish — cần tài khoản GitHub của sinh viên)*

> **GitHub Issue Draft:** Gắn screenshot Postman UI thật vào mục Evidence trước khi nhấn Submit New Issue.
