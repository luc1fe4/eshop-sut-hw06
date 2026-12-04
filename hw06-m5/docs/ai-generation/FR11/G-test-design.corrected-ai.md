# FR11 — Corrected AI design

AI_DRAFT / PENDING_HUMAN_REVIEW. Original giữ trong G-test-design.md.

## M5-FR11-TC001

```json
{
  "id": "M5-FR11-TC001",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders",
  "method": "GET",
  "category": "Ownership / Schema",
  "requirement": "FR-11",
  "objective": "List A nhiều orders",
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
    "schema_ref": "tests/schemas.json#/schemas/list",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Danh sách đủ known IDs của owner; mỗi user_id đúng; C trả[]; database orders nguyên vẹn",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "list",
  "executable": true
}
```

## M5-FR11-TC002

```json
{
  "id": "M5-FR11-TC002",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders",
  "method": "GET",
  "category": "Ownership / Schema",
  "requirement": "FR-11",
  "objective": "List B có order",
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
    "schema_ref": "tests/schemas.json#/schemas/list",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Danh sách đủ known IDs của owner; mỗi user_id đúng; C trả[]; database orders nguyên vẹn",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "list",
  "executable": true
}
```

## M5-FR11-TC003

```json
{
  "id": "M5-FR11-TC003",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders",
  "method": "GET",
  "category": "Ownership / Schema",
  "requirement": "FR-11",
  "objective": "List C không order",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
  "token": "emptyUserToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "200 IMPLEMENTATION_ONLY",
  "expected_response": {
    "schema_ref": "tests/schemas.json#/schemas/list",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Danh sách đủ known IDs của owner; mỗi user_id đúng; C trả[]; database orders nguyên vẹn",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "list",
  "executable": true
}
```

## M5-FR11-TC004

