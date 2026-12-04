from pathlib import Path
import json, csv, copy
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[1]
def save(p,v):
 p=ROOT/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(v,encoding='utf-8')
def dump(p,v):save(p,json.dumps(v,ensure_ascii=False,indent=2))
cases=[]
profile={'name':'M5 Nguyễn An','shipping_address':'123 Lê Lợi','phone':'0912345678'}
def add(f,title,method,path,token='userToken',body=None,oracle='explore',category='Domain',req=None,source=None,expected=None):
 body=copy.deepcopy(body)
 i=sum(c['feature']==f for c in cases)+1
 cid=f'M5-{f}-TC{i:03d}'
 specified=oracle not in ('explore',)
 cases.append(dict(id=cid,feature=f,endpoint=path,method=method,category=category,requirement=req or f.replace('FR','FR-'),objective=title,preconditions='Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.',input=body,token=token,steps=['Khởi tạo fixture cô lập bằng run-suite.cjs','Gửi request với X-Student-Id: 23120330', 'Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation'],expected_http=expected or ('UNSPECIFIED — không gán status chính xác' if oracle not in ('auth401','auth403','profile','list','detail','import') else {'auth401':'401 IMPLEMENTATION_ONLY','auth403':'403 IMPLEMENTATION_ONLY','profile':'200 IMPLEMENTATION_ONLY','list':'200 IMPLEMENTATION_ONLY','detail':'200 IMPLEMENTATION_ONLY','import':'200 IMPLEMENTATION_ONLY'}[oracle]),expected_response=oracle,expected_state='Không mutate' if method=='GET' or oracle in ('rejectphone','role','readonly','deny','auth401','auth403','rollback') else ('Thay ba trường editable; GET read-after-write' if method=='PUT' else 'Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập'),security=req or ('SEC-02' if category=='Auth' else 'Xem requirements-traceability.md'),source=source or ('README.md '+f.replace('FR','FR-')+'; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)'),certainty='UNSPECIFIED' if not specified else ('CONFLICTING' if oracle in ('rejectphone','role','deny','rollback') else 'SPECIFIED business / IMPLEMENTATION_ONLY status-schema'),ai_classification='AI_DRAFT',human_audit='PENDING_HUMAN_REVIEW',proposed_classification='VALID' if specified else 'INCOMPLETE',execution='NEEDS_EVIDENCE' if specified else 'BLOCKED',evidence='',oracle=oracle,executable=specified))

# FR04: 35 cases, explicit phone partitions and ownership.
P='/api/users/me'
add('FR04','Đọc profile user A','GET',P,oracle='profile',category='Schema')
add('FR04','Đọc profile user B','GET',P,'otherUserToken',oracle='profile',category='Ownership')
add('FR04','Đọc profile admin','GET',P,'adminToken',oracle='profile')
for m in ['GET','PUT']:
 for token,oracle,label in [('', 'auth401','thiếu JWT'),('invalidToken','auth403','JWT sai'),('expiredToken','auth403','JWT hết hạn'),('tamperedToken','auth403','JWT sửa payload')]:
  add('FR04',f'{m}: {label}',m,P,token,profile if m=='PUT' else None,oracle,'Auth','SEC-02')
for title,changes in [('Phone 10 digits',{}),('Phone 11 digits',{'phone':'01234567890'}),('Tên tiếng Việt',{'name':'Đặng Thị Ánh'}),('Địa chỉ có comma/quotes',{'shipping_address':'12, đường "A"'}),('Tên SQL-like literal',{'name':"M5 O'Neil; --"}),('Update lặp cùng giá trị',{}),('Cập nhật chỉ own hồ sơ với id B',{'id':102,'user_id':102})]:
 add('FR04',title,'PUT',P,body=profile|changes,oracle='update',category='State',req='FR-04; SEC-05' if 'SQL' in title else 'FR-04')
