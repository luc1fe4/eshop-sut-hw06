# Bug Report — HW06 M5 (Local Confirmed, Screenshots & GitHub Issues Pending)

> **Tổng số lỗi phát hiện & tái lập:** **8 lỗi thật** trên SUT (7 lỗi business/security fail trực tiếp trong Newman + SQLite sidecar, và 1 lỗi bảo mật rò rỉ dữ liệu nhạy cảm `M5-BUG-08` phát hiện qua diagnostic & code review).
> **Lưu ý:** Severity/Priority do AI đề xuất, chờ sinh viên duyệt. Screenshot Postman UI thật và URL GitHub Issue giữ trạng thái `NEEDS_EVIDENCE` cho tới khi sinh viên chụp màn hình thật và publish lên GitHub.

## Bảng tổng hợp lỗi (Bug Summary)

| Bug ID | Feature | Endpoint | Tiêu đề lỗi | Severity | Priority | Case tái lập | Root Cause (`backend/server.js`) | GitHub Issue |
|---|---|---|---|---|---|---|---|---|
| [M5-BUG-01](bugs/M5-BUG-01.md) | FR04 | `PUT /api/users/me` | Số điện thoại không hợp lệ vẫn được lưu khi cập nhật hồ sơ | Medium | P2 | `M5-FR04-TC019` | `backend/server.js:118-135` | `NEEDS_EVIDENCE` |
| [M5-BUG-02](bugs/M5-BUG-02.md) | FR04 | `PUT /api/users/me` | Mass Assignment / Leo thang đặc quyền: User tự đổi role thành admin qua PUT /api/users/me | Critical | P1 | `M5-FR04-TC032` | `backend/server.js:119,124-127` | `NEEDS_EVIDENCE` |
| [M5-BUG-03](bugs/M5-BUG-03.md) | FR11 | `GET /api/orders/:id` | Thiếu xác thực JWT tại endpoint chi tiết đơn hàng GET /api/orders/:id | High | P1 | `M5-FR11-TC008` | `backend/server.js:344-349` | `NEEDS_EVIDENCE` |
| [M5-BUG-04](bugs/M5-BUG-04.md) | FR11 | `GET /api/orders/:id` | Lỗ hổng IDOR (Broken Object Level Authorization): User xem được đơn hàng của người khác | High | P1 | `M5-FR11-TC017` | `backend/server.js:345` | `NEEDS_EVIDENCE` |
| [M5-BUG-05](bugs/M5-BUG-05.md) | FR16 | `POST /api/admin/import-products` | Broken Function Level Authorization: Tài khoản user thường vẫn import được sản phẩm Admin | High | P1 | `M5-FR16-TC007` | `backend/server.js:199` | `NEEDS_EVIDENCE` |
| [M5-BUG-06](bugs/M5-BUG-06.md) | FR16 | `POST /api/admin/import-products` | Thiếu kiểm tra miền giá trị price > 0 khi import sản phẩm | Medium | P2 | `M5-FR16-TC008` | `backend/server.js:213-220` | `NEEDS_EVIDENCE` |
| [M5-BUG-07](bugs/M5-BUG-07.md) | FR16 | `POST /api/admin/import-products` | Vi phạm tính toàn vẹn giao dịch (All-or-Nothing Rollback) khi batch import có dòng lỗi | High | P1 | `M5-FR16-TC026` | `backend/server.js:209-240` | `NEEDS_EVIDENCE` |
| [M5-BUG-08](bugs/M5-BUG-08.md) | FR04 | `GET /api/users/me` | Rò rỉ dữ liệu nhạy cảm (Sensitive Data Exposure): GET /api/users/me trả về password plaintext và reset_token | High | P1 | `M5-FR04-TC001` | `backend/server.js:113` | `NEEDS_EVIDENCE` |

## Chi tiết tóm tắt từng lỗi

### M5-BUG-01 — Số điện thoại không hợp lệ vẫn được lưu khi cập nhật hồ sơ

- **Actual:** PUT /api/users/me với phone="012345678" (9 chữ số) trả về HTTP 200 {"message":"Profile updated"}, và GET /api/users/me sau đó xác nhận phone đã bị ghi đè thành "012345678".
- **Expected:** README.md FR-04: Số điện thoại phải bắt đầu bằng số 0, gồm 10–11 chữ số.
- **Root cause:** `backend/server.js:118-135 — Route PUT /api/users/me không kiểm tra định dạng regex /^0\d{9,10}$/ cho trường phone trước khi thực thi câu lệnh SQL UPDATE.`
- **Chi tiết & Issue Draft:** `reports/bugs/M5-BUG-01.md` | `reports/issue-drafts/M5-BUG-01.md` | Screenshot & Issue URL: `NEEDS_EVIDENCE`.

### M5-BUG-02 — Mass Assignment / Leo thang đặc quyền: User tự đổi role thành admin qua PUT /api/users/me

- **Actual:** User A (id=101, role="user") gửi PUT /api/users/me kèm "role":"admin" nhận HTTP 200; gọi lại GET /api/users/me xác nhận role trong DB đã đổi thành "admin". (Lưu ý: token JWT cũ không tự đổi payload, nhưng lần đăng nhập tiếp theo sẽ cấp JWT quyền admin.)
- **Expected:** README.md FR-04 & SEC-06; api_specification.md §2.2 (chỉ cho phép cập nhật thông tin cá nhân cơ bản).
- **Root cause:** `backend/server.js:119,124-127 — Code destructure trực tiếp `role` từ `req.body` và nối `", role = ?"` vào câu lệnh UPDATE.`
- **Chi tiết & Issue Draft:** `reports/bugs/M5-BUG-02.md` | `reports/issue-drafts/M5-BUG-02.md` | Screenshot & Issue URL: `NEEDS_EVIDENCE`.

