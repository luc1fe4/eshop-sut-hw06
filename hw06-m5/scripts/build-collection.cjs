const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '..');
const aiCases = JSON.parse(fs.readFileSync(path.join(root, 'tests/cases.corrected.ai.json'), 'utf8'));
const studentCasesPath = path.join(root, 'tests/cases.student.json');
const studentCases = fs.existsSync(studentCasesPath) ? JSON.parse(fs.readFileSync(studentCasesPath, 'utf8')) : [];
const cases = [...aiCases, ...studentCases];
const event = (listen, code) => ({ listen, script: { type: 'text/javascript', exec: code.split('\n') } });

const central = `const sid = pm.environment.get('studentId');
if (!sid || !/^\\d+$/.test(sid)) throw new Error('BLOCKED: studentId missing/invalid');
pm.request.headers.upsert({ key: 'X-Student-Id', value: sid });
console.log('X-Student-Id:', sid, 'request:', pm.info.requestName);`;

const common = `pm.test('Student header configured', () => pm.expect(pm.request.headers.get('X-Student-Id')).to.eql(pm.environment.get('studentId')));
console.log('Response time diagnostic ms:', pm.response.responseTime);`;

function item(name, method, url, token, body, code, mockExample = null, authHeader = null) {
  const header = [{ key: 'X-Student-Id', value: '{{studentId}}' }];
  if (authHeader) header.push({ key: 'Authorization', value: authHeader });
  else if (token) header.push({ key: 'Authorization', value: 'Bearer {{' + token + '}}' });
  if (body !== null && body !== undefined) header.push({ key: 'Content-Type', value: 'application/json' });
  const reqObj = {
    method,
    header,
    url: '{{baseUrl}}' + url,
    ...(body !== null && body !== undefined
      ? { body: { mode: 'raw', raw: JSON.stringify(body), options: { raw: { language: 'json' } } } }
      : {})
  };
  const entry = { name, request: reqObj, event: [event('test', common + '\n' + code)] };
  if (mockExample) {
    entry.response = [
      {
        name: mockExample.name,
        originalRequest: reqObj,
        status: mockExample.status,
        code: mockExample.code,
        _postman_previewlanguage: 'json',
        header: [{ key: 'Content-Type', value: 'application/json' }],
        body: JSON.stringify(mockExample.body, null, 2)
      }
    ];
  }
  return entry;
}

const folders = ['00-Setup', '01-FR04-Profile', '02-FR11-Order-History', '03-FR16-CSV-Import', '04-Cleanup'].map(name => ({ name, item: [] }));

// 00-Setup: verify isolated fixture readiness on M5 endpoint
folders[0].item.push(
  item(
    'SETUP-01 Verify isolated fixture user A (101) ready [helper]',
    'GET',
    '/api/users/me',
    'userToken',
    null,
    `pm.test('Setup fixture user 101 reachable', () => {
  pm.response.to.have.status(200);
  pm.expect(pm.response.json().id).to.eql(101);
});`,
    {
      name: 'Mock 200 OK — User A Profile',
      status: 'OK',
      code: 200,
      body: { id: 101, name: 'M5 User 101', email: 'm5-101@example.invalid', role: 'user', phone: '0912345678', shipping_address: 'M5 baseline' }
    }
  )
);

const orderSchema = {
  type: 'object',
  required: ['id', 'user_id', 'total_amount', 'status', 'created_at'],
  properties: {
    id: { type: 'integer' },
    user_id: { type: 'integer' },
    total_amount: { type: 'number' },
    status: { type: 'string', enum: ['pending', 'confirmed', 'shipping', 'delivered', 'canceled'] },
    created_at: { type: 'string' }
  }
};

