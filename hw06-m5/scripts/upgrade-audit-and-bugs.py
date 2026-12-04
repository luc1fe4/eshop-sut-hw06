from pathlib import Path
import json

R = Path(__file__).resolve().parents[1]

def load_json(rel):
    return json.loads((R / rel).read_text('utf8'))

def write_text(rel, content):
    p = R / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding='utf8')

orig = load_json('tests/cases.original.json')
corr = load_json('tests/cases.corrected.ai.json')
diffs = load_json('tests/fixture-corrections.json')
diff_ids = {d['id'] for d in diffs}
by_id = {c['id']: c for c in corr}

# 1. Case-specific audit proposals (VALID / INVALID / INCOMPLETE) — human review strictly pending
proposals = []
audit_lines = [
    '# 02 — Human Audit Worksheet (AI Proposals vs. Human Review)',
    '',
    '> **Trạng thái:** Toàn bộ 105 test cases đang ở trạng thái `PENDING_HUMAN_REVIEW`.',
    '> Bản gốc AI: `tests/cases.original.json` | Bản đề xuất sửa lỗi của AI: `tests/cases.corrected.ai.json` | Diff fixture: `tests/fixture-corrections.json`.',
    '> Sinh viên cần tự rà soát từng dòng, điền cột **Human classification**, **Human correction** và đổi **Approval** sau khi kiểm tra.',
    '',
    '## Thống kê đề xuất phân loại (AI Proposal Summary)',
    '',
]

counts = {'VALID': 0, 'INCOMPLETE': 0, 'INVALID': 0}
rows_md = []

for c in orig:
    cid = c['id']
    oracle = c['oracle']
    exe = c['executable']
    if cid in diff_ids:
        cls = 'INVALID'
        reason = f"Fixture input bị lỗi shared mutable aliasing trong builder khiến prefix tên sản phẩm ({cid}) bị ghi đè bởi case sau; làm sai kết quả kiểm tra SQLite."
        sugg = 'Dùng deep-copy riêng cho từng case trong tests/cases.corrected.ai.json (xem tests/fixture-corrections.json).'
    elif not exe or oracle == 'explore':
        cls = 'INCOMPLETE'
        reason = f"Đặc tả gốc ({c['source']}) không quy định rõ chính sách xử lý cho trường hợp '{c['objective']}' (UNSPECIFIED), nên chưa có oracle dứt khoát."
        sugg = 'Giữ trạng thái BLOCKED ngoài Newman runner cho tới khi làm rõ đặc tả; không tự suy diễn hành vi implementation thành expected.'
    elif oracle == 'profile':
        cls = 'INCOMPLETE'
        reason = f"Test case '{c['objective']}' kiểm tra schema cơ bản nhưng bản gốc chưa bổ sung cảnh báo/assertion lộ trường nhạy cảm (password, reset_token) của SELECT *."
        sugg = 'Giữ minimum derived schema từ tests/schemas.json, gắn diagnostic kiểm tra sensitive fields và ghi nhận lỗi M5-BUG-08.'
    elif oracle in ('auth401', 'auth403'):
        cls = 'VALID'
        reason = f"Kiểm tra xác thực JWT ({c['objective']}) bám sát SEC-02 và middleware authenticateToken; input, header X-Student-Id và oracle rõ ràng."
        sugg = 'Không cần sửa logic; ghi chú mã 401/403 là IMPLEMENTATION_ONLY baseline.'
    elif oracle in ('update', 'rejectphone', 'readonly', 'role'):
        cls = 'VALID'
        reason = f"Bao phủ phân vùng dữ liệu/bảo mật FR-04 ({c['objective']}) kèm bước read-after-write GET /api/users/me để kiểm tra state invariant."
        sugg = 'Giữ nguyên luồng baseline -> PUT -> verify GET; không tự suy diễn mã lỗi 400/422 khi spec chưa nêu.'
    elif oracle in ('list', 'detail', 'deny'):
        cls = 'VALID'
        reason = f"Kiểm tra quyền sở hữu/phân quyền ({c['objective']}) bám sát FR-11 / FR-16 / SEC-02 / SEC-03 và 5 trạng thái đơn hàng trong fixture."
        sugg = 'Giữ nguyên; xác minh schema bằng minimum derived orderSchema trong tests/schemas.json.'
    elif oracle in ('empty', 'import', 'rollback'):
        cls = 'VALID'
        reason = f"Kiểm tra container rỗng / batch hợp lệ / atomicity FR-16 ({c['objective']}) kết hợp kiểm chứng trực tiếp bảng products trên SQLite sidecar."
        sugg = 'Giữ nguyên; đối chiếu cả response JSON và số dòng thực tế trong database-checks.json.'
    else:
        cls = 'INCOMPLETE'
        reason = f"Cần bổ sung tham chiếu schema tường minh cho '{c['objective']}'."
        sugg = 'Tham chiếu tests/schemas.json.'

    counts[cls] += 1
    proposals.append({
        'id': cid,
        'feature': c['feature'],
        'objective': c['objective'],
        'proposed_classification': cls,
        'reason': reason,
        'suggested_correction': sugg,
        'human_classification': None,
        'human_correction': None,
        'approval': 'PENDING_HUMAN_REVIEW'
    })
    rows_md.append(
        f"| {cid} | {c['objective']} | {cls} | {reason} | {sugg} | | | PENDING_HUMAN_REVIEW |"
    )

