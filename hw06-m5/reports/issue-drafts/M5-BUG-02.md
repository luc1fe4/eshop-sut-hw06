# M5-BUG-02 — Mass Assignment / Leo thang đặc quyền: User tự đổi role thành admin qua PUT /api/users/me

- **Feature:** FR04 (`PUT /api/users/me`)
- **Severity / Priority:** Critical / P1 *(AI đề xuất, chờ sinh viên duyệt)*
- **Status:** Local Confirmed / `PENDING_HUMAN_REVIEW`
- **Reproduced Case(s):** `M5-FR04-TC032` (liên quan: M5-FR04-TC032)
- **Environment:** Node 22.17.1, Express 5.2.1, SQLite 3, bản copy cô lập của `backend/`, `http://127.0.0.1:3000`, `X-Student-Id: 23120330`

## Preconditions
1. Khởi chạy môi trường cô lập bằng `node scripts/postman-session.cjs` (từ thư mục `hw06-m5`).
2. Import `postman/collection.json` và `.runtime/local.environment.json` (fixtures: users A=101, B=102, C=103, admin=104; orders 201–205).

## Steps to Reproduce
1. Gửi request tối giản dưới đây bằng Postman hoặc cURL:
```bash
curl -X PUT http://127.0.0.1:3000/api/users/me -H "X-Student-Id: 23120330" -H "Authorization: Bearer <userToken>" -H "Content-Type: application/json" -d '{"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678", "role": "admin"}'
```
2. Kiểm tra HTTP status, JSON response body và đối chiếu trạng thái dữ liệu qua `GET /api/users/me` (với FR-04) hoặc `database-checks.json` (với FR-16).

```json
{
  "method": "PUT",
  "url": "http://127.0.0.1:3000/api/users/me",
  "headers": {
    "X-Student-Id": "23120330",
    "Authorization": "Bearer <local userToken>"
  },
  "body": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678",
    "role": "admin"
  }
}
```

## Expected Result
- **Nguồn đặc tả:** README.md FR-04 & SEC-06; api_specification.md §2.2 (chỉ cho phép cập nhật thông tin cá nhân cơ bản).
- **Hành vi mong đợi:** Trường role phải bất biến (bị bỏ qua hoặc từ chối 4xx); giá trị role trong DB vẫn là "user".

## Actual Result
- User A (id=101, role="user") gửi PUT /api/users/me kèm "role":"admin" nhận HTTP 200; gọi lại GET /api/users/me xác nhận role trong DB đã đổi thành "admin". (Lưu ý: token JWT cũ không tự đổi payload, nhưng lần đăng nhập tiếp theo sẽ cấp JWT quyền admin.)

## Root Cause Analysis
- `backend/server.js:119,124-127 — Code destructure trực tiếp `role` từ `req.body` và nối `", role = ?"` vào câu lệnh UPDATE.`

## Suggested Fix
- Loại bỏ hoàn toàn `role` khỏi danh sách trường được phép cập nhật ở PUT /api/users/me (chỉ whitelist `name`, `shipping_address`, `phone`).

## Impact
- Lỗ hổng bảo mật nghiêm trọng (OWASP API6/Mass Assignment & Privilege Escalation): mọi tài khoản thường đều có thể tự nâng quyền lên Admin. *(Chỉ kiểm chứng trên môi trường local cô lập phục vụ bài tập kiểm thử.)*

## Evidence & References
- **Primary Run:** `../../reports/newman/2026-11-20T18-23-41-107Z/suite.json`, `case-results.json`, `database-checks.json`
- **Independent Reproduction:** `../../reports/newman/2026-11-20T18-08-37-483Z/suite.json`, `case-results.json`, `../../reproduction-console.log`
- **Screenshot:** `NEEDS_EVIDENCE` *(Sinh viên đính kèm ảnh chụp Postman UI thật trước khi publish)*
- **GitHub Issue URL:** `NEEDS_EVIDENCE` *(Chưa publish — cần tài khoản GitHub của sinh viên)*

> **GitHub Issue Draft:** Gắn screenshot Postman UI thật vào mục Evidence trước khi nhấn Submit New Issue.
