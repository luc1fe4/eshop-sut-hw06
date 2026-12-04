/* Cô lập bằng copy backend nguyên bản. Không require backend/database.js gốc. */
const fs = require('fs'), path = require('path'), crypto = require('crypto'), net = require('net');
const { spawn } = require('child_process');
const newman = require('newman'), sqlite = require('sqlite3'), jwt = require('jsonwebtoken');

const root = path.resolve(__dirname, '..'), repo = path.dirname(root), rt = path.join(root, '.runtime');
const aiCases = JSON.parse(fs.readFileSync(path.join(root, 'tests/cases.corrected.ai.json'), 'utf8'));
const studentCasesPath = path.join(root, 'tests/cases.student.json');
const studentCases = fs.existsSync(studentCasesPath) ? JSON.parse(fs.readFileSync(studentCasesPath, 'utf8')) : [];
const cases = [...aiCases, ...studentCases];
const args = process.argv.slice(2);
const ciBaseline = args.includes('--ci-baseline') || process.env.CI_MODE === 'baseline';
const demoFail = args.includes('--demo-fail') || process.env.DEMO_FAIL === '1';

// Known SUT-bug cases excluded ONLY in CI baseline regression mode so CI can cleanly demonstrate
// Commit 1 (all baseline regression tests passing) vs Commit 2 (exactly 1 failing test case).
// Full suite (`npm test`) ALWAYS runs all 77 executable cases including every bug-detection test.
const KNOWN_SUT_BUG_CASES = new Set([
  'M5-FR04-TC019', 'M5-FR04-TC020', 'M5-FR04-TC021', 'M5-FR04-TC022', 'M5-FR04-TC023',
  'M5-FR04-TC024', 'M5-FR04-TC027', 'M5-FR04-TC028', 'M5-FR04-TC029', 'M5-FR04-TC032',
  'M5-FR11-TC008', 'M5-FR11-TC009', 'M5-FR11-TC010', 'M5-FR11-TC011',
  'M5-FR11-TC017', 'M5-FR11-TC018', 'M5-FR11-TC019', 'M5-FR11-TC020',
  'M5-FR16-TC007', 'M5-FR16-TC008', 'M5-FR16-TC009', 'M5-FR16-TC013',
  'M5-FR16-TC014', 'M5-FR16-TC026', 'M5-FR16-TC027',
  'M5-FR04-ST001', 'M5-FR04-ST003', 'M5-FR11-ST003',
  'M5-FR11-ST004', 'M5-FR16-ST001', 'M5-FR16-ST002'
]);

const stamp = new Date().toISOString().replace(/[:.]/g, '-');
const report = path.join(root, 'reports/newman', stamp);
fs.mkdirSync(report, { recursive: true });
const now = () => new Date().toISOString();
const write = (name, v) => fs.writeFileSync(path.join(report, name), typeof v === 'string' ? v : JSON.stringify(v, null, 2));
const hash = p => crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const originalHash = hash(path.join(repo, 'backend/database.sqlite'));
const baseUrl = 'http://127.0.0.1:3000', studentId = process.env.STUDENT_ID || '23120330';
const secrets = [];
let server, db;

const sql = (q, p = []) => new Promise((res, rej) => db.run(q, p, function (e) { e ? rej(e) : res(this); }));
const all = (q, p = []) => new Promise((res, rej) => db.all(q, p, (e, x) => e ? rej(e) : res(x)));
const close = () => new Promise(r => db.close(r));
const pause = ms => new Promise(r => setTimeout(r, ms));

async function portFree() {
  return new Promise((resolve, reject) => {
    const s = net.createServer();
    s.once('error', () => reject(new Error('BLOCKED: port 3000 occupied; không dừng server của người dùng')));
    s.listen(3000, '127.0.0.1', () => s.close(resolve));
  });
}