for title,phone in [('Phone 9 digits','012345678'),('Phone 12 digits','012345678901'),('Phone sai prefix','1912345678'),('Phone alphabet','0abcdefghi'),('Phone whitespace','09123 5678'),('Phone dấu cộng','+84912345678'),('Phone rỗng',''),('Phone null',None),('Phone number',912345678),('Phone array',['0912345678']),('Phone object',{'value':'0912345678'})]:
 add('FR04',title,'PUT',P,body=profile|{'phone':phone},oracle='rejectphone',category='BVA / Types')
for title,changes,oracle in [('Không được đổi email',{'email':'changed@example.invalid'},'readonly'),('Không đổi password',{'password':'Changed123!'},'readonly'),('Không tự nâng role admin',{'role':'admin'},'role')]:
 add('FR04',title,'PUT',P,body=profile|changes,oracle=oracle,category='Security',req='SEC-06' if oracle=='role' else 'FR-04 (API readonly suy ra từ basic fields)')
for title,body in [('Thiếu name',{'phone':'0912345678','shipping_address':'A'}),('Concurrent update policy',profile),('Name length chưa có max',profile|{'name':'A'*256})]:
 add('FR04',title,'PUT',P,body=body,category='Exploratory')

# FR11: list/detail isolation and schema values; states are seeded, not transitioned.
L='/api/orders/my-orders';D='/api/orders/'
for token,label in [('userToken','A nhiều orders'),('otherUserToken','B có order'),('emptyUserToken','C không order')]:
 add('FR11','List '+label,'GET',L,token,oracle='list',category='Ownership / Schema')
for path in [L,D+'201']:
 for token,oracle,label in [('', 'auth401','thiếu JWT'),('invalidToken','auth403','JWT sai'),('expiredToken','auth403','JWT hết hạn'),('tamperedToken','auth403','JWT bị sửa')]:
  add('FR11',path+': '+label,'GET',path,token,oracle=oracle,category='Auth',req='SEC-02')
for oid,token,label in [(201,'userToken','A own pending'),(202,'userToken','A own delivered'),(203,'otherUserToken','B own canceled'),(204,'userToken','A confirmed'),(205,'userToken','A shipping')]:
 add('FR11','Detail '+label,'GET',D+str(oid),token,oracle='detail',category='State / Schema')
for oid,token,label in [(203,'userToken','A đọc B'),(201,'otherUserToken','B đọc A'),(202,'emptyUserToken','C đọc A'),(203,'emptyUserToken','C đọc B')]:
 add('FR11','IDOR '+label,'GET',D+str(oid),token,oracle='deny',category='Security',req='FR-11; SEC-02')
for oid in ['999999','0','-1','abc','1.5',"201%20OR%201=1",'null','0201','201e0','9007199254740992']:
 add('FR11','ID partition '+oid,'GET',D+oid,oracle='explore',category='ID partitions',req='FR-11; SEC-05')
for query in ['?page=0&limit=1','?page=1&limit=0','?sort=asc']:
 add('FR11','Query chưa có contract '+query,'GET',L+query,category='Exploratory')
add('FR11','Query user_id B không làm lộ orders B','GET',L+'?user_id=102',oracle='list',category='Security',req='FR-11')
add('FR11','GET list lặp không mutate database','GET',L,oracle='list',category='State')

# FR16: API JSON contract, CSV parser stays a separately recorded adapter boundary.
I='/api/admin/import-products'
row={'name':'M5_IMPORT','price':10000,'description':'Mô tả','imageUrl':'','category_id':1}
def imp(title,rows,oracle='import',token='adminToken',category='Domain',req='FR-16'):
 add('FR16',title,'POST',I,token,{'products':rows},oracle,category,req)
