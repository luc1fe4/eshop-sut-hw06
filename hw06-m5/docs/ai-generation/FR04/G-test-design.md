# FR04 — Step G: consolidated AI cases

AI_DRAFT; tất cả PENDING_HUMAN_REVIEW. Exact status/schema thiếu trong spec; xem certainty mỗi case.

## M5-FR04-TC001 — Đọc profile user A

- **id**: M5-FR04-TC001
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: GET
- **category**: Schema
- **requirement**: FR-04
- **objective**: Đọc profile user A
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: None
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 200 IMPLEMENTATION_ONLY
- **expected_response**: profile
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: profile
- **executable**: True

## M5-FR04-TC002 — Đọc profile user B

- **id**: M5-FR04-TC002
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: GET
- **category**: Ownership
- **requirement**: FR-04
- **objective**: Đọc profile user B
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: None
- **token**: otherUserToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 200 IMPLEMENTATION_ONLY
- **expected_response**: profile
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: profile
- **executable**: True

## M5-FR04-TC003 — Đọc profile admin

- **id**: M5-FR04-TC003
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: GET
- **category**: Domain
- **requirement**: FR-04
- **objective**: Đọc profile admin
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: None
- **token**: adminToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 200 IMPLEMENTATION_ONLY
- **expected_response**: profile
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: profile
- **executable**: True

## M5-FR04-TC004 — GET: thiếu JWT

- **id**: M5-FR04-TC004
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: GET
- **category**: Auth
- **requirement**: SEC-02
- **objective**: GET: thiếu JWT
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: None
- **token**: 
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 401 IMPLEMENTATION_ONLY
- **expected_response**: auth401
- **expected_state**: Không mutate
- **security**: SEC-02
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth401
- **executable**: True

## M5-FR04-TC005 — GET: JWT sai

- **id**: M5-FR04-TC005
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: GET
- **category**: Auth
- **requirement**: SEC-02
- **objective**: GET: JWT sai
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: None
- **token**: invalidToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 403 IMPLEMENTATION_ONLY
- **expected_response**: auth403
- **expected_state**: Không mutate
- **security**: SEC-02
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth403
- **executable**: True

## M5-FR04-TC006 — GET: JWT hết hạn

- **id**: M5-FR04-TC006
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: GET
- **category**: Auth
- **requirement**: SEC-02
- **objective**: GET: JWT hết hạn
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: None
- **token**: expiredToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 403 IMPLEMENTATION_ONLY
- **expected_response**: auth403
- **expected_state**: Không mutate
- **security**: SEC-02
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth403
- **executable**: True

## M5-FR04-TC007 — GET: JWT sửa payload

- **id**: M5-FR04-TC007
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: GET
- **category**: Auth
- **requirement**: SEC-02
- **objective**: GET: JWT sửa payload
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: None
- **token**: tamperedToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 403 IMPLEMENTATION_ONLY
- **expected_response**: auth403
- **expected_state**: Không mutate
- **security**: SEC-02
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth403
- **executable**: True

## M5-FR04-TC008 — PUT: thiếu JWT

- **id**: M5-FR04-TC008
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: Auth
- **requirement**: SEC-02
- **objective**: PUT: thiếu JWT
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678"}
- **token**: 
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 401 IMPLEMENTATION_ONLY
- **expected_response**: auth401
- **expected_state**: Không mutate
- **security**: SEC-02
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth401
- **executable**: True

## M5-FR04-TC009 — PUT: JWT sai

- **id**: M5-FR04-TC009
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: Auth
- **requirement**: SEC-02
- **objective**: PUT: JWT sai
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678"}
- **token**: invalidToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 403 IMPLEMENTATION_ONLY
- **expected_response**: auth403
- **expected_state**: Không mutate
- **security**: SEC-02
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth403
- **executable**: True

## M5-FR04-TC010 — PUT: JWT hết hạn

- **id**: M5-FR04-TC010
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: Auth
- **requirement**: SEC-02
- **objective**: PUT: JWT hết hạn
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678"}
- **token**: expiredToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 403 IMPLEMENTATION_ONLY
- **expected_response**: auth403
- **expected_state**: Không mutate
- **security**: SEC-02
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth403
- **executable**: True

## M5-FR04-TC011 — PUT: JWT sửa payload

