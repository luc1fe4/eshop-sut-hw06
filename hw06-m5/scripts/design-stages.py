"""Lưu đầu ra phân tích trước khi hợp nhất test cases. Không phải transcript."""
from pathlib import Path
import json, hashlib
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'hw06-m5'
def write(p, text):
    p = OUT / p
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding='utf-8')

stages = {
 'FR04': [
 ('A-input-output', 'GET/PUT /api/users/me; JWT; name, shipping_address, phone. Chỉ chủ hồ sơ; không sửa role. Phone string 0 + 9–10 chữ số. Output shape/status không được đặc tả đầy đủ; implementation GET SELECT * và PUT message. DB users.'),
 ('B-equivalence', 'JWT: hợp lệ/thiếu/sai/hết hạn. Phone: 10/11 digits hợp lệ, không bắt đầu 0, chữ, rỗng, null, number, array, object. Fields: editable/read-only/unknown. name/address null/Unicode/empty là UNSPECIFIED về validation.'),
 ('C-boundary', 'Phone length 9,10,11,12; đầu 0/khác 0. Không tự áp max name/address vì SRS không quy định. Body-parser default 100kb là IMPLEMENTATION_ONLY, không phải business requirement.'),
 ('D-state', 'GET baseline → PUT đầy đủ → GET đối chiếu. PUT lặp lại kiểm tra không đổi thêm. PUT role rồi GET role phải giữ nguyên. Thay id/user_id không được tác động user B. Concurrent update chưa quy định conflict policy, chỉ khảo sát nếu chạy.'),
 ('E-security', 'SEC-02 JWT; SEC-06 cấm role mutation; SEC-05 SQL binding review và payload local. SEC-01 chỉ kiểm tra exposure password như privacy probe, storage thuộc FR01 nên ngoài scope. SEC-04 không chứng minh được XSS chỉ bằng API. SEC-07 ngoài scope.'),
 ('F-schema', 'SPECIFIED: ba editable field, phone rule. IMPLEMENTATION_ONLY: users id/name/email/password/role/login_attempts/locked_until/reset_token/shipping_address/phone. Không nâng SELECT * thành schema đúng. Dùng schema tối thiểu như derived contract, privacy invariant tách riêng, thiếu exact schema được ghi rõ.')],
 'FR11': [
 ('A-input-output', 'GET /api/orders/my-orders và GET /api/orders/:id. JWT, ownership. Output mã/ngày/tổng/trạng thái. DB orders: id,user_id,total_amount,status,shipping_address,created_at. Pagination chưa quy định.'),
 ('B-equivalence', 'Users A có nhiều orders, B có riêng order, C trống. id: tồn tại own/foreign/nonexistent/malformed. Token hợp lệ/thiếu/sai/hết hạn. Năm trạng thái là fixture, không thực thi state-machine FR10.'),
 ('C-boundary', 'id 0,-1,1 và lớn hơn max fixture; numeric shape không được SRS giới hạn. Không gán 400 cho malformed id: exploratory. Pagination 0/1/negative là UNSPECIFIED, không tính như supported feature.'),
 ('D-state', 'Seed nhiều chủ → list → detail đối chiếu từng id/owner/amount/status. Hai GET phải không mutate. Fixture delivered/canceled phải tiếp tục nhìn được bởi owner. Không gọi cancel/status-change APIs.'),
 ('E-security', 'BOLA/IDOR: A đọc order B, anonymous detail, token lỗi. SEC-02 áp dụng; SEC-05 query bind :id. SEC-03 chỉ áp dụng admin import; SEC-06 profile; SEC-01/07 ngoài scope; SEC-04 UI rendering chưa kiểm chứng.'),
 ('F-schema', 'SRS quy định thông tin hiển thị, không exact JSON/schema. Derived minimum: id number, created_at string, total_amount number, status string; owner invariant user_id là implementation-grounded. Error 404 + error key chỉ IMPLEMENTATION_ONLY.')],
 'FR16': [
 ('A-input-output', 'POST /api/admin/import-products nhận application/json {products:[{name,price,description,imageUrl,category_id}]}; frontend upload CSV parse trước. Không multipart field. Admin JWT. name nonempty, price >0; rollback toàn bộ nếu một dòng lỗi.'),
 ('B-equivalence', 'Rows 1/n/0; products missing/null/wrong type; row missing name; price positive/zero/negative/nonnumeric/null. Roles admin/user/anonymous. CSV header, quoting, encoding là frontend adapter boundary, API không nhận file.'),
 ('C-boundary', 'price -1,0,0.01,1; >0 theo FR16. Row count 0/1/2 không có maximum business. Max name255 thuộc FR15, không tự áp FR16 khi chưa được làm rõ. UTF-8/BOM không có quy định encoding cụ thể.'),
 ('D-state', 'Valid batch insert count + DB rows. Valid+invalid batch phải 0 insert. Repeat/duplicates/idempotency chưa đặc tả. Mỗi request prefix TC riêng, database sao chép độc lập. Không sửa database gốc.'),
 ('E-security', 'SEC-02 auth; SEC-03 admin role; SEC-05 SQL parameters và payload literals. Formula strings lưu được không chứng minh execution/injection; SEC-04 chỉ UI. SEC-01/06/07 không trực tiếp áp dụng import.'),
 ('F-schema', 'Response inserted/errors/message chỉ IMPLEMENTATION_ONLY; SRS yêu cầu báo số thành công/lỗi và lý do, không HTTP chính xác. Negative validation oracle: không insert + rollback, không bịa 400/422. JSON serialization schema tối thiểu được đánh dấu derived.')]
}
for feature, values in stages.items():
    for stage, body in values:
        write(f'docs/ai-generation/{feature}/{stage}.md', f'# {feature} — {stage}\n\nAI_DRAFT / PENDING_HUMAN_REVIEW\n\n{body}\n\nNguồn: README.md §§FR-04,FR-11,FR-12,FR-16,SEC; api_specification.md §§2,4,6; backend/server.js; backend/database.js.\n')
manifest = {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [ROOT/'README.md',ROOT/'api_specification.md',ROOT/'backend/server.js',ROOT/'backend/database.js',ROOT/'backend/database.sqlite',ROOT/'frontend-admin/src/App.jsx',ROOT/'2026.HW06.API Testing_En.pdf']}
write('evidence/source-manifest.json', json.dumps({'recorded_at':datetime.now(timezone.utc).isoformat(),'sha256':manifest},indent=2))
print('18 stage outputs saved; source hashes recorded.')
