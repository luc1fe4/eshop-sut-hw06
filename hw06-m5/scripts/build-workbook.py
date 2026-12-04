from pathlib import Path
import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

R = Path(__file__).resolve().parents[1]

def load(rel):
    return json.loads((R / rel).read_text('utf8'))

def to_str(v):
    if v is None:
        return 'null'
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False)
    return str(v)

latest = load('reports/latest-run.json')
d_full = latest['directory']
m_full = latest['metrics']
results = load(f'{d_full}/case-results.json')
result_map = {r['id']: r for r in results}

orig_cases = load('tests/cases.original.json')
orig_map = {c['id']: c for c in orig_cases}
ai_cases = load('tests/cases.corrected.ai.json')
st_cases = load('tests/cases.student.json')
prop_map = {p['id']: p for p in load('tests/corrections.proposed.json')}
all_cases = ai_cases + st_cases
bugs = load('reports/bugs.json')

wb = Workbook()
wb.remove(wb.active)

HEAD_FILL = PatternFill('solid', fgColor='233C59')
ALT_FILL = PatternFill('solid', fgColor='F4F7FA')
YELLOW_FILL = PatternFill('solid', fgColor='FFF6D6')
FAIL_FILL = PatternFill('solid', fgColor='FCE4E1')
PASS_FILL = PatternFill('solid', fgColor='E6F4EA')
TITLE_FONT = Font(name='Arial', size=14, bold=True, color='203C59')
HEAD_FONT = Font(name='Arial', size=10, bold=True, color='FFFFFF')
BODY_FONT = Font(name='Arial', size=10, color='243247')
BOLD_FONT = Font(name='Arial', size=10, bold=True, color='243247')
FAIL_FONT = Font(name='Arial', size=10, bold=True, color='9C2020')
PASS_FONT = Font(name='Arial', size=10, bold=True, color='137333')
THIN = Side(border_style='thin', color='D0D7DE')
CELL_BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

def style_sheet(ws, title, headers, rows, widths):
    ws.views.sheetView[0].showGridLines = False
    ws['A2'] = title
    ws['A2'].font = TITLE_FONT
    ws.row_dimensions[2].height = 24
    ws.row_dimensions[4].height = 30
    for c_idx, h in enumerate(headers, start=1):
        cell = ws.cell(row=4, column=c_idx, value=h)
        cell.fill = HEAD_FILL
        cell.font = HEAD_FONT
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        cell.border = CELL_BORDER
        ws.column_dimensions[get_column_letter(c_idx)].width = widths[c_idx - 1] if c_idx - 1 < len(widths) else 24

    for r_idx, row in enumerate(rows, start=5):
        max_lines = 1
        for c_idx, val in enumerate(row, start=1):
            cell = ws.cell(row=r_idx, column=c_idx, value=val)
            cell.font = BODY_FONT
            cell.alignment = Alignment(vertical='center', wrap_text=True)
            cell.border = CELL_BORDER
            if r_idx % 2 == 0:
                cell.fill = ALT_FILL
            w = widths[c_idx - 1] if c_idx - 1 < len(widths) else 24
            s_val = '' if val is None else str(val)
            est = max(len(line) / max(w * 0.85, 1) for line in (s_val.splitlines() or ['']))
            if est > max_lines:
                max_lines = est
        ws.row_dimensions[r_idx].height = max(28, min(140, int(max_lines * 14) + 10))

    ws.freeze_panes = 'B5'
    return ws

# 1. Requirements Traceability
s0 = wb.create_sheet('Requirements Traceability')
rt_rows = [
    [
        c['feature'],
        c['requirement'],
        c['endpoint'],
        c['method'],
        to_str(c['input']) if c['input'] is not None else (c.get('authHeader') or 'JWT/path/query; fixture orders'),
        c['id'],
        c.get('authorship', 'AI_GENERATED') if not c['executable'] else ('STUDENT_AUTHORED (Executable)' if c.get('authorship') == 'STUDENT_AUTHORED' else 'Executable (HUMAN_APPROVED)'),
        f"{c['source']}; {result_map.get(c['id'], {}).get('evidence', 'BLOCKED: UNSPECIFIED')}"
    ]
    for c in all_cases
]
style_sheet(
    s0,
    'M5 Requirements Traceability (105 AI + 15 Extended = 120 Cases)',
    ['Feature', 'Requirement / SEC', 'Endpoint', 'Method', 'Inputs / State', 'Case ID', 'Coverage / Status', 'Evidence / Source'],
    rt_rows,
    [12, 26, 36, 10, 52, 20, 32, 72]
)

