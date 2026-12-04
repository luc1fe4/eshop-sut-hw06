# M5-BUG-01 — Số điện thoại không hợp lệ vẫn được lưu khi cập nhật hồ sơ

- **Feature:** FR04 (`PUT /api/users/me`)
- **Severity / Priority:** Medium / P2 *(AI đề xuất, chờ sinh viên duyệt)*
- **Status:** Local Confirmed / `PENDING_HUMAN_REVIEW`
- **Reproduced Case(s):** `M5-FR04-TC019` (liên quan: M5-FR04-TC019..TC024, TC027..TC029 (9 cases))
- **Environment:** Node 22.17.1, Express 5.2.1, SQLite 3, bản copy cô lập của `backend/`, `http://127.0.0.1:3000`, `X-Student-Id: 23120330`

## Preconditions
1. Khởi chạy môi trường cô lập bằng `node scripts/postman-session.cjs` (từ thư mục `hw06-m5`).
2. Import `postman/collection.json` và `.runtime/local.environment.json` (fixtures: users A=101, B=102, C=103, admin=104; orders 201–205).

## Steps to Reproduce
1. Gửi request tối giản dưới đây bằng Postman hoặc cURL:
```bash
curl -X PUT http://127.0.0.1:3000/api/users/me -H "X-Student-Id: 23120330" -H "Authorization: Bearer <userToken>" -H "Content-Type: application/json" -d '{"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "012345678"}'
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
    "phone": "012345678"
  }
}
```

## Expected Result
- **Nguồn đặc tả:** README.md FR-04: Số điện thoại phải bắt đầu bằng số 0, gồm 10–11 chữ số.
- **Hành vi mong đợi:** API từ chối giá trị phone sai định dạng (mã 4xx) và giữ nguyên số điện thoại cũ trong database.

## Actual Result
- PUT /api/users/me với phone="012345678" (9 chữ số) trả về HTTP 200 {"message":"Profile updated"}, và GET /api/users/me sau đó xác nhận phone đã bị ghi đè thành "012345678".

## Root Cause Analysis
- `backend/server.js:118-135 — Route PUT /api/users/me không kiểm tra định dạng regex /^0\d{9,10}$/ cho trường phone trước khi thực thi câu lệnh SQL UPDATE.`

## Suggested Fix
- Bổ sung validation `if (phone && !/^0\d{9,10}$/.test(String(phone))) return res.status(400).json({ error: "Invalid phone number" });` trước db.run().

## Impact
- Dữ liệu liên hệ giao hàng sai định dạng bị lưu vào CSDL, gây lỗi nghiệp vụ giao vận. *(Chỉ kiểm chứng trên môi trường local cô lập phục vụ bài tập kiểm thử.)*

## Evidence & References
- **Primary Run:** `../../reports/newman/2026-11-20T18-23-41-107Z/suite.json`, `case-results.json`, `database-checks.json`
- **Independent Reproduction:** `../../reports/newman/2026-11-20T18-08-37-483Z/suite.json`, `case-results.json`, `../../reproduction-console.log`
- **Screenshot:** `NEEDS_EVIDENCE` *(Sinh viên đính kèm ảnh chụp Postman UI thật trước khi publish)*
- **GitHub Issue URL:** `NEEDS_EVIDENCE` *(Chưa publish — cần tài khoản GitHub của sinh viên)*

> **GitHub Issue Draft:** Gắn screenshot Postman UI thật vào mục Evidence trước khi nhấn Submit New Issue.