for (const c of cases.filter(c => c.executable)) {
  const folder = folders[{ FR04: 1, FR11: 2, FR16: 3 }[c.feature]];
  const mut = c.feature === 'FR04' && c.method === 'PUT' && !c.oracle.startsWith('auth');
  if (mut) {
    folder.item.push(
      item(
        c.id + ' baseline [helper]',
        'GET',
        '/api/users/me',
        'userToken',
        null,
        `pm.test('baseline ready', () => pm.response.to.have.status(200)); pm.collectionVariables.set('baseline', pm.response.text());`
      )
    );
  }
  let code = `// Oracle nguồn: ${c.source}\n`;
  let mockExample = null;
  if (c.oracle === 'auth401' || c.oracle === 'auth403') {
    const expectedCode = c.oracle === 'auth401' ? 401 : 403;
    code += `pm.test('JWT rejected (implementation status)', () => pm.response.to.have.status(${expectedCode})); pm.test('error schema minimum', () => { pm.response.to.be.json; pm.expect(pm.response.json().error).to.be.a('string'); });`;
  } else if (c.oracle === 'deny') {
    code += `pm.test('Authorization denies access; exact code unspecified', () => pm.expect(pm.response.code >= 400 && pm.response.code < 500).to.eql(true));`;
  } else if (c.oracle === 'profile') {
    const uid = c.token === 'otherUserToken' ? 102 : c.token === 'adminToken' ? 104 : 101;
    code += `pm.test('profile success', () => pm.response.to.have.status(200)); pm.test('profile minimum derived schema', () => { pm.response.to.be.json; pm.expect(pm.response.json()).to.have.jsonSchema({ type: 'object', required: ['id', 'name', 'email', 'role'], properties: { id: { type: 'integer' }, name: { type: 'string' }, email: { type: 'string' }, role: { type: 'string' } } }); pm.expect(pm.response.json().id).to.eql(${uid}); }); console.log('Sensitive field diagnostic:', Object.keys(pm.response.json()).filter(k => ['password', 'reset_token'].includes(k)).join(','));`;
  } else if (c.oracle === 'nosensitive') {
    code += `pm.test('profile success', () => pm.response.to.have.status(200)); pm.test('SEC-01 no sensitive fields exposed', () => { pm.response.to.be.json; const b = pm.response.json(); pm.expect(b).to.not.have.property('password'); pm.expect(b).to.not.have.property('reset_token'); });`;
  } else if (['update', 'readonly', 'role'].includes(c.oracle)) {
    code += `pm.test('valid update accepted; forbidden fields must remain unchanged via verifier', () => { pm.expect(pm.response.code >= 200 && pm.response.code < 300${c.oracle !== 'update' ? ' || pm.response.code >= 400 && pm.response.code < 500' : ''}).to.eql(true); pm.expect(pm.response.headers.get('Content-Type') || '').to.include('application/json'); });`;
  } else if (c.oracle === 'rejectphone') {
    code += `pm.test('invalid phone rejected; exact code unspecified', () => pm.expect(pm.response.code >= 400 && pm.response.code < 500).to.eql(true));`;
  } else if (c.oracle === 'list_order_desc') {
    code += `pm.test('list success', () => pm.response.to.have.status(200)); pm.test('orders sorted descending with exact states', () => { pm.response.to.be.json; const rows = pm.response.json(); pm.expect(rows).to.have.jsonSchema({ type: 'array', items: ${JSON.stringify(orderSchema)} }); pm.expect(rows.map(x => x.id)).to.eql([205, 204, 202, 201]); pm.expect(rows.map(x => x.status)).to.eql(['shipping', 'confirmed', 'delivered', 'pending']); });`;
  } else if (c.oracle === 'list_empty_admin') {
    code += `pm.test('list success', () => pm.response.to.have.status(200)); pm.test('admin personal order history is empty', () => { pm.response.to.be.json; const rows = pm.response.json(); pm.expect(rows).to.be.an('array').that.is.empty; });`;
  } else if (c.oracle === 'list') {
    const owner = c.token === 'otherUserToken' ? 102 : c.token === 'emptyUserToken' ? 103 : 101;
    code += `pm.test('list success', () => pm.response.to.have.status(200)); pm.test('list minimum schema and ownership', () => { pm.response.to.be.json; const rows = pm.response.json(); pm.expect(rows).to.have.jsonSchema({ type: 'array', items: ${JSON.stringify(orderSchema)} }); const owner = ${owner}; pm.expect(rows.map(x => x.id).sort((a, b) => a - b)).to.eql(owner === 101 ? [201, 202, 204, 205] : owner === 102 ? [203] : []); rows.forEach(r => pm.expect(r.user_id).to.eql(owner)); });`;
    if (c.id === 'M5-FR11-TC001') {
      mockExample = {
        name: 'Mock 200 OK — Order History List',
        status: 'OK',
        code: 200,
        body: [{ id: 201, user_id: 101, total_amount: 20100, status: 'pending', created_at: '2026-01-01 00:00:00' }]
      };
    }
  } else if (c.oracle === 'detail') {
    code += `pm.test('detail success', () => pm.response.to.have.status(200)); pm.test('detail minimum schema and fixture consistency', () => { pm.response.to.be.json; const x = pm.response.json(); pm.expect(x).to.have.jsonSchema(${JSON.stringify(orderSchema)}); const id = ${Number(c.endpoint.split('/').pop())}; pm.expect(x.id).to.eql(id); pm.expect(x.user_id).to.eql(id === 203 ? 102 : 101); pm.expect(x.total_amount).to.eql(id * 100); pm.expect(x.status).to.eql(({ 201: 'pending', 202: 'delivered', 203: 'canceled', 204: 'confirmed', 205: 'shipping' })[id]); });`;
  } else if (c.oracle === 'empty') {
    code += `pm.test('empty/invalid container rejected', () => pm.response.to.have.status(400)); pm.test('error string', () => pm.expect(pm.response.json().error).to.be.a('string'));`;
  } else if (['import', 'rollback'].includes(c.oracle)) {
    code += `pm.test('import response minimum implementation schema', () => { pm.response.to.be.json; pm.expect(pm.response.json()).to.have.jsonSchema({ type: 'object', required: ['inserted', 'errors', 'message'], properties: { inserted: { type: 'integer' }, errors: { type: 'array', items: { type: 'string' } }, message: { type: 'string' } } }); }); pm.test('${c.oracle === 'rollback' ? 'atomic rollback' : 'valid batch inserted'}', () => pm.expect(pm.response.json().inserted).to.eql(${c.oracle === 'rollback' ? 0 : c.input.products.length}));`;
    if (c.id === 'M5-FR16-TC001') {
      mockExample = {
        name: 'Mock 200 OK — Import Products Success',
        status: 'OK',
        code: 200,
        body: { message: 'Import hoàn tất: 1/1 sản phẩm được thêm', inserted: 1, errors: [] }
      };
    }
  }
  folder.item.push(item(c.id + ' ' + c.objective, c.method, c.endpoint, c.token, c.input, code, mockExample, c.authHeader || null));
  if (mut) {
    const expected = c.oracle === 'update' ? JSON.stringify(c.input) : null;
    let check = `pm.test('read-after-write ready', () => pm.response.to.have.status(200)); pm.test('persistent state oracle', () => { const before = JSON.parse(pm.collectionVariables.get('baseline')); const after = pm.response.json(); `;
    check +=
      c.oracle === 'update'
        ? `const expected = ${expected}; ['name', 'phone', 'shipping_address'].forEach(k => pm.expect(after[k], k).to.eql(expected[k])); pm.expect(after.id).to.eql(before.id);`
        : c.oracle === 'rejectphone'
          ? `['name', 'phone', 'shipping_address', 'role', 'email', 'password'].forEach(k => pm.expect(after[k], k).to.eql(before[k]));`
          : c.oracle === 'role'
            ? `pm.expect(after.role, 'role immutable SEC-06').to.eql(before.role);`
            : `['email', 'password'].forEach(k => pm.expect(after[k], k).to.eql(before[k]));`;
    check += ' });';
    folder.item.push(item(c.id + ' verify [helper]', 'GET', '/api/users/me', 'userToken', null, check));
  }
}

