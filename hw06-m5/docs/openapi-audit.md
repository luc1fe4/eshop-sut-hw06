# OpenAPI Specification Audit (`docs/openapi.yaml`)

> **Mục đích:** Theo yêu cầu §14 của `2026.HW06.API Testing_En.pdf` (*"Optionally, the API specification converted to OpenAPI (`.yaml` / `.json`); if AI-generated, audit it as well"*), tài liệu này kiểm định tệp `docs/openapi.yaml` đối chiếu giữa `api_specification.md`, `README.md` (SRS) và `backend/server.js`.
> **Trạng thái:** AI_DRAFT / PENDING_HUMAN_REVIEW (sinh viên cần kiểm tra và xác nhận trước khi nộp).

## 1. Bảng đối chiếu kiểm định (Audit Matrix)

| Hạng mục | Nguồn gốc | Phát hiện khi chuyển sang OpenAPI 3.0.3 | Phân loại | Cách xử lý trong `openapi.yaml` |
|---|---|---|---|---|
| **Response schemas cho FR-04, FR-11, FR-16** | `api_specification.md` §2, §4, §6.3 | Spec gốc chỉ nêu mô tả bằng lời, **không cung cấp exact JSON schema** hay đầy đủ danh sách trường trả về. | `INCOMPLETE` | Định nghĩa minimum derived schema từ SRS + SQLite schema (`UserProfile`, `Order`, `ProductImportResponse`) và ghi chú rõ ràng. |
| **HTTP error status codes (400 / 401 / 403 / 404 / 422)** | `api_specification.md` | Spec gốc không quy định mã lỗi chuẩn cho từng tình huống thất bại (thiếu token, token sai, sai định dạng phone, IDOR, role thường gọi admin). | `UNSPECIFIED` | Khai báo `400`/`401`/`403`/`404` kèm chú thích đây là implementation baseline hoặc contract-derived; không tự bịa mã `422`. |
| **Sensitive Data Exposure tại `GET /api/users/me`** | `backend/server.js:112-116` | Implementation chạy `SELECT * FROM users` nên trả cả `password` và `reset_token` về client. | `CONFLICTING` (Bug `M5-BUG-08`) | Không đưa `password`/`reset_token` vào `UserProfile` schema; ghi `AUDIT NOTE` cảnh báo lỗi rò rỉ dữ liệu nhạy cảm. |
| **Mass Assignment `role` tại `PUT /api/users/me`** | `api_specification.md` §2.2, `README.md` FR-04/SEC-06, `backend/server.js:118-135` | Spec chỉ cho phép cập nhật `name`, `shipping_address`, `phone`, nhưng backend nhận thêm `role` từ `req.body`. | `CONFLICTING` (Bug `M5-BUG-02`) | Đặt `additionalProperties: false` trong `ProfileUpdateRequest` để phản ánh đúng contract bảo mật. |
| **Missing Auth & IDOR tại `GET /api/orders/{id}`** | `api_specification.md` §4, `backend/server.js:344-349` | Spec §4 quy định toàn bộ nhóm Cart & Orders yêu cầu `Bearer <token>` và FR-11 chỉ cho xem đơn của mình, nhưng route thực tế không gắn `authenticateToken` và không kiểm `user_id`. | `CONFLICTING` (Bugs `M5-BUG-03`, `M5-BUG-04`) | Gắn `security: [BearerAuth]` và ghi chú lỗi thực tế trong `description`. |
| **Admin RBAC, `price > 0`, Atomic Rollback tại `POST /api/admin/import-products`** | `api_specification.md` §6.3, `README.md` FR-16/SEC-03, `backend/server.js:199-241` | Spec yêu cầu quyền Admin, `price > 0` và rollback toàn bộ batch khi có dòng lỗi; backend chỉ kiểm `authenticateToken` và `row.name`. | `CONFLICTING` (Bugs `M5-BUG-05`, `M5-BUG-06`, `M5-BUG-07`) | Đặt `exclusiveMinimum: 0` cho `price`, `minLength: 1` cho `name`, và ghi chú 3 lỗi thực tế trong `description`. |
| **Chính sách optional/null và maxLength** | `README.md` FR-04, FR-16 | Không quy định `phone`/`shipping_address` có cho phép `null`/`""`, độ dài tối đa của `name`, hay giới hạn số dòng import. | `UNSPECIFIED` | Không tự bịa `maxLength` hoặc `maxItems`; ánh xạ sang 28 test cases `BLOCKED` trong bộ kiểm thử. |
| **Header `X-Student-Id`** | `2026.HW06.API Testing_En.pdf` §6.4 & §11 | Yêu cầu học thuật bắt buộc trên mọi request (không có trong `api_specification.md` gốc). | `ADDED_FOR_HW06` | Khai báo component parameter `StudentIdHeader` (`required: true`, `pattern: '^\d+$'`) trên tất cả 5 endpoints thuộc M5. |

## 2. Kết luận kiểm định OpenAPI

- Tệp `docs/openapi.yaml` tuân thủ cấu trúc OpenAPI 3.0.3, có thể import trực tiếp vào Postman / Swagger Editor để sinh Mock Server hoặc đối chiếu schema.
- Mọi khác biệt giữa tài liệu đặc tả (`api_specification.md` + `README.md`) và mã nguồn thực thi (`backend/server.js`) đã được tách bạch rõ, không trộn lẫn hành vi lỗi của implementation vào contract mong đợi.
