# FR16 — A-input-output

AI_DRAFT / PENDING_HUMAN_REVIEW

POST /api/admin/import-products nhận application/json {products:[{name,price,description,imageUrl,category_id}]}; frontend upload CSV parse trước. Không multipart field. Admin JWT. name nonempty, price >0; rollback toàn bộ nếu một dòng lỗi.

Nguồn: README.md §§FR-04,FR-11,FR-12,FR-16,SEC; api_specification.md §§2,4,6; backend/server.js; backend/database.js.