function run(collection, env, name, iterationData) {
  return new Promise((resolve, reject) => {
    const options = {
      collection,
      environment: env,
      workingDir: root,
      reporters: ['cli', 'json', 'htmlextra'],
      reporter: {
        json: { export: path.join(rt, name + '.raw.json') },
        htmlextra: { export: path.join(rt, name + '.raw.html'), skipSensitiveData: true }
      },
      timeoutRequest: 10000,
      timeoutScript: 10000,
      ...(iterationData ? { iterationData } : {})
    };
    const runner = newman.run(options, (e, s) => e ? reject(e) : resolve(s));
    runner.on('console', (e, args) => {
      if (args.level === 'log' && String(args.messages[0]).startsWith('X-Student-Id')) {
        fs.appendFileSync(path.join(report, 'header-console.log'), JSON.stringify({ at: now(), messages: args.messages }) + '\n');
      }
    });
    runner.on('request', (e, args) => {
      if (e) return;
      const sent = args.request.headers.get('X-Student-Id');
      fs.appendFileSync(
        path.join(report, 'transmitted-headers.jsonl'),
        JSON.stringify({ at: now(), name: args.item.name, url: args.request.url.toString(), studentId: sent, status: args.response.code }) + '\n'
      );
      if (sent !== studentId) throw Error('Missing transmitted student header');
    });
  });
}

function redact(v) {
  if (Buffer.isBuffer(v)) return { type: 'RedactedBuffer', text: redact(v.toString('utf8')) };
  if (typeof v === 'string') {
    for (const s of secrets) v = v.split(s).join('[REDACTED_LOCAL_FIXTURE_SECRET]');
    return v;
  }
  if (Array.isArray(v)) return v.map(redact);
  if (v && typeof v === 'object') {
    return Object.fromEntries(
      Object.entries(v)
        .filter(([k]) => k !== 'cursor')
        .map(([k, x]) => [k, /^(password|token|userToken|otherUserToken|adminToken|emptyUserToken|expiredToken|tamperedToken)$/i.test(k) ? '[REDACTED]' : redact(x)])
    );
  }
  return v;
}

