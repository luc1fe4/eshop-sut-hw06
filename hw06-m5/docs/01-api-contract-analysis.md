# 01 — API contract analysis

AI_DRAFT / PENDING_HUMAN_REVIEW. Priority: PDF cho nghĩa vụ học thuật; README(SRS)/api_specification cho expected; source chỉ observed behavior. Source định vị máy đọc: evidence/source-locations.json.

## FR-04

SPECIFIED: auth Bearer JWT, own profile; editable name/shipping_address/phone; phone bắt đầu 0 dài 10–11 chữ số; role không được client sửa. API spec §2.2 chỉ thông tin cơ bản; email SRS chỉ cấm qua UI nên oracle API email/password immutable là suy luận từ allowlist, cần human review. Required/optional, name/address max/min, null policy, partial PUT/concurrency policy UNSPECIFIED. Phone được suy ra string để giữ leading zero, exact type error status UNSPECIFIED. IMPLEMENTATION_ONLY: thiếu token401, sai/hết hạn403, GET200 và SELECT *, PUT200 {message:'Profile updated'}, undefined binding thành null; DB không CHECK constraint. CONFLICTING: role mass assignment và phone không validate. Successful full update có GET verification; invalid phone phải giữ state. No role change là business invariant dù server trả 2xx hay4xx; không bịa code403 cho mass assignment. GET schema tối thiểu derived, không exact response schema.

## FR-11

SPECIFIED: chỉ đơn chính mình, auth ở spec §4, thông tin mã/ngày/tổng/trạng thái. UI màu/tiếng Việt không kiểm bằng JSON API. IMPLEMENTATION_ONLY: list200 array, fields từ orders table, list DESC; detail200 object hoặc404 {error:'Order not found'}. CONFLICTING: detail không auth/owner. UNSPECIFIED: ID integer domain/status malformed, pagination/filter/sort, ownership-change API. Fixtures nhiều owner, empty history và 5 states, không gọi state transitions FR10. Schema derived: id,user_id integer,total_amount number,status string,created_at string. Ownership kiểm ở cả list và detail. List/detail fixture consistency kiểm các giá trị, DB orders phải nguyên vẹn.

## FR-16

SPECIFIED: Admin only, CSV .csv header name,price,description,imageUrl,category_id, RFC4180 quoted comma, name nonempty, price>0, all-or-nothing, báo số thành công/lỗi/lý do. API spec §6.3 xác định application/json {products:[]} sau frontend parsing. Không có multipart form field. Encoding/duplicate policy/idempotency/max row/max file/name max/category existence trong import UNSPECIFIED; không lấy FR15 thành requirement FR16 khi chưa làm rõ. IMPLEMENTATION_ONLY: body-parser JSON default limit, products missing/null/nonarray/[] =>400 error string; từng row thiếu name bị bỏ qua, response200 {message,inserted,errors}; default description/image '', category1; không transaction. CONFLICTING: price sai vẫn insert, mixed invalid partial commit, user role vẫn import được. DB sidecar đếm prefix TC và so giá trị persisted với input. Formula-like literal chỉ kiểm storage, không kết luận formula execution. CSV frontend parser static split(',') không đúng RFC4180; genuine UI evidence chưa có.

## Security applicability

| ID | M5 applicability | Evidence / giới hạn |
|---|---|---|
|SEC-01|Không kiểm storage như feature độc lập|GET profile password exposure ghi observation, không claim FR01 coverage|
|SEC-02|Áp dụng cả3|JWT missing/invalid/expired/tampered; detail thiếu guard|
|SEC-03|Áp dụng FR16|admin/user token; token fixture có role xác định|
|SEC-04|UNVERIFIED tại UI|API nhận literal không chứng minh escape UI; chưa chạy browser|
|SEC-05|Áp dụng SQL paths M5|source parameterized; SQL-like literal profile/import; malformed order ID chưa có exact expected|
|SEC-06|Áp dụng FR04|role invariant bằng GET sau PUT|
|SEC-07|Inapplicable|OTP thuộc FR03 ngoài scope|

## Response schema policy

Không có exact JSON schema trong spec cho M5. Collection dùng minimum schemas với additional properties cho phép, kèm value/ownership assertions. Exact-schema gate còn NEEDS_EVIDENCE/spec clarification. Không dùng observed response bất kỳ làm oracle. HTTP401/403/200 dùng nhãn IMPLEMENTATION_ONLY; invalid business input chủ yếu assert business state và rejection-class, không suy diễn400/422. Diagnostics thời gian không có SLA nên không assert ngưỡng tự đặt.