// 04-Cleanup: post-suite read-only invariant check (User B unaffected)
folders[4].item.push(
  item(
    'CLEANUP-01 Verify User B (102) order history intact [helper]',
    'GET',
    '/api/orders/my-orders',
    'otherUserToken',
    null,
    `pm.test('Post-suite User B orders intact', () => {
  pm.response.to.have.status(200);
  const rows = pm.response.json();
  pm.expect(rows.length).to.eql(1);
  pm.expect(rows[0].id).to.eql(203);
});`
  )
);

const collection = {
  info: {
    name: 'HW06 M5 — 23120330 — API Testing Suite',
    schema: 'https://schema.getpostman.com/json/collection/v2.1.0/collection.json',
    description: '92 executable cases (77 AI + 15 student-authored) across FR-04, FR-11, FR-16 (plus 28 BLOCKED cases outside runner). Includes 00-Setup/04-Cleanup helpers, saved Mock Server response examples, central X-Student-Id pre-request script, and JSON Schema assertions.'
  },
  variable: [{ key: 'baseline', value: '' }],
  event: [event('prerequest', central)],
  item: folders
};
fs.writeFileSync(path.join(root, 'postman/collection.json'), JSON.stringify(collection, null, 2));

const smokePre = `const tokenVar = pm.iterationData.get('tokenVar');
if (tokenVar) {
  const tokenVal = pm.environment.get(tokenVar);
  pm.request.headers.upsert({ key: 'Authorization', value: 'Bearer ' + tokenVal });
}`;

const smokeTest = `const expectedStatus = Number(pm.iterationData.get('expectedStatus'));
const expectedUserId = Number(pm.iterationData.get('expectedUserId'));
const expectedOrderCount = Number(pm.iterationData.get('expectedOrderCount'));
const scenario = pm.iterationData.get('scenario');
pm.test(scenario + ' — status ' + expectedStatus, () => pm.response.to.have.status(expectedStatus));
pm.test(scenario + ' — ownership & data verification', () => {
  const body = pm.response.json();
  if (expectedOrderCount >= 0) {
    pm.expect(body).to.be.an('array');
    pm.expect(body.length).to.eql(expectedOrderCount);
    body.forEach(o => pm.expect(o.user_id).to.eql(expectedUserId));
  } else {
    pm.expect(body.id).to.eql(expectedUserId);
  }
});`;

const smoke = {
  info: {
    name: 'HW06 M5 — 23120330 — Data-Driven Suite',
    schema: 'https://schema.getpostman.com/json/collection/v2.1.0/collection.json',
    description: 'Data-driven Newman runner across FR-04 and FR-11 using postman/data/smoke.json (6 iterations).'
  },
  event: [event('prerequest', central)],
  item: [
    {
      name: 'M5 Data-Driven Ownership & State Verification',
      request: {
        method: 'GET',
        header: [{ key: 'X-Student-Id', value: '{{studentId}}' }],
        url: '{{baseUrl}}{{endpoint}}'
      },
      event: [event('prerequest', smokePre), event('test', common + '\n' + smokeTest)]
    }
  ]
};
fs.writeFileSync(path.join(root, 'postman/smoke.collection.json'), JSON.stringify(smoke, null, 2));
console.log('Collection generated:', folders.reduce((n, f) => n + f.item.length, 0), 'requests');