# 2-4. Per-feature sheets (40 rows each: 35 AI + 5 Student)
sheet_names = [('FR04', 'FR-04 Test Cases'), ('FR11', 'FR-11 Test Cases'), ('FR16', 'FR-16 Test Cases')]
feat_widths = [18, 22, 24, 44, 10, 34, 48, 50, 50, 62, 34, 62, 52, 28, 60, 34, 20, 24, 48, 18, 14, 54, 14, 14, 22]

for feat, sname in sheet_names:
    ws = wb.create_sheet(sname)
    selected = [c for c in all_cases if c['feature'] == feat]
    rows = []
    for c in selected:
        cid = c['id']
        r = result_map.get(cid, {})
        o = orig_map.get(cid)
        p = prop_map.get(cid)
        is_student = c.get('authorship') == 'STUDENT_AUTHORED'
        orig_inp = to_str(o['input']) if o else to_str(c['input'])
        corr_inp = to_str(c['input'])
        review_status = 'STUDENT_AUTHORED' if is_student else c['human_audit']
        human_note = c.get('why_ai_missed', '') if is_student else f"[{p['human_classification']}] {p['human_correction']}"
        rows.append([
            cid,
            c['category'],
            c['requirement'],
            c['objective'],
            c['method'],
            c['endpoint'],
            c['preconditions'],
            orig_inp,
            corr_inp,
            ' → '.join(c['steps']),
            c['expected_http'],
            to_str(c['expected_response']),
            c['expected_state'],
            c['security'],
            c['source'],
            c['certainty'],
            c['ai_classification'],
            review_status,
            human_note,
            r.get('status', 'BLOCKED'),
            r.get('result', 'BLOCKED'),
            r.get('evidence', 'BLOCKED: UNSPECIFIED'),
            r.get('assertions', 0),
            'YES' if c['executable'] else 'NO',
            c.get('authorship', 'AI_GENERATED')
        ])
    style_sheet(
        ws,
        f'{feat} Test Cases — 35 AI (HUMAN_APPROVED) + 5 Extended (STUDENT_AUTHORED)',
        ['Case ID', 'Category', 'Requirement', 'Objective', 'Method', 'Endpoint', 'Preconditions',
         'Original AI Input', 'Current / Corrected Input', 'Steps', 'Expected HTTP / Source',
         'Expected Response', 'Expected DB / State', 'Security', 'Source', 'Certainty',
         'AI Status', 'Review Status', 'Human Audit / Extension Rationale', 'Execution Status',
         'Result', 'Evidence', 'Assertions', 'Executable', 'Authorship'],
        rows,
        feat_widths
    )
    for row_idx in range(5, 5 + len(rows)):
        ws.cell(row=row_idx, column=19).fill = YELLOW_FILL
        res_cell = ws.cell(row=row_idx, column=21)
        if res_cell.value == 'FAILED':
            res_cell.fill = FAIL_FILL
            res_cell.font = FAIL_FONT
        elif res_cell.value == 'PASSED':
            res_cell.fill = PASS_FILL
            res_cell.font = PASS_FONT

# 5. Execution Summary (36 dynamic formulas)
s4 = wb.create_sheet('Execution Summary')
summary_rows = [
    ['FR04', None, None, None, None, None, None, None, None, None],
    ['FR11', None, None, None, None, None, None, None, None, None],
    ['FR16', None, None, None, None, None, None, None, None, None],
    ['Overall', None, None, None, None, None, None, None, None, None],
]
style_sheet(
    s4,
    'Execution Summary — Unique Test Cases (Dynamic Formula Rollup)',
    ['Feature', 'Generated (AI)', 'Human Reviewed', 'Student Authored', 'Executable', 'Executed', 'Passed', 'Failed', 'Blocked (AI)', 'Confirmed Bugs'],
    summary_rows,
    [14, 16, 18, 18, 14, 14, 14, 14, 16, 16]
)
for i, (_, sname) in enumerate(sheet_names):
    r_num = 5 + i
    sh = f"'{sname}'"
    formulas = [
        f'=COUNTIF({sh}!Y5:Y44,"AI_GENERATED")',
        f'=COUNTIF({sh}!R5:R44,"HUMAN_APPROVED")',
        f'=COUNTIF({sh}!Y5:Y44,"STUDENT_AUTHORED")',
        f'=COUNTIF({sh}!X5:X44,"YES")',
        f'=COUNTIF({sh}!T5:T44,"EXECUTED")',
        f'=COUNTIF({sh}!U5:U44,"PASSED")',
        f'=COUNTIF({sh}!U5:U44,"FAILED")',
        f'=COUNTIFS({sh}!Y5:Y44,"AI_GENERATED",{sh}!T5:T44,"BLOCKED")',
        f"=COUNTIF('Bug Summary'!C5:C12,A{r_num})",
    ]
    for c_offset, f_str in enumerate(formulas):
        cell = s4.cell(row=r_num, column=2 + c_offset, value=f_str)
        cell.number_format = '0'
        cell.alignment = Alignment(horizontal='center', vertical='center')

