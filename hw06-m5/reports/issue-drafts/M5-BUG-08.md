# M5-BUG-08 — Rò rỉ dữ liệu nhạy cảm (Sensitive Data Exposure): GET /api/users/me trả về password plaintext và reset_token

- **Feature:** FR04 (`GET /api/users/me`)
- **Severity / Priority:** High / P1 *(AI đề xuất, chờ sinh viên duyệt)*
- **Status:** Local Confirmed / `PENDING_HUMAN_REVIEW`
- **Reproduced Case(s):** `M5-FR04-TC001` (liên quan: M5-FR04-TC001, TC002, TC003 (Sensitive field diagnostic: password, reset_token))
- **Environment:** Node 22.17.1, Express 5.2.1, SQLite 3, bản copy cô lập của `backend/`, `http://127.0.0.1:3000`, `X-Student-Id: 23120330`

## Preconditions
1. Khởi chạy môi trường cô lập bằng `node scripts/postman-session.cjs` (từ thư mục `hw06-m5`).
2. Import `postman/collection.json` và `.runtime/local.environment.json` (fixtures: users A=101, B=102, C=103, admin=104; orders 201–205).

## Steps to Reproduce
1. Gửi request tối giản dưới đây bằng Postman hoặc cURL:
```bash
curl -X GET http://127.0.0.1:3000/api/users/me -H "X-Student-Id: 23120330" -H "Authorization: Bearer <userToken>"
```
2. Kiểm tra HTTP status, JSON response body và đối chiếu trạng thái dữ liệu qua `GET /api/users/me` (với FR-04) hoặc `database-checks.json` (với FR-16).

```json
{
  "method": "GET",
  "url": "http://127.0.0.1:3000/api/users/me",
  "headers": {
    "X-Student-Id": "23120330",
    "Authorization": "Bearer <local userToken>"
  },
  "body": null
}
```

## Expected Result
- **Nguồn đặc tả:** api_specification.md §2.1 & README.md FR-04 / SEC-01 (không để lộ mật khẩu và token khôi phục ra response API).
- **Hành vi mong đợi:** Response của GET /api/users/me chỉ trả các trường hồ sơ an toàn (`id`, `name`, `email`, `role`, `phone`, `shipping_address`), tuyệt đối không chứa `password` hay `reset_token`.

## Actual Result
- GET /api/users/me trả về toàn bộ cột của bảng `users`, bao gồm trường `password` ở dạng plaintext và `reset_token` (ghi nhận trực tiếp trong Newman console diagnostic: `Sensitive field diagnostic: password,reset_token`).

## Root Cause Analysis
- `backend/server.js:113 — Sử dụng `SELECT * FROM users WHERE id = ?` và trả trực tiếp object `user` qua `res.json(user)` mà không loại bỏ trường nhạy cảm.`

## Suggested Fix
- Thay `SELECT *` bằng danh sách cột tường minh: `SELECT id, name, email, role, phone, shipping_address FROM users WHERE id = ?`.

## Impact
- Lộ mật khẩu dạng rõ và mã đặt lại mật khẩu qua API response (OWASP API3:2023 Excessive Data Exposure); rủi ro cao nếu bị lộ qua log, proxy hoặc XSS. *(Chỉ kiểm chứng trên môi trường local cô lập phục vụ bài tập kiểm thử.)*

## Evidence & References
- **Primary Run:** `../../reports/newman/2026-11-20T18-23-41-107Z/suite.json`, `case-results.json`, `database-checks.json`
- **Independent Reproduction:** `../../reports/newman/2026-11-20T18-08-37-483Z/suite.json`, `case-results.json`, `../../reproduction-console.log`
- **Screenshot:** `NEEDS_EVIDENCE` *(Sinh viên đính kèm ảnh chụp Postman UI thật trước khi publish)*
- **GitHub Issue URL:** `NEEDS_EVIDENCE` *(Chưa publish — cần tài khoản GitHub của sinh viên)*

> **GitHub Issue Draft:** Gắn screenshot Postman UI thật vào mục Evidence trước khi nhấn Submit New Issue.
