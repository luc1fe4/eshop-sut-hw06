# FR16 — Step G: consolidated AI cases

AI_DRAFT; tất cả PENDING_HUMAN_REVIEW. Exact status/schema thiếu trong spec; xem certainty mỗi case.

## M5-FR16-TC001 — Một dòng hợp lệ

- **id**: M5-FR16-TC001
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Domain
- **requirement**: FR-16
- **objective**: Một dòng hợp lệ
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 200 IMPLEMENTATION_ONLY
- **expected_response**: import
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: import
- **executable**: True

## M5-FR16-TC002 — Hai dòng hợp lệ

- **id**: M5-FR16-TC002
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Domain
- **requirement**: FR-16
- **objective**: Hai dòng hợp lệ
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}, {"name": "M5-FR16-TC002-1-M5_IMPORT_2", "price": 20000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 200 IMPLEMENTATION_ONLY
- **expected_response**: import
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: import
- **executable**: True

## M5-FR16-TC003 — Anonymous

- **id**: M5-FR16-TC003
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Auth
- **requirement**: SEC-02; SEC-03
- **objective**: Anonymous
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: 
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 401 IMPLEMENTATION_ONLY
- **expected_response**: auth401
- **expected_state**: Không mutate
- **security**: SEC-02; SEC-03
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth401
- **executable**: True

## M5-FR16-TC004 — Invalid JWT

- **id**: M5-FR16-TC004
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Auth
- **requirement**: SEC-02; SEC-03
- **objective**: Invalid JWT
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: invalidToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 403 IMPLEMENTATION_ONLY
- **expected_response**: auth403
- **expected_state**: Không mutate
- **security**: SEC-02; SEC-03
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth403
- **executable**: True

## M5-FR16-TC005 — Expired JWT

- **id**: M5-FR16-TC005
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Auth
- **requirement**: SEC-02; SEC-03
- **objective**: Expired JWT
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: expiredToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 403 IMPLEMENTATION_ONLY
- **expected_response**: auth403
- **expected_state**: Không mutate
- **security**: SEC-02; SEC-03
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth403
- **executable**: True

## M5-FR16-TC006 — Tampered JWT

- **id**: M5-FR16-TC006
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Auth
- **requirement**: SEC-02; SEC-03
- **objective**: Tampered JWT
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: tamperedToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 403 IMPLEMENTATION_ONLY
- **expected_response**: auth403
- **expected_state**: Không mutate
- **security**: SEC-02; SEC-03
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth403
- **executable**: True

## M5-FR16-TC007 — User không phải admin

- **id**: M5-FR16-TC007
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Auth
- **requirement**: SEC-02; SEC-03
- **objective**: User không phải admin
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: otherUserToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: deny
- **expected_state**: Không mutate
- **security**: SEC-02; SEC-03
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: deny
- **executable**: True

## M5-FR16-TC008 — Price 0

- **id**: M5-FR16-TC008
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: BVA / Types
- **requirement**: FR-16
- **objective**: Price 0
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC008-0-M5_IMPORT", "price": 0, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rollback
- **expected_state**: Không mutate
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rollback
- **executable**: True

## M5-FR16-TC009 — Price -1

- **id**: M5-FR16-TC009
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: BVA / Types
- **requirement**: FR-16
- **objective**: Price -1
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC009-0-M5_IMPORT", "price": -1, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rollback
- **expected_state**: Không mutate
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rollback
- **executable**: True

## M5-FR16-TC010 — Price decimal >0

- **id**: M5-FR16-TC010
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: BVA / Types
- **requirement**: FR-16
- **objective**: Price decimal >0
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC010-0-M5_IMPORT", "price": 0.01, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 200 IMPLEMENTATION_ONLY
- **expected_response**: import
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: import
- **executable**: True

## M5-FR16-TC011 — Price 1

- **id**: M5-FR16-TC011
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: BVA / Types
- **requirement**: FR-16
- **objective**: Price 1
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC011-0-M5_IMPORT", "price": 1, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 200 IMPLEMENTATION_ONLY
- **expected_response**: import
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: import
- **executable**: True

## M5-FR16-TC012 — Price string numeric

- **id**: M5-FR16-TC012
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: BVA / Types
- **requirement**: FR-16
- **objective**: Price string numeric
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC012-0-M5_IMPORT", "price": "10000", "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False

## M5-FR16-TC013 — Price alphabet

- **id**: M5-FR16-TC013
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: BVA / Types
- **requirement**: FR-16
- **objective**: Price alphabet
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC013-0-M5_IMPORT", "price": "abc", "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rollback
- **expected_state**: Không mutate
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rollback
- **executable**: True

## M5-FR16-TC014 — Price null

- **id**: M5-FR16-TC014
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: BVA / Types
- **requirement**: FR-16
- **objective**: Price null
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC014-0-M5_IMPORT", "price": null, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rollback
- **expected_state**: Không mutate
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rollback
- **executable**: True

## M5-FR16-TC015 — Price bool

- **id**: M5-FR16-TC015
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: BVA / Types
- **requirement**: FR-16
- **objective**: Price bool
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC015-0-M5_IMPORT", "price": true, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False

## M5-FR16-TC016 — Price array

- **id**: M5-FR16-TC016
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: BVA / Types
- **requirement**: FR-16
- **objective**: Price array
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC016-0-M5_IMPORT", "price": [5], "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False

## M5-FR16-TC017 — Price object

- **id**: M5-FR16-TC017
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: BVA / Types
- **requirement**: FR-16
- **objective**: Price object
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC017-0-M5_IMPORT", "price": {"value": 5}, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False

## M5-FR16-TC018 — Name missing

- **id**: M5-FR16-TC018
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Validation / Encoding
- **requirement**: FR-16
- **objective**: Name missing
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": null, "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rollback
- **expected_state**: Không mutate
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rollback
- **executable**: True

## M5-FR16-TC019 — Name empty

- **id**: M5-FR16-TC019
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Validation / Encoding
- **requirement**: FR-16
- **objective**: Name empty
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rollback
- **expected_state**: Không mutate
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rollback
- **executable**: True

## M5-FR16-TC020 — Name number

- **id**: M5-FR16-TC020
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Validation / Encoding
- **requirement**: FR-16
- **objective**: Name number
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC020-0-12", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False

## M5-FR16-TC021 — Name whitespace

- **id**: M5-FR16-TC021
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Validation / Encoding
- **requirement**: FR-16
- **objective**: Name whitespace
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC021-0-   ", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False

## M5-FR16-TC022 — Description Unicode

- **id**: M5-FR16-TC022
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Validation / Encoding
- **requirement**: FR-16
- **objective**: Description Unicode
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC022-0-M5_IMPORT", "price": 10000, "description": "Cà phê Việt", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 200 IMPLEMENTATION_ONLY
- **expected_response**: import
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: import
- **executable**: True

## M5-FR16-TC023 — Comma/quote literal JSON

- **id**: M5-FR16-TC023
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Validation / Encoding
- **requirement**: FR-16
- **objective**: Comma/quote literal JSON
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC023-0-M5_IMPORT", "price": 10000, "description": "a, \"b\"", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 200 IMPLEMENTATION_ONLY
- **expected_response**: import
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: import
- **executable**: True

## M5-FR16-TC024 — SQL-like literal

- **id**: M5-FR16-TC024
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Validation / Encoding
- **requirement**: SEC-05; FR-16
- **objective**: SQL-like literal
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC024-0-M5_IMPORT", "price": 10000, "description": "x'); DROP TABLE products;--", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 200 IMPLEMENTATION_ONLY
- **expected_response**: import
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: SEC-05; FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: import
- **executable**: True

## M5-FR16-TC025 — Formula-like literal

- **id**: M5-FR16-TC025
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Validation / Encoding
- **requirement**: FR-16
- **objective**: Formula-like literal
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC025-0-M5_IMPORT", "price": 10000, "description": "=1+1", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 200 IMPLEMENTATION_ONLY
- **expected_response**: import
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: import
- **executable**: True

## M5-FR16-TC026 — Mixed valid + missing name phải atomic rollback

- **id**: M5-FR16-TC026
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: State
- **requirement**: FR-16
- **objective**: Mixed valid + missing name phải atomic rollback
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}, {"name": "", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rollback
- **expected_state**: Không mutate
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rollback
- **executable**: True

## M5-FR16-TC027 — Mixed valid + price negative phải rollback

- **id**: M5-FR16-TC027
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: State
- **requirement**: FR-16
- **objective**: Mixed valid + price negative phải rollback
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}, {"name": "M5-FR16-TC027-1-M5_IMPORT", "price": -1, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rollback
- **expected_state**: Không mutate
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rollback
- **executable**: True

## M5-FR16-TC028 — Empty array

- **id**: M5-FR16-TC028
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Domain
- **requirement**: FR-16
- **objective**: Empty array
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": []}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: empty
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: empty
- **executable**: True

## M5-FR16-TC029 — products missing

- **id**: M5-FR16-TC029
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Types
- **requirement**: FR-16
- **objective**: products missing
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: empty
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: empty
- **executable**: True

## M5-FR16-TC030 — products null

- **id**: M5-FR16-TC030
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Types
- **requirement**: FR-16
- **objective**: products null
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": null}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: empty
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: empty
- **executable**: True

## M5-FR16-TC031 — products object

- **id**: M5-FR16-TC031
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Types
- **requirement**: FR-16
- **objective**: products object
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": {"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: empty
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: empty
- **executable**: True

## M5-FR16-TC032 — Duplicate rows chưa quy định

- **id**: M5-FR16-TC032
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Exploratory
- **requirement**: FR-16
- **objective**: Duplicate rows chưa quy định
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}, {"name": "M5-FR16-TC032-1-M5-FR16-TC032-0-M5-FR16-TC027-0-M5-FR16-TC026-0-M5-FR16-TC007-0-M5-FR16-TC006-0-M5-FR16-TC005-0-M5-FR16-TC004-0-M5-FR16-TC003-0-M5-FR16-TC002-0-M5-FR16-TC001-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False

## M5-FR16-TC033 — Unknown category chưa quy định

- **id**: M5-FR16-TC033
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Exploratory
- **requirement**: FR-16
- **objective**: Unknown category chưa quy định
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC033-0-M5_IMPORT", "price": 10000, "description": "Mô tả", "imageUrl": "", "category_id": 999999}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False

## M5-FR16-TC034 — Optional columns absent

- **id**: M5-FR16-TC034
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: Exploratory
- **requirement**: FR-16
- **objective**: Optional columns absent
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"products": [{"name": "M5-FR16-TC034-0-M5_IMPORT", "price": 1}]}
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: FR-16
- **source**: README.md FR-16; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False

## M5-FR16-TC035 — RFC4180 qua frontend parser: API không nhận file

- **id**: M5-FR16-TC035
- **feature**: FR16
- **endpoint**: /api/admin/import-products
- **method**: POST
- **category**: CSV adapter
- **requirement**: FR-16
- **objective**: RFC4180 qua frontend parser: API không nhận file
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: None
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Insert batch hợp lệ; oracle DB theo prefix TC; reset chỉ database cô lập
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-16; frontend-admin/src/App.jsx:364–392; api_specification.md §6.3
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False