- **id**: M5-FR04-TC011
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: Auth
- **requirement**: SEC-02
- **objective**: PUT: JWT sửa payload
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678"}
- **token**: tamperedToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: 403 IMPLEMENTATION_ONLY
- **expected_response**: auth403
- **expected_state**: Không mutate
- **security**: SEC-02
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: auth403
- **executable**: True

## M5-FR04-TC012 — Phone 10 digits

- **id**: M5-FR04-TC012
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: State
- **requirement**: FR-04
- **objective**: Phone 10 digits
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: update
- **expected_state**: Thay ba trường editable; GET read-after-write
- **security**: FR-04
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: update
- **executable**: True

## M5-FR04-TC013 — Phone 11 digits

- **id**: M5-FR04-TC013
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: State
- **requirement**: FR-04
- **objective**: Phone 11 digits
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "01234567890"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: update
- **expected_state**: Thay ba trường editable; GET read-after-write
- **security**: FR-04
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: update
- **executable**: True

## M5-FR04-TC014 — Tên tiếng Việt

- **id**: M5-FR04-TC014
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: State
- **requirement**: FR-04
- **objective**: Tên tiếng Việt
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "Đặng Thị Ánh", "shipping_address": "123 Lê Lợi", "phone": "0912345678"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: update
- **expected_state**: Thay ba trường editable; GET read-after-write
- **security**: FR-04
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: update
- **executable**: True

## M5-FR04-TC015 — Địa chỉ có comma/quotes

- **id**: M5-FR04-TC015
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: State
- **requirement**: FR-04
- **objective**: Địa chỉ có comma/quotes
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "12, đường \"A\"", "phone": "0912345678"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: update
- **expected_state**: Thay ba trường editable; GET read-after-write
- **security**: FR-04
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: update
- **executable**: True

## M5-FR04-TC016 — Tên SQL-like literal

- **id**: M5-FR04-TC016
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: State
- **requirement**: FR-04; SEC-05
- **objective**: Tên SQL-like literal
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 O'Neil; --", "shipping_address": "123 Lê Lợi", "phone": "0912345678"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: update
- **expected_state**: Thay ba trường editable; GET read-after-write
- **security**: FR-04; SEC-05
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: update
- **executable**: True

## M5-FR04-TC017 — Update lặp cùng giá trị

- **id**: M5-FR04-TC017
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: State
- **requirement**: FR-04
- **objective**: Update lặp cùng giá trị
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: update
- **expected_state**: Thay ba trường editable; GET read-after-write
- **security**: FR-04
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: update
- **executable**: True

## M5-FR04-TC018 — Cập nhật chỉ own hồ sơ với id B

- **id**: M5-FR04-TC018
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: State
- **requirement**: FR-04
- **objective**: Cập nhật chỉ own hồ sơ với id B
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678", "id": 102, "user_id": 102}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: update
- **expected_state**: Thay ba trường editable; GET read-after-write
- **security**: FR-04
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: update
- **executable**: True

## M5-FR04-TC019 — Phone 9 digits

- **id**: M5-FR04-TC019
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: BVA / Types
- **requirement**: FR-04
- **objective**: Phone 9 digits
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "012345678"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rejectphone
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rejectphone
- **executable**: True

## M5-FR04-TC020 — Phone 12 digits

- **id**: M5-FR04-TC020
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: BVA / Types
- **requirement**: FR-04
- **objective**: Phone 12 digits
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "012345678901"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rejectphone
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rejectphone
- **executable**: True

## M5-FR04-TC021 — Phone sai prefix

- **id**: M5-FR04-TC021
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: BVA / Types
- **requirement**: FR-04
- **objective**: Phone sai prefix
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "1912345678"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rejectphone
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rejectphone
- **executable**: True

## M5-FR04-TC022 — Phone alphabet

- **id**: M5-FR04-TC022
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: BVA / Types
- **requirement**: FR-04
- **objective**: Phone alphabet
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0abcdefghi"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rejectphone
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rejectphone
- **executable**: True

## M5-FR04-TC023 — Phone whitespace

- **id**: M5-FR04-TC023
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: BVA / Types
- **requirement**: FR-04
- **objective**: Phone whitespace
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "09123 5678"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rejectphone
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rejectphone
- **executable**: True

## M5-FR04-TC024 — Phone dấu cộng

- **id**: M5-FR04-TC024
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: BVA / Types
- **requirement**: FR-04
- **objective**: Phone dấu cộng
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "+84912345678"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rejectphone
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rejectphone
- **executable**: True