### M5-BUG-03 — Thiếu xác thực JWT tại endpoint chi tiết đơn hàng GET /api/orders/:id

- **Actual:** Request ẩn danh (không có Header Authorization) gửi GET /api/orders/201 vẫn nhận HTTP 200 kèm toàn bộ thông tin đơn hàng id=201 của user_id=101.
- **Expected:** api_specification.md §4 (Yêu cầu Header Authorization: Bearer <token>); README.md SEC-02.
- **Root cause:** `backend/server.js:344-349 — Khai báo `app.get("/api/orders/:id", ...)` bị thiếu middleware `authenticateToken`.`
- **Chi tiết & Issue Draft:** `reports/bugs/M5-BUG-03.md` | `reports/issue-drafts/M5-BUG-03.md` | Screenshot & Issue URL: `NEEDS_EVIDENCE`.

### M5-BUG-04 — Lỗ hổng IDOR (Broken Object Level Authorization): User xem được đơn hàng của người khác

- **Actual:** User A (token user_id=101) gọi GET /api/orders/203 nhận HTTP 200 kèm đầy đủ thông tin đơn hàng thuộc user_id=102.
- **Expected:** README.md FR-11: Người dùng chỉ được phép xem lịch sử và chi tiết đơn hàng của chính mình.
- **Root cause:** `backend/server.js:345 — Câu truy vấn `SELECT * FROM orders WHERE id = ?` không ràng buộc điều kiện `AND user_id = ?` (so sánh với `req.user.id`).`
- **Chi tiết & Issue Draft:** `reports/bugs/M5-BUG-04.md` | `reports/issue-drafts/M5-BUG-04.md` | Screenshot & Issue URL: `NEEDS_EVIDENCE`.

### M5-BUG-05 — Broken Function Level Authorization: Tài khoản user thường vẫn import được sản phẩm Admin

- **Actual:** User B (id=102, role="user") gửi POST /api/admin/import-products nhận HTTP 200 với `inserted: 1`; kiểm tra SQLite sidecar xác nhận 1 bản ghi mới đã được thêm vào bảng products.
- **Expected:** api_specification.md §6 (yêu cầu tài khoản có quyền Admin); README.md FR-12 & SEC-03.
- **Root cause:** `backend/server.js:199 — Route chỉ gắn `authenticateToken` để kiểm tra đăng nhập mà không kiểm tra `req.user.role === "admin"`.`
- **Chi tiết & Issue Draft:** `reports/bugs/M5-BUG-05.md` | `reports/issue-drafts/M5-BUG-05.md` | Screenshot & Issue URL: `NEEDS_EVIDENCE`.

### M5-BUG-06 — Thiếu kiểm tra miền giá trị price > 0 khi import sản phẩm

- **Actual:** POST /api/admin/import-products với `price: 0` trả về HTTP 200 (`inserted: 1`); SQLite sidecar xác nhận sản phẩm với `price = 0` đã được lưu. Tương tự với giá âm, chuỗi chữ và null.
- **Expected:** README.md FR-16: Giá sản phẩm (`price`) phải lớn hơn 0.
- **Root cause:** `backend/server.js:213-220 — Vòng lặp chỉ kiểm tra `if (!row.name)` mà không kiểm tra `typeof row.price === "number" && Number.isFinite(row.price) && row.price > 0`.`
- **Chi tiết & Issue Draft:** `reports/bugs/M5-BUG-06.md` | `reports/issue-drafts/M5-BUG-06.md` | Screenshot & Issue URL: `NEEDS_EVIDENCE`.

### M5-BUG-07 — Vi phạm tính toàn vẹn giao dịch (All-or-Nothing Rollback) khi batch import có dòng lỗi

- **Actual:** POST batch gồm 1 dòng hợp lệ + 1 dòng thiếu `name` trả về HTTP 200 với `inserted: 1` và `errors` có 1 phần tử; SQLite sidecar xác nhận dòng hợp lệ đã bị commit một phần (partial commit).
- **Expected:** README.md FR-16: Nếu có dòng không hợp lệ, rollback toàn bộ batch (all-or-nothing) và báo chi tiết lỗi.
- **Root cause:** `backend/server.js:209-240 — Code không kiểm tra trước toàn bộ mảng `rows` và không bọc quá trình `INSERT` trong transaction `BEGIN TRANSACTION` / `ROLLBACK` / `COMMIT`.`
- **Chi tiết & Issue Draft:** `reports/bugs/M5-BUG-07.md` | `reports/issue-drafts/M5-BUG-07.md` | Screenshot & Issue URL: `NEEDS_EVIDENCE`.

### M5-BUG-08 — Rò rỉ dữ liệu nhạy cảm (Sensitive Data Exposure): GET /api/users/me trả về password plaintext và reset_token

- **Actual:** GET /api/users/me trả về toàn bộ cột của bảng `users`, bao gồm trường `password` ở dạng plaintext và `reset_token` (ghi nhận trực tiếp trong Newman console diagnostic: `Sensitive field diagnostic: password,reset_token`).
- **Expected:** api_specification.md §2.1 & README.md FR-04 / SEC-01 (không để lộ mật khẩu và token khôi phục ra response API).
- **Root cause:** `backend/server.js:113 — Sử dụng `SELECT * FROM users WHERE id = ?` và trả trực tiếp object `user` qua `res.json(user)` mà không loại bỏ trường nhạy cảm.`
- **Chi tiết & Issue Draft:** `reports/bugs/M5-BUG-08.md` | `reports/issue-drafts/M5-BUG-08.md` | Screenshot & Issue URL: `NEEDS_EVIDENCE`.
