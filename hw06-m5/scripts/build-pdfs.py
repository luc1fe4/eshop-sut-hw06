from pathlib import Path
from xml.sax.saxutils import escape
import re, json
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, LongTable, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader

R = Path(__file__).resolve().parents[1]
pdfmetrics.registerFont(TTFont('VN', 'C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('VNB', 'C:/Windows/Fonts/arialbd.ttf'))
pdfmetrics.registerFontFamily('VN', normal='VN', bold='VNB', italic='VN', boldItalic='VNB')

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyVN', fontName='VN', fontSize=10, leading=15, spaceAfter=7, textColor=colors.HexColor('#263447'), wordWrap='CJK'))
styles.add(ParagraphStyle(name='TitleVN', fontName='VNB', fontSize=19, leading=25, spaceAfter=18, textColor=colors.HexColor('#203C59')))
styles.add(ParagraphStyle(name='HeadingVN', fontName='VNB', fontSize=13, leading=18, spaceBefore=13, spaceAfter=7, keepWithNext=True, textColor=colors.HexColor('#203C59')))
styles.add(ParagraphStyle(name='CellVN', fontName='VN', fontSize=8, leading=11, wordWrap='CJK'))
styles.add(ParagraphStyle(name='CellHeadVN', fontName='VNB', fontSize=8, leading=11, textColor=colors.white, wordWrap='CJK'))

def rich(s):
    s = escape(s.strip())
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1 (\2)', s)
    s = re.sub(r'`([^`]+)`', r'<font color="#294F72">\1</font>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    return s

def footer(c, d):
    c.saveState()
    c.setStrokeColor(colors.HexColor('#D3DCE4'))
    c.line(42, 40, 553, 40)
    c.setFont('VN', 8)
    c.setFillColor(colors.HexColor('#5C6C7E'))
    c.drawString(42, 27, 'HW06 M5 | 23120330 | Reviewed & Verified')
    c.drawRightString(553, 27, str(d.page))
    c.restoreState()

def render(stem):
    text = (R / f'reports/{stem}.md').read_text('utf8')
    lines = text.splitlines()
    story = []
    i = 0
    code = False
    while i < len(lines):
        line = lines[i]
        if line.startswith('```'):
            code = not code
            i += 1
            continue
        if not line.strip():
            i += 1
            continue
        if line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [v.strip() for v in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[: -]+', v or '-') for v in cells):
                    rows.append(cells)
                i += 1
            n = max(map(len, rows))
            rows = [x + [''] * (n - len(x)) for x in rows]
            width = 511
            if n == 3:
                widths = [width * 0.35, width * 0.18, width * 0.47]
            elif n == 5:
                widths = [width * 0.19, width * 0.2, width * 0.21, width * 0.2, width * 0.2]
            elif n == 7:
                widths = [width * 0.12, width * 0.08, width * 0.18, width * 0.25, width * 0.10, width * 0.16, width * 0.11]
            elif n == 8:
                widths = [width * 0.22, width * 0.11, width * 0.13, width * 0.13, width * 0.11, width * 0.10, width * 0.10, width * 0.10]
            else:
                widths = [width / n] * n
            data = [[Paragraph(rich(v), styles['CellHeadVN' if ri == 0 else 'CellVN']) for v in row] for ri, row in enumerate(rows)]
            table = LongTable(data, colWidths=widths, repeatRows=1, hAlign='LEFT')
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#233C59')),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F2F5F8'), colors.white]),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('LEFTPADDING', (0, 0), (-1, -1), 5),
                ('RIGHTPADDING', (0, 0), (-1, -1), 5),
                ('TOPPADDING', (0, 0), (-1, -1), 6),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ('LINEBELOW', (0, 0), (-1, 0), 0.5, colors.white)
            ]))
            story.extend([table, Spacer(1, 10)])
            continue
        if line.startswith('# '):
            style = 'TitleVN'
            line = line[2:]
        elif line.startswith('## ') or line.startswith('### '):
            style = 'HeadingVN'
            line = line.lstrip('#').strip()
        else:
            style = 'BodyVN'
        if line.startswith('- '):
            line = '• ' + line[2:]
        story.append(Paragraph(rich(line), styles[style]))
        i += 1
    doc = SimpleDocTemplate(
        str(R / f'reports/{stem}.pdf'),
        pagesize=(595.28, 841.89),
        rightMargin=42, leftMargin=42, topMargin=44, bottomMargin=55,
        title=f'{stem} — HW06 M5',
        author='23120330'
    )
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    reader = PdfReader(R / f'reports/{stem}.pdf')
    extract = '\n'.join(p.extract_text() for p in reader.pages)
    assert 'M5' in extract and len(extract) > 500
    return {'file': stem + '.pdf', 'pages': len(reader.pages), 'text_chars': len(extract), 'has_vietnamese': 'sinh viên' in extract or 'cá nhân' in extract}

out = [render(s) for s in ['Main_Report', 'AI_Audit_Report', 'AI_Critique', 'AI_Critique_Draft']]
(R / 'reports/pdf-validation.json').write_text(json.dumps(out, indent=2), encoding='utf8')
print(json.dumps(out))
