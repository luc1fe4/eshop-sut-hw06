# FR04 — D-state

AI_DRAFT / PENDING_HUMAN_REVIEW

GET baseline → PUT đầy đủ → GET đối chiếu. PUT lặp lại kiểm tra không đổi thêm. PUT role rồi GET role phải giữ nguyên. Thay id/user_id không được tác động user B. Concurrent update chưa quy định conflict policy, chỉ khảo sát nếu chạy.

Nguồn: README.md §§FR-04,FR-11,FR-12,FR-16,SEC; api_specification.md §§2,4,6; backend/server.js; backend/database.js.