audit_lines.append(f"- **VALID:** {counts['VALID']} cases")
audit_lines.append(f"- **INCOMPLETE:** {counts['INCOMPLETE']} cases (28 cases thiếu contract `UNSPECIFIED` + 3 cases `GET /api/users/me` cần bổ sung kiểm tra sensitive fields)")
audit_lines.append(f"- **INVALID:** {counts['INVALID']} cases (lỗi shared mutable fixture aliasing ở FR-16 trong bản original)")
audit_lines.append(f"- **Tổng cộng:** {sum(counts.values())} cases | **Human Approved:** 0 / 105 (`PENDING_HUMAN_REVIEW`)")
audit_lines.append('')
audit_lines.append('| Case ID | Original Objective | AI Proposal | Lý do / Source | Suggested Correction | Human Classification | Human Correction | Approval |')
audit_lines.append('|---|---|---|---|---|---|---|---|')
audit_lines.extend(rows_md)
audit_lines.append('')
audit_lines.append('## Phát hiện sau thực thi: Lỗi AI Test Data (FR-16 Fixture Aliasing)')
audit_lines.append('')
audit_lines.append('Trong bản sinh ban đầu (`tests/cases.original.json`), 11 test cases của FR-16 dùng chung tham chiếu object sản phẩm trong script sinh dữ liệu, khiến thao tác gắn prefix theo Case ID ghi đè tên sản phẩm của case trước. Hai case hợp lệ (`M5-FR16-TC001`, `M5-FR16-TC002`) vì vậy từng fail bước kiểm tra SQLite sidecar dù HTTP response trả 200. Sau khi sửa bằng deep-copy trong `tests/cases.corrected.ai.json`, cả 2 case hợp lệ đều PASS. Bản gốc được giữ nguyên để đảm bảo provenance.')
audit_lines.append('')
for d in diffs:
    audit_lines.append(f"- `{d['id']}`: đề xuất `INVALID` ở bản original; đã sửa deep-copy tại `tests/cases.corrected.ai.json` (`PENDING_HUMAN_REVIEW`).")

write_text('tests/corrections.proposed.json', json.dumps(proposals, ensure_ascii=False, indent=2))
write_text('docs/02-ai-test-audit.md', '\n'.join(audit_lines) + '\n')

# 2. Upgraded Bug Reports (M5-BUG-01 .. M5-BUG-08, including M5-BUG-08 sensitive data exposure)
latest_run = load_json('reports/latest-run.json')['directory']
repro_run = load_json('reports/reproduction-run.json')['directory']