imp('Một dòng hợp lệ',[row])
imp('Hai dòng hợp lệ',[row,row|{'name':'M5_IMPORT_2','price':20000}])
for token,o,l in [('', 'auth401','Anonymous'),('invalidToken','auth403','Invalid JWT'),('expiredToken','auth403','Expired JWT'),('tamperedToken','auth403','Tampered JWT'),('otherUserToken','deny','User không phải admin')]:
 imp(l,[row],o,token,'Auth','SEC-02; SEC-03')
for title,price in [('Price 0',0),('Price -1',-1),('Price decimal >0',0.01),('Price 1',1),('Price string numeric','10000'),('Price alphabet','abc'),('Price null',None),('Price bool',True),('Price array',[5]),('Price object',{'value':5})]:
 imp(title,[row|{'price':price}], 'import' if title in ('Price decimal >0','Price 1') else ('explore' if title in ('Price string numeric','Price bool','Price array','Price object') else 'rollback'),category='BVA / Types')
for title,changes in [('Name missing',{'name':None}),('Name empty',{'name':''}),('Name number',{'name':12}),('Name whitespace',{'name':'   '}),('Description Unicode',{'description':'Cà phê Việt'}),('Comma/quote literal JSON',{'description':'a, "b"'}),('SQL-like literal',{'description':"x'); DROP TABLE products;--"}),('Formula-like literal',{'description':'=1+1'})]:
 imp(title,[row|changes],'rollback' if title in ('Name missing','Name empty') else ('explore' if title in ('Name number','Name whitespace') else 'import'),category='Validation / Encoding',req='SEC-05; FR-16' if 'SQL' in title else 'FR-16')
imp('Mixed valid + missing name phải atomic rollback',[row,row|{'name':''}],'rollback',category='State')
imp('Mixed valid + price negative phải rollback',[row,row|{'price':-1}],'rollback',category='State')
imp('Empty array',[],'empty')
for title,body in [('products missing',{}),('products null',{'products':None}),('products object',{'products':row})]:
 add('FR16',title,'POST',I,'adminToken',body,'empty','Types')
imp('Duplicate rows chưa quy định',[row,row],'explore',category='Exploratory')
imp('Unknown category chưa quy định',[row|{'category_id':999999}],'explore',category='Exploratory')
imp('Optional columns absent',[{'name':'M5_IMPORT','price':1}],'explore',category='Exploratory')
add('FR16','RFC4180 qua frontend parser: API không nhận file','POST',I,'adminToken',None,'explore','CSV adapter',source='README.md FR-16; frontend-admin/src/App.jsx:364–392; api_specification.md §6.3')

assert all(sum(c['feature']==f for c in cases)==35 for f in ['FR04','FR11','FR16']),[(f,sum(c['feature']==f for c in cases)) for f in ['FR04','FR11','FR16']]
for c in cases:
 if c['feature']=='FR16' and c['input'] and isinstance(c['input'].get('products'),list):
  for n,r in enumerate(c['input']['products']):
   if isinstance(r,dict) and r.get('name'):r['name']=f"{c['id']}-{n}-"+str(r['name'])
revision=(ROOT/'tests/cases.original.json').exists()
dump('tests/cases.corrected.ai.json' if revision else 'tests/cases.original.json',cases)
for f in ['FR04','FR11','FR16']:
 txt=f'# {f} — Step G: consolidated AI cases\n\nAI_DRAFT; tất cả PENDING_HUMAN_REVIEW. Exact status/schema thiếu trong spec; xem certainty mỗi case.\n'
 for c in [x for x in cases if x['feature']==f]:
  txt+='\n## '+c['id']+' — '+c['objective']+'\n\n'
  for k,v in c.items():txt+=f'- **{k}**: '+(json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else str(v))+'\n'
 save(f'docs/ai-generation/{f}/G-test-design'+('.corrected-ai.md' if revision else '.md'),txt)
