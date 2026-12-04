# AI-driven API test generator — design

AI_DRAFT / PENDING_HUMAN_REVIEW. Agent Skill điều phối AI bằng source-grounded stages A–G. Script local chỉ validate/render bộ case đã tạo, không giả vờ gọi một LLM trong runtime.

Input: spec paths, selected FR IDs, security requirements từ SRS, min35, constraints và source SHA256. Output: A–F Markdown, structured case JSON với source/certainty/oracle, corrections riêng, blocked register và Postman export. Data contract sử dụng tests/cases.original.json. Human fields ban đầu null/pending; không có code tự duyệt.

Design alternatives: LLM single-pass nhanh nhưng mất intermediate reasoning; sequential stages giữ provenance và giảm schema hallucination. Direct text-to-collection dễ sai status; structured cases + deterministic renderer kiểm được count và request headers. Separate executor cô lập state và không cho generator sửa SUT. Source drift phải làm reanalysis, không silently tái dùng suite.

Pseudocode:
```text
load sources and compute hashes
for each selected feature:
  extract inputs, outputs, constraints and unknowns; save A
  partition every meaningful parameter; save B
  derive only sourced boundaries; save C
  derive sequences within feature scope; save D
  map applicable security requirements; save E
  separate specified schema from minimum derived schema; save F
  consolidate cases with IDs, sources, oracle and provenance; save G
validate unique IDs, min count, scope, required fields, review states
block cases without a defensible oracle
write human audit proposals separately
export draft collection, marking it unreviewed
run only on isolated authorized fixtures; preserve raw evidence locally
join actual results to IDs; never infer review/authoring from execution
```

Demo: `python scripts/generator-demo.py --feature FR04` từ hw06-m5. Demo kiểm source fingerprints, validates dataset, xuất FR04 case/schema/analysis artifacts; đây là deterministic replay của AI outputs thật trong phiên này, không phải demo một LLM API chưa chạy. Muốn generation cho spec mới: invoke skill trong phiên AI, chạy A–F theo nguồn mới trước khi render. Video YouTube còn NEEDS_EVIDENCE, không bịa URL.