bugs_spec = [
    {
        'id': 'M5-BUG-01',
        'title': 'Số điện thoại không hợp lệ vẫn được lưu khi cập nhật hồ sơ',
        'feature': 'FR04',
        'endpoint': 'PUT /api/users/me',
        'severity': 'Medium',
        'priority': 'P2',
        'case': 'M5-FR04-TC019',
        'related_cases': 'M5-FR04-TC019..TC024, TC027..TC029 (9 cases)',
        'source': 'README.md FR-04: Số điện thoại phải bắt đầu bằng số 0, gồm 10–11 chữ số.',
        'expected': 'API từ chối giá trị phone sai định dạng (mã 4xx) và giữ nguyên số điện thoại cũ trong database.',
        'actual': 'PUT /api/users/me với phone="012345678" (9 chữ số) trả về HTTP 200 {"message":"Profile updated"}, và GET /api/users/me sau đó xác nhận phone đã bị ghi đè thành "012345678".',
        'root_cause': 'backend/server.js:118-135 — Route PUT /api/users/me không kiểm tra định dạng regex /^0\\d{9,10}$/ cho trường phone trước khi thực thi câu lệnh SQL UPDATE.',
        'suggested_fix': 'Bổ sung validation `if (phone && !/^0\\d{9,10}$/.test(String(phone))) return res.status(400).json({ error: "Invalid phone number" });` trước db.run().',
        'impact': 'Dữ liệu liên hệ giao hàng sai định dạng bị lưu vào CSDL, gây lỗi nghiệp vụ giao vận.'
    },
    {
        'id': 'M5-BUG-02',
        'title': 'Mass Assignment / Leo thang đặc quyền: User tự đổi role thành admin qua PUT /api/users/me',
        'feature': 'FR04',
        'endpoint': 'PUT /api/users/me',
        'severity': 'Critical',
        'priority': 'P1',
        'case': 'M5-FR04-TC032',
        'related_cases': 'M5-FR04-TC032',
        'source': 'README.md FR-04 & SEC-06; api_specification.md §2.2 (chỉ cho phép cập nhật thông tin cá nhân cơ bản).',
        'expected': 'Trường role phải bất biến (bị bỏ qua hoặc từ chối 4xx); giá trị role trong DB vẫn là "user".',
        'actual': 'User A (id=101, role="user") gửi PUT /api/users/me kèm "role":"admin" nhận HTTP 200; gọi lại GET /api/users/me xác nhận role trong DB đã đổi thành "admin". (Lưu ý: token JWT cũ không tự đổi payload, nhưng lần đăng nhập tiếp theo sẽ cấp JWT quyền admin.)',
        'root_cause': 'backend/server.js:119,124-127 — Code destructure trực tiếp `role` từ `req.body` và nối `", role = ?"` vào câu lệnh UPDATE.',
        'suggested_fix': 'Loại bỏ hoàn toàn `role` khỏi danh sách trường được phép cập nhật ở PUT /api/users/me (chỉ whitelist `name`, `shipping_address`, `phone`).',
        'impact': 'Lỗ hổng bảo mật nghiêm trọng (OWASP API6/Mass Assignment & Privilege Escalation): mọi tài khoản thường đều có thể tự nâng quyền lên Admin.'
    },
    {
        'id': 'M5-BUG-03',
        'title': 'Thiếu xác thực JWT tại endpoint chi tiết đơn hàng GET /api/orders/:id',
        'feature': 'FR11',
        'endpoint': 'GET /api/orders/:id',
        'severity': 'High',
        'priority': 'P1',
        'case': 'M5-FR11-TC008',
        'related_cases': 'M5-FR11-TC008..TC011 (4 cases: missing/invalid/expired/tampered JWT)',
        'source': 'api_specification.md §4 (Yêu cầu Header Authorization: Bearer <token>); README.md SEC-02.',
        'expected': 'Request không có JWT hoặc JWT không hợp lệ phải bị từ chối (HTTP 401/403) và không trả về dữ liệu đơn hàng.',
        'actual': 'Request ẩn danh (không có Header Authorization) gửi GET /api/orders/201 vẫn nhận HTTP 200 kèm toàn bộ thông tin đơn hàng id=201 của user_id=101.',
        'root_cause': 'backend/server.js:344-349 — Khai báo `app.get("/api/orders/:id", ...)` bị thiếu middleware `authenticateToken`.',
        'suggested_fix': 'Gắn middleware `authenticateToken` vào route: `app.get("/api/orders/:id", authenticateToken, ...)`.',
        'impact': 'Người dùng chưa đăng nhập có thể truy cập trái phép thông tin đơn hàng và địa chỉ giao hàng của bất kỳ khách hàng nào.'
    },
    {
        'id': 'M5-BUG-04',
        'title': 'Lỗ hổng IDOR (Broken Object Level Authorization): User xem được đơn hàng của người khác',
        'feature': 'FR11',
        'endpoint': 'GET /api/orders/:id',
        'severity': 'High',
        'priority': 'P1',
        'case': 'M5-FR11-TC017',
        'related_cases': 'M5-FR11-TC017..TC020 (4 cases cross-user IDOR)',
        'source': 'README.md FR-11: Người dùng chỉ được phép xem lịch sử và chi tiết đơn hàng của chính mình.',
        'expected': 'Khi User A (id=101) truy vấn đơn hàng id=203 thuộc User B (id=102), API phải từ chối (403/404) và không trả dữ liệu.',
        'actual': 'User A (token user_id=101) gọi GET /api/orders/203 nhận HTTP 200 kèm đầy đủ thông tin đơn hàng thuộc user_id=102.',
        'root_cause': 'backend/server.js:345 — Câu truy vấn `SELECT * FROM orders WHERE id = ?` không ràng buộc điều kiện `AND user_id = ?` (so sánh với `req.user.id`).',
        'suggested_fix': 'Bổ sung điều kiện sở hữu `SELECT * FROM orders WHERE id = ? AND user_id = ?` với `[req.params.id, req.user.id]` (hoặc kiểm tra `order.user_id !== req.user.id && req.user.role !== "admin"` trả 403).',
        'impact': 'Lộ lọt dữ liệu cá nhân và lịch sử mua hàng giữa các tài khoản (OWASP API1:2023 BOLA/IDOR).'
    },
    {
        'id': 'M5-BUG-05',
        'title': 'Broken Function Level Authorization: Tài khoản user thường vẫn import được sản phẩm Admin',
        'feature': 'FR16',
        'endpoint': 'POST /api/admin/import-products',
        'severity': 'High',
        'priority': 'P1',
        'case': 'M5-FR16-TC007',
        'related_cases': 'M5-FR16-TC007',
        'source': 'api_specification.md §6 (yêu cầu tài khoản có quyền Admin); README.md FR-12 & SEC-03.',
        'expected': 'Tài khoản có `role="user"` gọi POST /api/admin/import-products phải bị từ chối (HTTP 403) và không ghi dòng nào vào bảng products.',
        'actual': 'User B (id=102, role="user") gửi POST /api/admin/import-products nhận HTTP 200 với `inserted: 1`; kiểm tra SQLite sidecar xác nhận 1 bản ghi mới đã được thêm vào bảng products.',
        'root_cause': 'backend/server.js:199 — Route chỉ gắn `authenticateToken` để kiểm tra đăng nhập mà không kiểm tra `req.user.role === "admin"`.',
        'suggested_fix': 'Bổ sung middleware `requireAdmin` kiểm tra `if (req.user.role !== "admin") return res.status(403).json({ error: "Admin access required" });`.',
        'impact': 'Lỗ hổng phân quyền chức năng (OWASP API5:2023 BFLA): người dùng thường có thể chèn dữ liệu sản phẩm trái phép vào hệ thống.'
    },
    {
        'id': 'M5-BUG-06',
        'title': 'Thiếu kiểm tra miền giá trị price > 0 khi import sản phẩm',
        'feature': 'FR16',
        'endpoint': 'POST /api/admin/import-products',
        'severity': 'Medium',
        'priority': 'P2',
        'case': 'M5-FR16-TC008',
        'related_cases': 'M5-FR16-TC008..TC011 (price = 0, -1, "abc", null)',
        'source': 'README.md FR-16: Giá sản phẩm (`price`) phải lớn hơn 0.',
        'expected': 'Các dòng có `price <= 0`, chuỗi không phải số hoặc `null` phải bị từ chối và không được ghi vào database.',
        'actual': 'POST /api/admin/import-products với `price: 0` trả về HTTP 200 (`inserted: 1`); SQLite sidecar xác nhận sản phẩm với `price = 0` đã được lưu. Tương tự với giá âm, chuỗi chữ và null.',
        'root_cause': 'backend/server.js:213-220 — Vòng lặp chỉ kiểm tra `if (!row.name)` mà không kiểm tra `typeof row.price === "number" && Number.isFinite(row.price) && row.price > 0`.',
        'suggested_fix': 'Kiểm tra nghiêm ngặt `const p = Number(row.price); if (!Number.isFinite(p) || p <= 0)` trước khi thêm vào batch.',
        'impact': 'Cho phép tạo sản phẩm giá 0đ, giá âm hoặc sai kiểu dữ liệu, làm sai lệch tính toán giỏ hàng và doanh thu.'
    },
    {
        'id': 'M5-BUG-07',
        'title': 'Vi phạm tính toàn vẹn giao dịch (All-or-Nothing Rollback) khi batch import có dòng lỗi',
        'feature': 'FR16',
        'endpoint': 'POST /api/admin/import-products',
        'severity': 'High',
        'priority': 'P1',
        'case': 'M5-FR16-TC026',
        'related_cases': 'M5-FR16-TC026, M5-FR16-TC027',
        'source': 'README.md FR-16: Nếu có dòng không hợp lệ, rollback toàn bộ batch (all-or-nothing) và báo chi tiết lỗi.',
        'expected': 'Khi batch chứa 1 dòng hợp lệ và 1 dòng lỗi (thiếu `name`), toàn bộ batch phải bị hủy (`inserted: 0`) và DB có 0 dòng mới được ghi.',
        'actual': 'POST batch gồm 1 dòng hợp lệ + 1 dòng thiếu `name` trả về HTTP 200 với `inserted: 1` và `errors` có 1 phần tử; SQLite sidecar xác nhận dòng hợp lệ đã bị commit một phần (partial commit).',
        'root_cause': 'backend/server.js:209-240 — Code không kiểm tra trước toàn bộ mảng `rows` và không bọc quá trình `INSERT` trong transaction `BEGIN TRANSACTION` / `ROLLBACK` / `COMMIT`.',
        'suggested_fix': 'Validate toàn bộ `rows` trước; nếu `errors.length > 0` trả về HTTP 400 với `inserted: 0` và mảng `errors`. Bọc lệnh insert trong SQLite transaction để rollback khi có lỗi DB.',
        'impact': 'Gây dữ liệu bán phần (partial import), khiến admin khó đối soát hoặc bị trùng lặp dữ liệu khi import lại file đã sửa.'
    },
    {
        'id': 'M5-BUG-08',
        'title': 'Rò rỉ dữ liệu nhạy cảm (Sensitive Data Exposure): GET /api/users/me trả về password plaintext và reset_token',
        'feature': 'FR04',
        'endpoint': 'GET /api/users/me',
        'severity': 'High',
        'priority': 'P1',
        'case': 'M5-FR04-TC001',
        'related_cases': 'M5-FR04-TC001, TC002, TC003 (Sensitive field diagnostic: password, reset_token)',
        'source': 'api_specification.md §2.1 & README.md FR-04 / SEC-01 (không để lộ mật khẩu và token khôi phục ra response API).',
        'expected': 'Response của GET /api/users/me chỉ trả các trường hồ sơ an toàn (`id`, `name`, `email`, `role`, `phone`, `shipping_address`), tuyệt đối không chứa `password` hay `reset_token`.',
        'actual': 'GET /api/users/me trả về toàn bộ cột của bảng `users`, bao gồm trường `password` ở dạng plaintext và `reset_token` (ghi nhận trực tiếp trong Newman console diagnostic: `Sensitive field diagnostic: password,reset_token`).',
        'root_cause': 'backend/server.js:113 — Sử dụng `SELECT * FROM users WHERE id = ?` và trả trực tiếp object `user` qua `res.json(user)` mà không loại bỏ trường nhạy cảm.',
        'suggested_fix': 'Thay `SELECT *` bằng danh sách cột tường minh: `SELECT id, name, email, role, phone, shipping_address FROM users WHERE id = ?`.',
        'impact': 'Lộ mật khẩu dạng rõ và mã đặt lại mật khẩu qua API response (OWASP API3:2023 Excessive Data Exposure); rủi ro cao nếu bị lộ qua log, proxy hoặc XSS.'
    }
]

