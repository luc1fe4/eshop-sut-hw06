# FR04 — Corrected AI design

AI_DRAFT / PENDING_HUMAN_REVIEW. Original giữ trong G-test-design.md.

## M5-FR04-TC001

```json
{
  "id": "M5-FR04-TC001",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "GET",
  "category": "Schema",
  "requirement": "FR-04",
  "objective": "Đọc profile user A",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "200 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/profile",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "id đúng fixture token; chỉ diagnostic exposure, không coi SELECT * là exact schema",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "profile",
  "executable": true
}
```

## M5-FR04-TC002

```json
{
  "id": "M5-FR04-TC002",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "GET",
  "category": "Ownership",
  "requirement": "FR-04",
  "objective": "Đọc profile user B",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
  "token": "otherUserToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "200 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/profile",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "id đúng fixture token; chỉ diagnostic exposure, không coi SELECT * là exact schema",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "profile",
  "executable": true
}
```

## M5-FR04-TC003

```json
{
  "id": "M5-FR04-TC003",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "GET",
  "category": "Domain",
  "requirement": "FR-04",
  "objective": "Đọc profile admin",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
  "token": "adminToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "200 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/profile",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "id đúng fixture token; chỉ diagnostic exposure, không coi SELECT * là exact schema",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "profile",
  "executable": true
}
```

## M5-FR04-TC004

```json
{
  "id": "M5-FR04-TC004",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "GET: thiếu JWT",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
  "token": "",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "401 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "JWT thiếu:401 và error string là middleware baseline, không business exact code",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "SEC-02",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "auth401",
  "executable": true
}
```

## M5-FR04-TC005

```json
{
  "id": "M5-FR04-TC005",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "GET: JWT sai",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
  "token": "invalidToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "403 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "JWT sai/expired/tampered:403 và error string là middleware baseline",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "SEC-02",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "auth403",
  "executable": true
}
```

## M5-FR04-TC006

```json
{
  "id": "M5-FR04-TC006",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "GET: JWT hết hạn",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
  "token": "expiredToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "403 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "JWT sai/expired/tampered:403 và error string là middleware baseline",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "SEC-02",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "auth403",
  "executable": true
}
```

## M5-FR04-TC007

```json
{
  "id": "M5-FR04-TC007",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "GET: JWT sửa payload",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
  "token": "tamperedToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "403 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "JWT sai/expired/tampered:403 và error string là middleware baseline",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "SEC-02",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "auth403",
  "executable": true
}
```

## M5-FR04-TC008

```json
{
  "id": "M5-FR04-TC008",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "PUT: thiếu JWT",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678"
  },
  "token": "",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "401 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "JWT thiếu:401 và error string là middleware baseline, không business exact code",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "SEC-02",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "auth401",
  "executable": true
}
```

## M5-FR04-TC009

```json
{
  "id": "M5-FR04-TC009",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "PUT: JWT sai",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678"
  },
  "token": "invalidToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "403 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "JWT sai/expired/tampered:403 và error string là middleware baseline",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "SEC-02",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "auth403",
  "executable": true
}
```

## M5-FR04-TC010

```json
{
  "id": "M5-FR04-TC010",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "PUT: JWT hết hạn",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678"
  },
  "token": "expiredToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "403 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "JWT sai/expired/tampered:403 và error string là middleware baseline",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "SEC-02",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "auth403",
  "executable": true
}
```

## M5-FR04-TC011

```json
{
  "id": "M5-FR04-TC011",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "PUT: JWT sửa payload",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678"
  },
  "token": "tamperedToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "403 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "JWT sai/expired/tampered:403 và error string là middleware baseline",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "SEC-02",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "auth403",
  "executable": true
}
```

## M5-FR04-TC012

```json
{
  "id": "M5-FR04-TC012",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "State",
  "requirement": "FR-04",
  "objective": "Phone 10 digits",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/update",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "2xx; read-after-write ba editable fields đúng input và không đổi id",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Thay ba trường editable; GET read-after-write",
  "security": "FR-04",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "update",
  "executable": true
}
```

## M5-FR04-TC013

```json
{
  "id": "M5-FR04-TC013",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "State",
  "requirement": "FR-04",
  "objective": "Phone 11 digits",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "01234567890"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/update",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "2xx; read-after-write ba editable fields đúng input và không đổi id",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Thay ba trường editable; GET read-after-write",
  "security": "FR-04",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "update",
  "executable": true
}
```

## M5-FR04-TC014