## M5-FR04-TC025 — Phone rỗng

- **id**: M5-FR04-TC025
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: BVA / Types
- **requirement**: FR-04
- **objective**: Phone rỗng
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": ""}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rejectphone
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rejectphone
- **executable**: True

## M5-FR04-TC026 — Phone null

- **id**: M5-FR04-TC026
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: BVA / Types
- **requirement**: FR-04
- **objective**: Phone null
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": null}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rejectphone
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rejectphone
- **executable**: True

## M5-FR04-TC027 — Phone number

- **id**: M5-FR04-TC027
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: BVA / Types
- **requirement**: FR-04
- **objective**: Phone number
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": 912345678}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rejectphone
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rejectphone
- **executable**: True

## M5-FR04-TC028 — Phone array

- **id**: M5-FR04-TC028
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: BVA / Types
- **requirement**: FR-04
- **objective**: Phone array
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": ["0912345678"]}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rejectphone
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rejectphone
- **executable**: True

## M5-FR04-TC029 — Phone object

- **id**: M5-FR04-TC029
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: BVA / Types
- **requirement**: FR-04
- **objective**: Phone object
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": {"value": "0912345678"}}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: rejectphone
- **expected_state**: Không mutate
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: rejectphone
- **executable**: True

## M5-FR04-TC030 — Không được đổi email

- **id**: M5-FR04-TC030
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: Security
- **requirement**: FR-04 (API readonly suy ra từ basic fields)
- **objective**: Không được đổi email
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678", "email": "changed@example.invalid"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: readonly
- **expected_state**: Không mutate
- **security**: FR-04 (API readonly suy ra từ basic fields)
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: readonly
- **executable**: True

## M5-FR04-TC031 — Không đổi password

- **id**: M5-FR04-TC031
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: Security
- **requirement**: FR-04 (API readonly suy ra từ basic fields)
- **objective**: Không đổi password
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678", "password": "Changed123!"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: readonly
- **expected_state**: Không mutate
- **security**: FR-04 (API readonly suy ra từ basic fields)
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: SPECIFIED business / IMPLEMENTATION_ONLY status-schema
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: readonly
- **executable**: True

## M5-FR04-TC032 — Không tự nâng role admin

- **id**: M5-FR04-TC032
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: Security
- **requirement**: SEC-06
- **objective**: Không tự nâng role admin
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678", "role": "admin"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: role
- **expected_state**: Không mutate
- **security**: SEC-06
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: CONFLICTING
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: VALID
- **execution**: NEEDS_EVIDENCE
- **evidence**: 
- **oracle**: role
- **executable**: True

## M5-FR04-TC033 — Thiếu name

- **id**: M5-FR04-TC033
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: Exploratory
- **requirement**: FR-04
- **objective**: Thiếu name
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"phone": "0912345678", "shipping_address": "A"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Thay ba trường editable; GET read-after-write
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False

## M5-FR04-TC034 — Concurrent update policy

- **id**: M5-FR04-TC034
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: Exploratory
- **requirement**: FR-04
- **objective**: Concurrent update policy
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "M5 Nguyễn An", "shipping_address": "123 Lê Lợi", "phone": "0912345678"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Thay ba trường editable; GET read-after-write
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False

## M5-FR04-TC035 — Name length chưa có max

- **id**: M5-FR04-TC035
- **feature**: FR04
- **endpoint**: /api/users/me
- **method**: PUT
- **category**: Exploratory
- **requirement**: FR-04
- **objective**: Name length chưa có max
- **preconditions**: Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.
- **input**: {"name": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA", "shipping_address": "123 Lê Lợi", "phone": "0912345678"}
- **token**: userToken
- **steps**: ["Khởi tạo fixture cô lập bằng run-suite.cjs", "Gửi request với X-Student-Id: 23120330", "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"]
- **expected_http**: UNSPECIFIED — không gán status chính xác
- **expected_response**: explore
- **expected_state**: Thay ba trường editable; GET read-after-write
- **security**: Xem requirements-traceability.md
- **source**: README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)
- **certainty**: UNSPECIFIED
- **ai_classification**: AI_DRAFT
- **human_audit**: PENDING_HUMAN_REVIEW
- **proposed_classification**: INCOMPLETE
- **execution**: BLOCKED
- **evidence**: 
- **oracle**: explore
- **executable**: False