for col_idx in range(2, 11):
    col_let = get_column_letter(col_idx)
    cell = s4.cell(row=8, column=col_idx, value=f'=SUM({col_let}5:{col_let}7)')
    cell.font = BOLD_FONT
    cell.number_format = '0'
    cell.alignment = Alignment(horizontal='center', vertical='center')

# Actual Newman stats table below
newman_stats = [
    ['Metric', 'Main Suite', 'Data-Driven', 'Source / Evidence'],
    ['HTTP Requests', m_full['mainRequests']['total'], m_full['dataDrivenRequests']['total'], f'{d_full}/summary.json'],
    ['Newman Assertions', m_full['mainAssertions']['total'], m_full['dataDrivenAssertions']['total'], 'Actual Newman stats'],
    ['Failed Assertions', m_full['mainAssertions']['failed'], m_full['dataDrivenAssertions']['failed'], 'Actual Newman stats'],
    ['DB Sidecar Assertions', m_full['databaseAssertions'], None, 'database-checks.json'],
    ['DB Sidecar Failures', m_full['databaseFailed'], None, 'database-checks.json'],
]
for idx, rdata in enumerate(newman_stats, start=11):
    for c_idx, val in enumerate(rdata, start=1):
        cell = s4.cell(row=idx, column=c_idx, value=val)
        cell.border = CELL_BORDER
        if idx == 11:
            cell.fill = HEAD_FILL
            cell.font = HEAD_FONT
            cell.alignment = Alignment(horizontal='center', vertical='center')
        else:
            cell.font = BODY_FONT
            cell.alignment = Alignment(vertical='center', wrap_text=True)

s4.cell(row=18, column=1, value='Note: All 105 AI test cases are HUMAN_APPROVED; 15 extended cases are STUDENT_AUTHORED (Total 120: 92 executed, 61 PASS, 31 FAIL, 28 BLOCKED).').font = BODY_FONT

# 6. Bug Summary (8 bugs)
s5 = wb.create_sheet('Bug Summary')
bug_rows = [
    [b['id'], b['title'], b['feature'], b['severity'], b['status'], b['case'], b['evidence'], b['issue'], b['screenshot']]
    for b in bugs
]
style_sheet(
    s5,
    'Confirmed Bugs — Published on GitHub Issues (#1–#8)',
    ['Bug ID', 'Title', 'Feature', 'Severity', 'Status', 'Reproducing Case', 'Evidence', 'GitHub Issue URL', 'Postman Screenshot'],
    bug_rows,
    [16, 56, 12, 14, 34, 22, 52, 52, 24]
)

# 7. Coverage Summary
s6 = wb.create_sheet('Coverage Summary')
cov_rows = [
    ['FR04', 'phone 9/10/11/12; prefix/types; editable, readonly & mass-assignment fields', 'SEC01/02/04/05/06; Bearer format', 'Minimum derived profile schema + negative sensitive check', 'GET -> PUT -> GET; XSS-safe cleanup sequence', 'name/address max length & concurrency UNSPECIFIED; README FR04'],
    ['FR11', 'own/foreign IDs; missing/invalid/Basic JWT; empty/multiple/admin history', 'SEC02; IDOR/BOLA across all states; source SQL binding', 'Minimum list/detail schema + DESC sort order', '5 seeded states; non-mutating history', 'pagination/malformed ID contracts UNSPECIFIED; README FR11'],
    ['FR16', 'name/price/container classes; high VND price; 5-row bulk; string type guard', 'SEC02/03/05; multi-row BFLA', 'Minimum import/error schema', 'valid insert; [valid,invalid] & [invalid,valid] rollback', 'CSV UI/RFC4180 browser evidence pending; README FR16'],
    ['SEC01', 'Storage outside selected M5 scope', 'Profile exposure caught by M5-FR04-ST001 & TC001..003', 'Negative assertion on password & reset_token', 'No FR01 tests', 'README security §9'],
    ['SEC04', 'API literal XSS strings + Content-Type JSON check', 'API layer verified (UNVERIFIED UI DOM)', 'application/json header verified', 'Round-trip persistence check', 'README security §9'],
    ['SEC07', 'OTP belongs to FR03', 'INAPPLICABLE', 'No OTP schema assertions', 'No reset sequence', 'README security §9'],
]
style_sheet(
    s6,
    'Coverage Summary and Known Contract Gaps',
    ['Feature / SEC', 'Parameter Coverage', 'Security Coverage', 'Schema', 'State Coverage', 'Limit / Source'],
    cov_rows,
    [18, 62, 48, 44, 52, 62]
)

out_xlsx = R / 'reports/Test_Cases.xlsx'
wb.save(out_xlsx)
print('Saved Excel workbook:', out_xlsx, 'sheets:', wb.sheetnames)