bug_rows = []
summary_md = [
    '# Bug Report — HW06 M5 (Local Confirmed, Screenshots & GitHub Issues Pending)',
    '',
    '> **Tổng số lỗi phát hiện & tái lập:** **8 lỗi thật** trên SUT (7 lỗi business/security fail trực tiếp trong Newman + SQLite sidecar, và 1 lỗi bảo mật rò rỉ dữ liệu nhạy cảm `M5-BUG-08` phát hiện qua diagnostic & code review).',
    '> **Lưu ý:** Severity/Priority do AI đề xuất, chờ sinh viên duyệt. Screenshot Postman UI thật và URL GitHub Issue giữ trạng thái `NEEDS_EVIDENCE` cho tới khi sinh viên chụp màn hình thật và publish lên GitHub.',
    '',
    '## Bảng tổng hợp lỗi (Bug Summary)',
    '',
    '| Bug ID | Feature | Endpoint | Tiêu đề lỗi | Severity | Priority | Case tái lập | Root Cause (`backend/server.js`) | GitHub Issue |',
    '|---|---|---|---|---|---|---|---|---|',
]

for b in bugs_spec:
    c = by_id[b['case']]
    req_obj = {
        'method': c['method'],
        'url': 'http://127.0.0.1:3000' + c['endpoint'],
        'headers': {
            'X-Student-Id': '23120330',
            'Authorization': f'Bearer <local {c["token"]}>' if c['token'] else '<absent>'
        },
        'body': c['input']
    }
    curl_headers = '-H "X-Student-Id: 23120330"'
    if c['token']:
        curl_headers += f' -H "Authorization: Bearer <{c["token"]}>"'
    if c['input'] is not None:
        curl_headers += ' -H "Content-Type: application/json"'
        curl_cmd = f"curl -X {c['method']} http://127.0.0.1:3000{c['endpoint']} {curl_headers} -d '{json.dumps(c['input'], ensure_ascii=False)}'"
    else:
        curl_cmd = f"curl -X {c['method']} http://127.0.0.1:3000{c['endpoint']} {curl_headers}"

    detail = f"""# {b['id']} — {b['title']}

- **Feature:** {b['feature']} (`{b['endpoint']}`)
- **Severity / Priority:** {b['severity']} / {b['priority']} *(AI đề xuất, chờ sinh viên duyệt)*
- **Status:** Local Confirmed / `PENDING_HUMAN_REVIEW`
- **Reproduced Case(s):** `{b['case']}` (liên quan: {b['related_cases']})
- **Environment:** Node 22.17.1, Express 5.2.1, SQLite 3, bản copy cô lập của `backend/`, `http://127.0.0.1:3000`, `X-Student-Id: 23120330`

## Preconditions
1. Khởi chạy môi trường cô lập bằng `node scripts/postman-session.cjs` (từ thư mục `hw06-m5`).
2. Import `postman/collection.json` và `.runtime/local.environment.json` (fixtures: users A=101, B=102, C=103, admin=104; orders 201–205).

## Steps to Reproduce
1. Gửi request tối giản dưới đây bằng Postman hoặc cURL:
```bash
{curl_cmd}
```
2. Kiểm tra HTTP status, JSON response body và đối chiếu trạng thái dữ liệu qua `GET /api/users/me` (với FR-04) hoặc `database-checks.json` (với FR-16).

```json
{json.dumps(req_obj, ensure_ascii=False, indent=2)}
```

## Expected Result
- **Nguồn đặc tả:** {b['source']}
- **Hành vi mong đợi:** {b['expected']}

## Actual Result
- {b['actual']}

## Root Cause Analysis
- `{b['root_cause']}`

## Suggested Fix
- {b['suggested_fix']}

## Impact
- {b['impact']} *(Chỉ kiểm chứng trên môi trường local cô lập phục vụ bài tập kiểm thử.)*

## Evidence & References
- **Primary Run:** `../../{latest_run}/suite.json`, `case-results.json`, `database-checks.json`
- **Independent Reproduction:** `../../{repro_run}/suite.json`, `case-results.json`, `../../reproduction-console.log`
- **Screenshot:** `NEEDS_EVIDENCE` *(Sinh viên đính kèm ảnh chụp Postman UI thật trước khi publish)*
- **GitHub Issue URL:** `NEEDS_EVIDENCE` *(Chưa publish — cần tài khoản GitHub của sinh viên)*
"""
    write_text(f"reports/bugs/{b['id']}.md", detail)
    write_text(f"reports/issue-drafts/{b['id']}.md", detail + "\n> **GitHub Issue Draft:** Gắn screenshot Postman UI thật vào mục Evidence trước khi nhấn Submit New Issue.\n")
    summary_md.append(f"| [{b['id']}](bugs/{b['id']}.md) | {b['feature']} | `{b['endpoint']}` | {b['title']} | {b['severity']} | {b['priority']} | `{b['case']}` | `{b['root_cause'].split(' — ')[0]}` | `NEEDS_EVIDENCE` |")
    bug_rows.append({
        'id': b['id'],
        'title': b['title'],
        'feature': b['feature'],
        'endpoint': b['endpoint'],
        'severity': b['severity'],
        'priority': b['priority'],
        'case': b['case'],
        'root_cause': b['root_cause'].split(' — ')[0],
        'status': 'LOCAL_REPRODUCED / PENDING_HUMAN_REVIEW',
        'evidence': (repro_run if b['id'] != 'M5-BUG-08' else latest_run) + '/case-results.json',
        'issue': 'NEEDS_EVIDENCE',
        'screenshot': 'NEEDS_EVIDENCE'
    })

summary_md.append('')
summary_md.append('## Chi tiết tóm tắt từng lỗi')
for b in bugs_spec:
    summary_md.append(f"\n### {b['id']} — {b['title']}\n")
    summary_md.append(f"- **Actual:** {b['actual']}")
    summary_md.append(f"- **Expected:** {b['source']}")
    summary_md.append(f"- **Root cause:** `{b['root_cause']}`")
    summary_md.append(f"- **Chi tiết & Issue Draft:** `reports/bugs/{b['id']}.md` | `reports/issue-drafts/{b['id']}.md` | Screenshot & Issue URL: `NEEDS_EVIDENCE`.")

write_text('reports/Bug_Report.md', '\n'.join(summary_md) + '\n')
write_text('reports/bugs.json', json.dumps(bug_rows, ensure_ascii=False, indent=2))
print(json.dumps({'audit_counts': counts, 'bugs_written': len(bug_rows)}))