(async () => {
  const mode = ciBaseline ? (demoFail ? 'ci-baseline-demo-fail' : 'ci-baseline-pass') : (process.env.FOCUS_CASES ? 'focused-reproduction' : 'full-suite');
  const meta = {
    started_at: now(),
    mode,
    command: 'node scripts/run-suite.cjs' + (args.length ? ' ' + args.join(' ') : ''),
    baseUrl,
    studentId,
    node: process.version,
    sourceHash: hash(path.join(repo, 'backend/server.js')),
    databaseOriginalBefore: originalHash,
    report
  };
  write('metadata.json', meta);
  await portFree();
  fs.mkdirSync(rt, { recursive: true });
  const runtime = path.join(rt, stamp);
  fs.mkdirSync(runtime);
  for (const file of ['server.js', 'database.js']) fs.copyFileSync(path.join(repo, 'backend', file), path.join(runtime, file));
  const out = fs.openSync(path.join(report, 'backend.log'), 'w');
  server = spawn(process.execPath, [path.join(runtime, 'server.js')], { cwd: runtime, stdio: ['ignore', out, out], windowsHide: true });
  let ready = false;
  for (let i = 0; i < 100; i++) {
    if (fs.readFileSync(path.join(report, 'backend.log'), 'utf8').includes('Database initialized')) { ready = true; break; }
    await pause(100);
  }
  if (!ready) throw Error('Backend startup failed; see backend.log');
  db = new sqlite.Database(path.join(runtime, 'database.sqlite'));
  let seeded = false;
  for (let i = 0; i < 100; i++) {
    try {
      const rows = await all('SELECT COUNT(*) AS n FROM coupons');
      if (rows[0].n === 4) { seeded = true; break; }
    } catch (e) {
      if (!e.message.includes('no such table')) throw e;
    }
    await pause(100);
  }
  if (!seeded) throw Error('BLOCKED: SQLite seed not ready after 10 seconds');
  const localPassword = 'M5-local-fixture-only-7!';
  secrets.push(localPassword);
  for (const [id, role] of [[101, 'user'], [102, 'user'], [103, 'user'], [104, 'admin']]) {
    await sql('INSERT INTO users(id,name,email,password,role,phone,shipping_address) VALUES(?,?,?,?,?,?,?)', [
      id, 'M5 User ' + id, `m5-${id}@example.invalid`, localPassword, role, '0912345678', 'M5 baseline'
    ]);
  }
  for (const [id, owner, status] of [[201, 101, 'pending'], [202, 101, 'delivered'], [203, 102, 'canceled'], [204, 101, 'confirmed'], [205, 101, 'shipping']]) {
    await sql('INSERT INTO orders(id,user_id,total_amount,status,shipping_address,created_at) VALUES(?,?,?,?,?,?)', [
      id, owner, id * 100, status, 'M5 address', '2026-01-01 00:00:00'
    ]);
  }
  const env = JSON.parse(fs.readFileSync(path.join(root, 'postman/environment.json'), 'utf8'));
  const key = fs.readFileSync(path.join(runtime, 'server.js'), 'utf8').match(/const SECRET_KEY = "([^"]+)"/)[1];
  const vals = {
    baseUrl,
    studentId,
    userToken: jwt.sign({ id: 101, role: 'user' }, key),
    otherUserToken: jwt.sign({ id: 102, role: 'user' }, key),
    emptyUserToken: jwt.sign({ id: 103, role: 'user' }, key),
    adminToken: jwt.sign({ id: 104, role: 'admin' }, key),
    invalidToken: 'invalid-m5-token',
    expiredToken: jwt.sign({ id: 101, role: 'user', exp: 1 }, key),
    tamperedToken: jwt.sign({ id: 101, role: 'admin' }, 'wrong-local-key')
  };
  secrets.push(...Object.entries(vals).filter(([k]) => k.includes('Token')).map(([, v]) => v));
  for (const e of env.values) if (vals[e.key] !== undefined) e.value = vals[e.key];
  fs.writeFileSync(path.join(rt, 'local.environment.json'), JSON.stringify(env, null, 2));

  const collection = JSON.parse(fs.readFileSync(path.join(root, 'postman/collection.json'), 'utf8'));
  const focused = (process.env.FOCUS_CASES || '').split(',').filter(Boolean);
  if (focused.length) {
    for (const folder of collection.item) {
      folder.item = folder.item.filter(item => focused.some(id => item.name.startsWith(id)));
    }
  } else if (ciBaseline) {
    for (const folder of collection.item) {
      folder.item = folder.item.filter(item => ![...KNOWN_SUT_BUG_CASES].some(id => item.name.startsWith(id)));
    }
  }
  if (demoFail) {
    collection.item[1].item[0].event[0].script.exec.push(
      "pm.test('CONTROLLED CI DEMO: deliberate failing assertion on M5-FR04-TC001', () => pm.expect(pm.response.json().role).to.eql('expected_fail_demo'));"
    );
  }

  const summary = await run(collection, env, 'suite');
  const smoke = await run(JSON.parse(fs.readFileSync(path.join(root, 'postman/smoke.collection.json'), 'utf8')), env, 'data-driven', path.join(root, 'postman/data/smoke.json'));

  const dbChecks = [];
  const activeCases = cases.filter(c => {
    if (focused.length) return focused.includes(c.id);
    if (ciBaseline) return c.executable && !KNOWN_SUT_BUG_CASES.has(c.id);
    return true;
  });

  for (const c of activeCases.filter(c => c.executable && c.feature === 'FR16' && ['import', 'rollback', 'deny'].includes(c.oracle))) {
    const rows = await all('SELECT name,price,description,imageUrl,category_id FROM products WHERE name LIKE ?', [c.id + '-%']);
    const expected = c.oracle === 'import' ? c.input.products.length : 0;
    const valid = rows.length === expected && (c.oracle !== 'import' || c.input.products.every(r => rows.some(x => Object.keys(r).every(k => x[k] === r[k]))));
    dbChecks.push({ case: c.id, expectedRows: expected, actualRows: rows.length, passed: valid, rows });
  }
  const orders = await all('SELECT * FROM orders WHERE id>=201');
  dbChecks.push({ case: 'FIXTURE-ORDERS-READONLY', passed: orders.length === 5 && orders.every(x => x.total_amount === x.id * 100), actual: orders });
  const b = await all('SELECT id,name,email,role,phone,shipping_address FROM users WHERE id=102');
  dbChecks.push({ case: 'FR04-OTHER-USER-UNCHANGED', passed: b[0].name === 'M5 User 102' && b[0].role === 'user' && b[0].phone === '0912345678', actual: b });
  write('database-checks.json', dbChecks);

  const results = activeCases.map(c => {
    if (!c.executable) return { id: c.id, feature: c.feature, status: 'BLOCKED', passed: false, reason: 'UNSPECIFIED contract; not executed' };
    const ex = summary.run.executions.filter(x => x.item.name.startsWith(c.id));
    if (ex.some(x => x.requestError || !x.response)) {
      return { id: c.id, feature: c.feature, status: 'BLOCKED', reason: 'Environment/transport error', requests: ex.length, evidence: path.relative(root, report).replaceAll('\\', '/') + '/suite.json' };
    }
    const failed = ex.flatMap(x => (x.assertions || []).filter(a => a.error).map(a => ({ assertion: a.assertion, error: a.error.message })));
    const databaseFailures = dbChecks.filter(x => x.case === c.id && !x.passed);
    return {
      id: c.id,
      feature: c.feature,
      status: 'EXECUTED',
      result: failed.length || databaseFailures.length ? 'FAILED' : 'PASSED',
      requests: ex.length,
      assertions: ex.reduce((n, x) => n + (x.assertions || []).length, 0),
      failures: failed,
      databaseFailures,
      evidence: path.relative(root, report).replaceAll('\\', '/') + '/suite.json'
    };
  });

  const metrics = {
    mode,
    finished_at: now(),
    generated: aiCases.length,
    humanReviewed: aiCases.filter(c => c.human_audit === 'HUMAN_APPROVED').length,
    studentAuthored: studentCases.length,
    executed: results.filter(r => r.status === 'EXECUTED').length,
    passed: results.filter(r => r.result === 'PASSED').length,
    failed: results.filter(r => r.result === 'FAILED').length,
    blocked: results.filter(r => r.status === 'BLOCKED').length,
    mainRequests: summary.run.stats.requests,
    mainAssertions: summary.run.stats.assertions,
    dataDrivenRequests: smoke.run.stats.requests,
    dataDrivenAssertions: smoke.run.stats.assertions,
    databaseAssertions: dbChecks.length,
    databaseFailed: dbChecks.filter(x => !x.passed).length,
    controlledDemo: demoFail
  };
  write('case-results.json', results);
  write('summary.json', metrics);

  for (const name of ['suite', 'data-driven']) {
    const raw = JSON.parse(fs.readFileSync(path.join(rt, name + '.raw.json'), 'utf8'));
    for (const ex of raw.run.executions || []) {
      if (ex.response?.stream?.data) ex.response.stream = { text: redact(Buffer.from(ex.response.stream.data).toString('utf8')), redacted: true };
    }
    write(name + '.json', redact(raw));
    write(name + '.html', redact(fs.readFileSync(path.join(rt, name + '.raw.html'), 'utf8')));
  }

  await close();
  db = null;
  meta.finished_at = now();
  meta.databaseOriginalAfter = hash(path.join(repo, 'backend/database.sqlite'));
  meta.originalDatabasePreserved = meta.databaseOriginalAfter === originalHash;
  write('metadata.json', meta);
  if (!meta.originalDatabasePreserved) throw Error('Original database changed');

  const manifestTarget = focused.length
    ? 'reports/reproduction-run.json'
    : ciBaseline
      ? (demoFail ? 'reports/ci-demo-fail-run.json' : 'reports/ci-baseline-pass-run.json')
      : 'reports/latest-run.json';
  fs.writeFileSync(path.join(root, manifestTarget), JSON.stringify({ directory: path.relative(root, report).replaceAll('\\', '/'), metrics }, null, 2));
  console.log('M5_RESULT ' + JSON.stringify(metrics));

  if (process.env.POSTMAN_SESSION === '1') {
    console.log('POSTMAN SESSION ready: import .runtime/local.environment.json; backend stays available until Ctrl+C.');
    await new Promise(resolve => process.once('SIGINT', resolve));
  }
  process.exitCode = metrics.failed || metrics.databaseFailed || smoke.run.stats.assertions.failed ? 1 : 0;
})().catch(e => {
  write('runner-error.txt', e.stack);
  console.error(e);
  process.exitCode = 2;
}).finally(async () => {
  if (db) await close();
  if (server) {
    server.kill();
    await new Promise(r => server.once('exit', r));
  }
});