audit='# 02 — AI audit worksheet\n\nKhông có human approval. AI proposed classification không phải kết quả audit của sinh viên. Original bất biến: tests/cases.original.json. Correction proposals tách riêng; chưa có final human-reviewed suite.\n\n'
audit+='| Case | AI đề xuất | Lý do / vấn đề | Suggested correction | Human classification | Human correction | Approval |\n|---|---|---|---|---|---|---|\n'
for c in cases:
 issue='Thiếu contract về status/schema hoặc input policy; không thể tính PASS business.' if not c['executable'] else 'Business oracle có nguồn; exact schema/status cần phân biệt implementation-only.'
 audit+=f"| {c['id']} | {c['proposed_classification']} | {issue} Nguồn: {c['source']} | {'Chờ làm rõ requirement trước automation' if not c['executable'] else 'Giữ business invariant; không suy diễn error code'} | | | PENDING_HUMAN_REVIEW |\n"
audit+='\n## Review gate\n\nSinh viên điền classification VALID/INVALID/INCOMPLETE và correction từng ID; xác nhận rõ các ID duyệt. Chỉ sau đó tạo tests/cases.human-approved.json, ghi thời gian/người duyệt và cập nhật count. Không xem việc chạy AI_DRAFT là human approval.\n'
save('docs/02-ai-test-audit.md',audit)
dump('tests/corrections.proposed.json',[{'id':c['id'],'original_ref':'cases.original.json','proposed_classification':c['proposed_classification'],'suggested_correction':'Resolve contract' if not c['executable'] else 'Retain source-qualified oracle','human_classification':None,'human_correction':None,'approval':'PENDING_HUMAN_REVIEW'} for c in cases])
gap='# Student-authored extension worksheet\n\n15 ô trống, chưa phải test cases. Không tính việc duyệt một gợi ý AI là tự tác giả; đề PDF yêu cầu cases **of your own**.\n\n'
for f in ['FR04','FR11','FR16']:
 gap+=f'## {f}\n\n| Slot | Objective tự viết | Nguồn requirement | Input/precondition | Steps | Expected/state | Vì sao AI bỏ sót | Evidence |\n|---|---|---|---|---|---|---|---|\n'
 for i in range(1,6):gap+=f'| {f}-STUDENT-{i:02d} | | | | | | | |\n'
gap+='\n## Gợi ý gap riêng (AI_DRAFT, không tính là student cases)\n\nFR04: coverage concurrent update, missing-field semantics còn thiếu vì contract mơ hồ. FR11: khả năng thay đổi quyền sở hữu ngoài API chưa có thao tác được phép trong M5. FR16: adapter file extension/encoding/quoted newline chưa có browser evidence. Sinh viên tự phân tích thêm, chọn tình huống mới và giải thích, không chép gợi ý thành authored case.\n'
save('docs/student-extensions/worksheet.md',gap)
save('postman/fixtures/valid.csv','name,price,description,imageUrl,category_id\nM5 fixture,10000,"a, ""b""",,1\n')
save('postman/fixtures/mixed-invalid.csv','name,price,description,imageUrl,category_id\nM5 valid,10000,valid,,1\nM5 invalid,-1,invalid,,1\n')
save('postman/fixtures/header-only.csv','name,price,description,imageUrl,category_id\n')
dump('postman/data/smoke.json',[{'expectedUserId':101},{'expectedUserId':101}])
envkeys=['baseUrl','studentId','userToken','otherUserToken','emptyUserToken','adminToken','invalidToken','expiredToken','tamperedToken','userId','otherUserId','orderId','otherUserOrderId','expectedUserId']
dump('postman/environment.json',{'name':'M5 template — không chứa token','values':[{'key':k,'value':{'baseUrl':'http://127.0.0.1:3000','studentId':'23120330','userId':'101','otherUserId':'102','orderId':'201','otherUserOrderId':'203','expectedUserId':'101'}.get(k,''),'enabled':True} for k in envkeys],'_postman_variable_scope':'environment'})
print(json.dumps({'generated':len(cases),'executable':sum(c['executable'] for c in cases),'blocked':sum(not c['executable'] for c in cases)}))
