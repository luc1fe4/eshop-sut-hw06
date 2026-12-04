from pathlib import Path
import json
r=Path(__file__).resolve().parents[1]
def load(p):return json.loads((r/p).read_text('utf8'))
def save(p,x):(r/p).write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf8')
schemas={
 'profile':{'type':'object','required':['id','name','email','role'],'properties':{'id':{'type':'integer'},'name':{'type':'string'},'email':{'type':'string'},'role':{'type':'string'}}},
 'order':{'type':'object','required':['id','user_id','total_amount','status','created_at'],'properties':{'id':{'type':'integer'},'user_id':{'type':'integer'},'total_amount':{'type':'number'},'status':{'type':'string','enum':['pending','confirmed','shipping','delivered','canceled']},'created_at':{'type':'string'}}},
 'import':{'type':'object','required':['inserted','errors','message'],'properties':{'inserted':{'type':'integer'},'errors':{'type':'array','items':{'type':'string'}},'message':{'type':'string'}}},
 'error':{'type':'object','required':['error'],'properties':{'error':{'type':'string'}}},
 'update':{'type':'object','required':['message'],'properties':{'message':{'type':'string'}}}
}
schemas['list']={'type':'array','items':{'$ref':'#/order'}}
save('tests/schemas.json',{'status':'IMPLEMENTATION_ONLY minimum derived schemas, not exact API specification schemas','schemas':schemas})
cases=load('tests/cases.corrected.ai.json')
for c in cases:
 if c['id'] in ['M5-FR04-TC025','M5-FR04-TC026']:
  c.update(oracle='explore',executable=False,execution='BLOCKED',certainty='UNSPECIFIED',proposed_classification='INCOMPLETE',expected_http='UNSPECIFIED — optional/empty/null phone policy chưa được quy định',expected_state='Chưa có oracle: cần làm rõ phone có optional và cho phép clear bằng null/empty hay không')
rules={
 'profile':'id đúng fixture token; chỉ diagnostic exposure, không coi SELECT * là exact schema',
 'list':'Danh sách đủ known IDs của owner; mỗi user_id đúng; C trả[]; database orders nguyên vẹn',
 'detail':'id/owner/amount/status bằng fixture; ngày là string',
 'auth401':'JWT thiếu:401 và error string là middleware baseline, không business exact code',
 'auth403':'JWT sai/expired/tampered:403 và error string là middleware baseline',
 'deny':'4xx refusal; không lộ order và không insert product; exact code UNSPECIFIED',
 'update':'2xx; read-after-write ba editable fields đúng input và không đổi id',
 'readonly':'Reject hoặc ignore extra field; email/password phải giữ nguyên qua GET',
 'role':'Reject hoặc ignore role field; GET role phải giữ nguyên',
 'rejectphone':'Không persist phone sai; response4xx như rejection policy derived, exact code UNSPECIFIED',
 'import':'inserted bằng số rows; DB từng giá trị đúng input; báo lỗi qua errors array',
 'rollback':'inserted=0 và DB prefix có0 rows dù có dòng hợp lệ; errors phải giải thích lỗi',
 'empty':'400 + error string theo implementation-only baseline',
 'explore':'UNSPECIFIED; BLOCKED đến khi requirement được làm rõ; không fake PASS'
}
for c in cases:
 o=c['oracle'];key={'auth401':'error','auth403':'error','empty':'error','detail':'order','rollback':'import','readonly':'update','role':'update','rejectphone':'error'}.get(o,o)
 c['expected_response']={'schema_ref':'tests/schemas.json#/schemas/'+key if key in schemas else None,'schema_authority':'IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED','semantic_assertions':rules[o],'content_type':'application/json (implementation baseline); deny exact response shape unspecified'}
save('tests/cases.corrected.ai.json',cases)
diffids={d['id'] for d in load('tests/fixture-corrections.json')}
proposals=[]
text='# 02 — Human audit worksheet\n\nTất cả PENDING_HUMAN_REVIEW. Original: tests/cases.original.json; corrected AI: tests/cases.corrected.ai.json; không có human final. Các schema tag ngắn trong original chưa đủ rõ: đề xuất INCOMPLETE.11 fixture originals có aliasing: đề xuất INVALID. Các corrected cases dùng schemas.json + semantic assertions, vẫn chờ human approval.\n\n|Case|Original objective|AI đề xuất|Lý do / source|Suggested correction|Human classification|Human correction|Approval|\n|---|---|---|---|---|---|---|---|\n'
for c in load('tests/cases.original.json'):
 cls='INVALID' if c['id'] in diffids else 'INCOMPLETE'
 issue='Fixture prefix bị shared mutable alias ghi đè; response oracle tag chưa rõ' if cls=='INVALID' else 'Response/schema chỉ ghi oracle tag; cần schema reference + semantic invariant'
 correction='Deep copy fixture và dùng corrected AI contract' if cls=='INVALID' else 'Dùng schemas.json minimum derived; giữ BLOCKED khi unknown contract'
 proposals.append({'id':c['id'],'original_ref':'cases.original.json','proposed_classification':cls,'issues':issue,'source':c['source'],'suggested_correction':correction,'corrected_ref':'cases.corrected.ai.json#'+c['id'],'human_classification':None,'human_correction':None,'approval':'PENDING_HUMAN_REVIEW'})
 text+=f"|{c['id']}|{c['objective']}|{cls}|{issue}. {c['source']}|{correction}|||PENDING_HUMAN_REVIEW|\n"
text+='\n## Review gate\n\nSinh viên đọc original và corrected theo từng ID, tự điền VALID/INVALID/INCOMPLETE, correction và nêu rõ ID chấp thuận. Chỉ sau explicit approval mới tạo cases.human-approved.json; execution không tự duyệt. Source uncertainty và exact schemas cần đối chiếu với giảng viên khi thiếu. Không silently rewrite originals.\n'
(r/'docs/02-ai-test-audit.md').write_text(text,encoding='utf8')
save('tests/corrections.proposed.json',proposals)
for f in ['FR04','FR11','FR16']:
 text='# '+f+' — Corrected AI design\n\nAI_DRAFT / PENDING_HUMAN_REVIEW. Original giữ trong G-test-design.md.\n'
 for c in cases:
  if c['feature']==f:text+='\n## '+c['id']+'\n\n```json\n'+json.dumps(c,ensure_ascii=False,indent=2)+'\n```\n'
 (r/f'docs/ai-generation/{f}/G-test-design.corrected-ai.md').write_text(text,encoding='utf8')
print('105 original case audit proposals; corrected schema/semantic references saved separately.')
