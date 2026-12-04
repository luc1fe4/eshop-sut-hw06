# 00 — Repository audit

Trạng thái: EXECUTED (kiểm tra read-only); nội dung AI_DRAFT / PENDING_HUMAN_REVIEW.

## Nguồn và phạm vi

Đã đọc PDF `2026.HW06.API Testing_En.pdf` (8 trang), không tìm thấy file có suffix `(7)`. Chưa thể khẳng định hai bản giống nhau. PDF trang 3–5 xác nhận 3 nhóm feature, target ≥35 case/nhóm, human audit, ≥5 case tự viết/nhóm, Newman, CI hai kết quả; trang 6–8 quy định evidence, critique, Git log và package. Không có AGENTS.md trong checkout hoặc các thư mục cha kiểm tra được. Không có SRS.md riêng; README.md có tiêu đề System Requirements Specification, version 2.0 ngày 2026-05-14. SEC nằm ở README §9, không ở api_specification.md như PDF nói.

Repository nguồn https://github.com/ttbhanh/eshop-sut đã truy cập read-only. Thư mục local là source export, không có .git: git status/branch/remote/log đều trả `fatal: not a git repository`. Không suy đoán local bằng một commit upstream. Không init một lịch sử mới để thay thế lịch sử thiếu. Branch và meaningful commits hiện BLOCKED; cần đưa artifacts vào clone/fork thực của sinh viên.

## Kiến trúc và dependency

Backend Node CommonJS / Express 5 / body-parser / JWT / sqlite3, server.js nguyên khối, port hardcoded 3000; DB SQLite cục bộ. Web và admin React/Vite/Tailwind, mobile Expo. Không cần khởi động UI cho API suite. Không có migration framework, CI/Postman/Newman artifacts ban đầu. backend/test_profile.js là script cũ, không sửa/chạy vì có thể tác động DB gốc. backend package không có start script; chạy `node server.js`, npm test chỉ in lỗi placeholder. Node đã kiểm tra v22.17.1, npm10.9.2, Python3.14.4. Dependency test cài riêng trong hw06-m5; package-lock khóa graph.

## Endpoint M5 thực tế

| FR | Method/path | Middleware/input | State |
|---|---|---|---|
|04|GET /api/users/me|authenticateToken; SELECT * users|read|
|04|PUT /api/users/me|authenticateToken; name,shipping_address,phone,role|UPDATE own id from JWT|
|11|GET /api/orders/my-orders|authenticateToken|WHERE user_id JWT; id DESC|
|11|GET /api/orders/:id|không middleware|SELECT theo id, không owner|
|16|POST /api/admin/import-products|authenticateToken, không admin guard; JSON products[]|stmt INSERT từng dòng, không transaction|

## Fixture và môi trường

Chỉ loopback http://127.0.0.1:3000, JWT white-box được ký từ secret có sẵn trong source, không kiểm thử login. DB fixture có A101/B102/C103/admin104, orders201–205 nhiều chủ/trạng thái. Không gọi registration/checkout/product CRUD để tạo fixture. Mỗi run copy nguyên server.js/database.js vào `.runtime/<timestamp>`; sqlite mới chỉ trong thư mục đó. Harness không đổi backend/source/database gốc. Port đã có dịch vụ thì BLOCKED, không kill tiến trình người dùng. Setup và cleanup ở harness, Postman folders setup/cleanup để trống có giải thích.

## Rủi ro và sai khác

1. `database.js` DROP tất cả bảng ngay khi require, khác setup guide nói chỉ seed lần đầu. Không chạy backend gốc.
2. PUT cho sửa role, không validate phone: trái FR04/SEC06.
3. Detail không JWT/owner: trái API spec §4, FR11, SEC02.
4. Import không role guard: trái spec §6/FR12/SEC03.
5. Import không validate price/transaction: trái FR16; missing-name batch bị partial commit.
6. JSON import hoàn toàn phù hợp api_specification §6.3. CSV upload thuộc frontend, không phát minh multipart field. Frontend split(',') không RFC4180, chỉ static finding chưa có browser reproduction.
7. Exact success/error schemas và nhiều HTTP codes chưa được đặc tả; dùng minimum derived schema có ghi nhãn, không khẳng định exact-spec validation.
8. GET profile trả password/reset_token: observation exposure, không mở rộng FR01/password-storage audit.

## Giữ nguyên / blockers

Giữ nguyên toàn bộ backend, frontend, database, spec, PDF và test_profile.js; source hashes trước/sau được kiểm tra. Không xóa/reset DB. Git history/commit, human audit, 15 student cases, diagram, screenshots console/bugs, public issues và CI URLs còn thiếu. Không push/publish/submit. npm trong sandbox không resolve DNS registry; retry được phép ngoài sandbox thành công, chỉ dependency trong hw06-m5. PDF extraction ban đầu thiếu pymupdf rồi stdout cp1252 gây lỗi; dùng pypdf và UTF-8 thành công.