```json
{
  "id": "M5-FR04-TC014",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "State",
  "requirement": "FR-04",
  "objective": "Tên tiếng Việt",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "Đặng Thị Ánh",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/update",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "2xx; read-after-write ba editable fields đúng input và không đổi id",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Thay ba trường editable; GET read-after-write",
  "security": "FR-04",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "update",
  "executable": true
}
```

## M5-FR04-TC015

```json
{
  "id": "M5-FR04-TC015",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "State",
  "requirement": "FR-04",
  "objective": "Địa chỉ có comma/quotes",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "12, đường \"A\"",
    "phone": "0912345678"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/update",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "2xx; read-after-write ba editable fields đúng input và không đổi id",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Thay ba trường editable; GET read-after-write",
  "security": "FR-04",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "update",
  "executable": true
}
```

## M5-FR04-TC016

```json
{
  "id": "M5-FR04-TC016",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "State",
  "requirement": "FR-04; SEC-05",
  "objective": "Tên SQL-like literal",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 O'Neil; --",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/update",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "2xx; read-after-write ba editable fields đúng input và không đổi id",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Thay ba trường editable; GET read-after-write",
  "security": "FR-04; SEC-05",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "update",
  "executable": true
}
```

## M5-FR04-TC017

```json
{
  "id": "M5-FR04-TC017",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "State",
  "requirement": "FR-04",
  "objective": "Update lặp cùng giá trị",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/update",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "2xx; read-after-write ba editable fields đúng input và không đổi id",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Thay ba trường editable; GET read-after-write",
  "security": "FR-04",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "update",
  "executable": true
}
```

## M5-FR04-TC018

```json
{
  "id": "M5-FR04-TC018",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "State",
  "requirement": "FR-04",
  "objective": "Cập nhật chỉ own hồ sơ với id B",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678",
    "id": 102,
    "user_id": 102
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/update",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "2xx; read-after-write ba editable fields đúng input và không đổi id",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Thay ba trường editable; GET read-after-write",
  "security": "FR-04",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "update",
  "executable": true
}
```

## M5-FR04-TC019

```json
{
  "id": "M5-FR04-TC019",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "BVA / Types",
  "requirement": "FR-04",
  "objective": "Phone 9 digits",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "012345678"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Không persist phone sai; response4xx như rejection policy derived, exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "rejectphone",
  "executable": true
}
```

## M5-FR04-TC020

```json
{
  "id": "M5-FR04-TC020",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "BVA / Types",
  "requirement": "FR-04",
  "objective": "Phone 12 digits",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "012345678901"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Không persist phone sai; response4xx như rejection policy derived, exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "rejectphone",
  "executable": true
}
```

## M5-FR04-TC021

```json
{
  "id": "M5-FR04-TC021",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "BVA / Types",
  "requirement": "FR-04",
  "objective": "Phone sai prefix",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "1912345678"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Không persist phone sai; response4xx như rejection policy derived, exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "rejectphone",
  "executable": true
}
```

## M5-FR04-TC022

```json
{
  "id": "M5-FR04-TC022",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "BVA / Types",
  "requirement": "FR-04",
  "objective": "Phone alphabet",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0abcdefghi"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Không persist phone sai; response4xx như rejection policy derived, exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "rejectphone",
  "executable": true
}
```

## M5-FR04-TC023

```json
{
  "id": "M5-FR04-TC023",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "BVA / Types",
  "requirement": "FR-04",
  "objective": "Phone whitespace",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "09123 5678"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Không persist phone sai; response4xx như rejection policy derived, exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "rejectphone",
  "executable": true
}
```

## M5-FR04-TC024

```json
{
  "id": "M5-FR04-TC024",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "BVA / Types",
  "requirement": "FR-04",
  "objective": "Phone dấu cộng",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "+84912345678"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Không persist phone sai; response4xx như rejection policy derived, exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "rejectphone",
  "executable": true
}
```

## M5-FR04-TC025

```json
{
  "id": "M5-FR04-TC025",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "BVA / Types",
  "requirement": "FR-04",
  "objective": "Phone rỗng",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": ""
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — optional/empty/null phone policy chưa được quy định",
  "expected_response": {
    "schema_ref": null,
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "UNSPECIFIED; BLOCKED đến khi requirement được làm rõ; không fake PASS",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Chưa có oracle: cần làm rõ phone có optional và cho phép clear bằng null/empty hay không",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "UNSPECIFIED",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "INCOMPLETE",
  "execution": "BLOCKED",
  "evidence": "",
  "oracle": "explore",
  "executable": false
}
```

## M5-FR04-TC026