```json
{
  "id": "M5-FR11-TC004",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "/api/orders/my-orders: thiếu JWT",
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
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC005

```json
{
  "id": "M5-FR11-TC005",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "/api/orders/my-orders: JWT sai",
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
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC006

```json
{
  "id": "M5-FR11-TC006",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "/api/orders/my-orders: JWT hết hạn",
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
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC007

```json
{
  "id": "M5-FR11-TC007",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "/api/orders/my-orders: JWT bị sửa",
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
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC008

```json
{
  "id": "M5-FR11-TC008",
  "feature": "FR11",
  "endpoint": "/api/orders/201",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "/api/orders/201: thiếu JWT",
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
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC009

```json
{
  "id": "M5-FR11-TC009",
  "feature": "FR11",
  "endpoint": "/api/orders/201",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "/api/orders/201: JWT sai",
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
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC010

```json
{
  "id": "M5-FR11-TC010",
  "feature": "FR11",
  "endpoint": "/api/orders/201",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "/api/orders/201: JWT hết hạn",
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
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC011

```json
{
  "id": "M5-FR11-TC011",
  "feature": "FR11",
  "endpoint": "/api/orders/201",
  "method": "GET",
  "category": "Auth",
  "requirement": "SEC-02",
  "objective": "/api/orders/201: JWT bị sửa",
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
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC012

```json
{
  "id": "M5-FR11-TC012",
  "feature": "FR11",
  "endpoint": "/api/orders/201",
  "method": "GET",
  "category": "State / Schema",
  "requirement": "FR-11",
  "objective": "Detail A own pending",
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
    "schema_ref": "tests/schemas.json#/schemas/order",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "id/owner/amount/status bằng fixture; ngày là string",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "detail",
  "executable": true
}
```

## M5-FR11-TC013

```json
{
  "id": "M5-FR11-TC013",
  "feature": "FR11",
  "endpoint": "/api/orders/202",
  "method": "GET",
  "category": "State / Schema",
  "requirement": "FR-11",
  "objective": "Detail A own delivered",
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
    "schema_ref": "tests/schemas.json#/schemas/order",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "id/owner/amount/status bằng fixture; ngày là string",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "detail",
  "executable": true
}
```

## M5-FR11-TC014

```json
{
  "id": "M5-FR11-TC014",
  "feature": "FR11",
  "endpoint": "/api/orders/203",
  "method": "GET",
  "category": "State / Schema",
  "requirement": "FR-11",
  "objective": "Detail B own canceled",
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
    "schema_ref": "tests/schemas.json#/schemas/order",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "id/owner/amount/status bằng fixture; ngày là string",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "detail",
  "executable": true
}
```

## M5-FR11-TC015

```json
{
  "id": "M5-FR11-TC015",
  "feature": "FR11",
  "endpoint": "/api/orders/204",
  "method": "GET",
  "category": "State / Schema",
  "requirement": "FR-11",
  "objective": "Detail A confirmed",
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
    "schema_ref": "tests/schemas.json#/schemas/order",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "id/owner/amount/status bằng fixture; ngày là string",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "detail",
  "executable": true
}
```

## M5-FR11-TC016

```json
{
  "id": "M5-FR11-TC016",
  "feature": "FR11",
  "endpoint": "/api/orders/205",
  "method": "GET",
  "category": "State / Schema",
  "requirement": "FR-11",
  "objective": "Detail A shipping",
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
    "schema_ref": "tests/schemas.json#/schemas/order",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "id/owner/amount/status bằng fixture; ngày là string",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "detail",
  "executable": true
}
```

## M5-FR11-TC017

```json
{
  "id": "M5-FR11-TC017",
  "feature": "FR11",
  "endpoint": "/api/orders/203",
  "method": "GET",
  "category": "Security",
  "requirement": "FR-11; SEC-02",
  "objective": "IDOR A đọc B",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
    "semantic_assertions": "4xx refusal; không lộ order và không insert product; exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-02",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "deny",
  "executable": true
}
```

## M5-FR11-TC018

```json
{
  "id": "M5-FR11-TC018",
  "feature": "FR11",
  "endpoint": "/api/orders/201",
  "method": "GET",
  "category": "Security",
  "requirement": "FR-11; SEC-02",
  "objective": "IDOR B đọc A",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
  "token": "otherUserToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": null,
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "4xx refusal; không lộ order và không insert product; exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-02",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "deny",
  "executable": true
}
```

## M5-FR11-TC019

```json
{
  "id": "M5-FR11-TC019",
  "feature": "FR11",
  "endpoint": "/api/orders/202",
  "method": "GET",
  "category": "Security",
  "requirement": "FR-11; SEC-02",
  "objective": "IDOR C đọc A",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
  "token": "emptyUserToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": null,
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "4xx refusal; không lộ order và không insert product; exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-02",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "deny",
  "executable": true
}
```

## M5-FR11-TC020

```json
{
  "id": "M5-FR11-TC020",
  "feature": "FR11",
  "endpoint": "/api/orders/203",
  "method": "GET",
  "category": "Security",
  "requirement": "FR-11; SEC-02",
  "objective": "IDOR C đọc B",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
  "token": "emptyUserToken",
  "steps": [
    "Khởi tạo fixture cô lập bằng run-suite.cjs",
    "Gửi request với X-Student-Id: 23120330",
    "Đối chiếu oracle; kiểm tra state qua GET hoặc SQLite sidecar khi có mutation"
  ],
  "expected_http": "UNSPECIFIED — không gán status chính xác",
  "expected_response": {
    "schema_ref": null,
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "4xx refusal; không lộ order và không insert product; exact code UNSPECIFIED",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-02",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "CONFLICTING",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "deny",
  "executable": true
}
```

## M5-FR11-TC021

```json
{
  "id": "M5-FR11-TC021",
  "feature": "FR11",
  "endpoint": "/api/orders/999999",
  "method": "GET",
  "category": "ID partitions",
  "requirement": "FR-11; SEC-05",
  "objective": "ID partition 999999",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-05",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC022

```json
{
  "id": "M5-FR11-TC022",
  "feature": "FR11",
  "endpoint": "/api/orders/0",
  "method": "GET",
  "category": "ID partitions",
  "requirement": "FR-11; SEC-05",
  "objective": "ID partition 0",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-05",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC023

```json
{
  "id": "M5-FR11-TC023",
  "feature": "FR11",
  "endpoint": "/api/orders/-1",
  "method": "GET",
  "category": "ID partitions",
  "requirement": "FR-11; SEC-05",
  "objective": "ID partition -1",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-05",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC024

```json
{
  "id": "M5-FR11-TC024",
  "feature": "FR11",
  "endpoint": "/api/orders/abc",
  "method": "GET",
  "category": "ID partitions",
  "requirement": "FR-11; SEC-05",
  "objective": "ID partition abc",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-05",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC025

```json
{
  "id": "M5-FR11-TC025",
  "feature": "FR11",
  "endpoint": "/api/orders/1.5",
  "method": "GET",
  "category": "ID partitions",
  "requirement": "FR-11; SEC-05",
  "objective": "ID partition 1.5",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-05",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC026

```json
{
  "id": "M5-FR11-TC026",
  "feature": "FR11",
  "endpoint": "/api/orders/201%20OR%201=1",
  "method": "GET",
  "category": "ID partitions",
  "requirement": "FR-11; SEC-05",
  "objective": "ID partition 201%20OR%201=1",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-05",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC027

```json
{
  "id": "M5-FR11-TC027",
  "feature": "FR11",
  "endpoint": "/api/orders/null",
  "method": "GET",
  "category": "ID partitions",
  "requirement": "FR-11; SEC-05",
  "objective": "ID partition null",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-05",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC028

```json
{
  "id": "M5-FR11-TC028",
  "feature": "FR11",
  "endpoint": "/api/orders/0201",
  "method": "GET",
  "category": "ID partitions",
  "requirement": "FR-11; SEC-05",
  "objective": "ID partition 0201",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-05",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC029

```json
{
  "id": "M5-FR11-TC029",
  "feature": "FR11",
  "endpoint": "/api/orders/201e0",
  "method": "GET",
  "category": "ID partitions",
  "requirement": "FR-11; SEC-05",
  "objective": "ID partition 201e0",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-05",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC030

```json
{
  "id": "M5-FR11-TC030",
  "feature": "FR11",
  "endpoint": "/api/orders/9007199254740992",
  "method": "GET",
  "category": "ID partitions",
  "requirement": "FR-11; SEC-05",
  "objective": "ID partition 9007199254740992",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "FR-11; SEC-05",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC031

```json
{
  "id": "M5-FR11-TC031",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders?page=0&limit=1",
  "method": "GET",
  "category": "Exploratory",
  "requirement": "FR-11",
  "objective": "Query chưa có contract ?page=0&limit=1",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC032

```json
{
  "id": "M5-FR11-TC032",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders?page=1&limit=0",
  "method": "GET",
  "category": "Exploratory",
  "requirement": "FR-11",
  "objective": "Query chưa có contract ?page=1&limit=0",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC033

```json
{
  "id": "M5-FR11-TC033",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders?sort=asc",
  "method": "GET",
  "category": "Exploratory",
  "requirement": "FR-11",
  "objective": "Query chưa có contract ?sort=asc",
  "preconditions": "Database cô lập; users A=101/B=102/C=103/admin=104; orders A=201,202/B=203; token fixture local.",
  "input": null,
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
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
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

## M5-FR11-TC034

```json
{
  "id": "M5-FR11-TC034",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders?user_id=102",
  "method": "GET",
  "category": "Security",
  "requirement": "FR-11",
  "objective": "Query user_id B không làm lộ orders B",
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
    "schema_ref": "tests/schemas.json#/schemas/list",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Danh sách đủ known IDs của owner; mỗi user_id đúng; C trả[]; database orders nguyên vẹn",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "FR-11",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "list",
  "executable": true
}
```

## M5-FR11-TC035

```json
{
  "id": "M5-FR11-TC035",
  "feature": "FR11",
  "endpoint": "/api/orders/my-orders",
  "method": "GET",
  "category": "State",
  "requirement": "FR-11",
  "objective": "GET list lặp không mutate database",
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
    "schema_ref": "tests/schemas.json#/schemas/list",
    "schema_authority": "IMPLEMENTATION_ONLY / minimum derived; exact schema UNSPECIFIED",
    "semantic_assertions": "Danh sách đủ known IDs của owner; mỗi user_id đúng; C trả[]; database orders nguyên vẹn",
    "content_type": "application/json (implementation baseline); deny exact response shape unspecified"
  },
  "expected_state": "Không mutate",
  "security": "Xem requirements-traceability.md",
  "source": "README.md FR-11; api_specification.md; backend/server.js (schema/status IMPLEMENTATION_ONLY)",
  "certainty": "SPECIFIED business / IMPLEMENTATION_ONLY status-schema",
  "ai_classification": "AI_DRAFT",
  "human_audit": "PENDING_HUMAN_REVIEW",
  "proposed_classification": "VALID",
  "execution": "NEEDS_EVIDENCE",
  "evidence": "",
  "oracle": "list",
  "executable": true
}
```