```json
{
  "id": "M5-FR04-TC026",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "BVA / Types",
  "requirement": "FR-04",
  "objective": "Phone null",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": null
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — optional/empty/null phone policy chưa được quy định",
  "expected_response": {
    "schema_ref": null,
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "UNSPECIFIED; BLOCKED đến khi requirement được làm rõ; không fake PASS",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Chưa có oracle: cần làm rõ phone có optional và cho phép clear bằng null/empty hay không",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "UNSPECIFIED",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "INCOMPLETE",
  "execution": "BLOCKED",
  "evidence": "",
  "oracle": "explore",
  "executable": false
}
```

## M5-FR04-TC027

```json
{
  "id": "M5-FR04-TC027",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "BVA / Types",
  "requirement": "FR-04",
  "objective": "Phone number",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": 912345678
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Không persist phone sai; response4xx như rejection policy derived, exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "rejectphone",
  "executable": true
}
```

## M5-FR04-TC028

```json
{
  "id": "M5-FR04-TC028",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "BVA / Types",
  "requirement": "FR-04",
  "objective": "Phone array",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": [
      "0912345678"
    ]
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Không persist phone sai; response4xx như rejection policy derived, exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "rejectphone",
  "executable": true
}
```

## M5-FR04-TC029

```json
{
  "id": "M5-FR04-TC029",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "BVA / Types",
  "requirement": "FR-04",
  "objective": "Phone object",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": {
      "value": "0912345678"
    }
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/error",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Không persist phone sai; response4xx như rejection policy derived, exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "rejectphone",
  "executable": true
}
```

## M5-FR04-TC030

```json
{
  "id": "M5-FR04-TC030",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "Security",
  "requirement": "FR-04 (API readonly suy ra từ basic fields)",
  "objective": "Không được đổi email",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678",
    "email": "changed@example.invalid"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/update",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Reject hoặc ignore extra field; email/password phải giữ nguyên qua GET",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "FR-04 (API readonly suy ra từ basic fields)",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "readonly",
  "executable": true
}
```

## M5-FR04-TC031

```json
{
  "id": "M5-FR04-TC031",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "Security",
  "requirement": "FR-04 (API readonly suy ra từ basic fields)",
  "objective": "Không đổi password",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678",
    "password": "Changed123!"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/update",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Reject hoặc ignore extra field; email/password phải giữ nguyên qua GET",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "FR-04 (API readonly suy ra từ basic fields)",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "readonly",
  "executable": true
}
```

## M5-FR04-TC032

```json
{
  "id": "M5-FR04-TC032",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "Security",
  "requirement": "SEC-06",
  "objective": "Không tự nâng role admin",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678",
    "role": "admin"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/update",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Reject hoặc ignore role field; GET role phải giữ nguyên",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "SEC-06",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "role",
  "executable": true
}
```

## M5-FR04-TC033

```json
{
  "id": "M5-FR04-TC033",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "Exploratory",
  "requirement": "FR-04",
  "objective": "Thiếu name",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "phone": "0912345678",
    "shipping_address": "A"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": null,
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "UNSPECIFIED; BLOCKED đến khi requirement được làm rõ; không fake PASS",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Thay ba trường editable; GET read-after-write",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "UNSPECIFIED",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "INCOMPLETE",
  "execution": "BLOCKED",
  "evidence": "",
  "oracle": "explore",
  "executable": false
}
```

## M5-FR04-TC034

```json
{
  "id": "M5-FR04-TC034",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "Exploratory",
  "requirement": "FR-04",
  "objective": "Concurrent update policy",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "M5 Nguyễn An",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": null,
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "UNSPECIFIED; BLOCKED đến khi requirement được làm rõ; không fake PASS",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Thay ba trường editable; GET read-after-write",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "UNSPECIFIED",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "INCOMPLETE",
  "execution": "BLOCKED",
  "evidence": "",
  "oracle": "explore",
  "executable": false
}
```

## M5-FR04-TC035

```json
{
  "id": "M5-FR04-TC035",
  "feature": "FR04",
  "endpoint": "/api/users/me",
  "method": "PUT",
  "category": "Exploratory",
  "requirement": "FR-04",
  "objective": "Name length chưa có max",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": {
    "name": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
    "shipping_address": "123 Lê Lợi",
    "phone": "0912345678"
  },
  "token": "userToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": null,
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "UNSPECIFIED; BLOCKED đến khi requirement được làm rõ; không fake PASS",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Thay ba trường editable; GET read-after-write",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-04; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "UNSPECIFIED",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "INCOMPLETE",
  "execution": "BLOCKED",
  "evidence": "",
  "oracle": "explore",
  "executable": false
}
```
