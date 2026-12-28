"""Portable PDF export; formulas are rendered as literal LaTeX source.

Use an installed Unicode TrueType font, not a bundled or downloaded font.
"""

import os
from io import BytesIO
from pathlib import Path
from threading import Lock
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFError, TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Flowable, Paragraph, SimpleDocTemplate, Spacer

from app.core.explanation import Report
from app.schemas.recurrence import RecurrenceRequest


class ExportUnavailable(Exception):
    pass


_FONT_LOCK = Lock()
_FONT = 'RecurSolverUnicode'


def _font() -> str:
    with _FONT_LOCK:
        if _FONT in pdfmetrics.getRegisteredFontNames():
            return _FONT
        windows = Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts'
        candidates = [os.environ.get('RECURSOLVER_PDF_FONT'),
                      '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
                      '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf',
                      str(windows/'arial.ttf'), '/System/Library/Fonts/Supplemental/Arial.ttf']
        for path in candidates:
            if path and Path(path).is_file():
                try:
                    font = TTFont(_FONT, path)
                    if all(ord(c) in font.face.charWidths for c in 'Tiếng Việt ệ ữ ộ Θ ≠ ≥ − …'):
                        pdfmetrics.registerFont(font)
                        return _FONT
                except (OSError, ValueError, TTFError):
                    continue
        raise ExportUnavailable('PDF requires a Unicode TTF font. Set RECURSOLVER_PDF_FONT to its path.')


def render_pdf(report: Report, mock: bool, request: RecurrenceRequest | None = None) -> bytes:
    font = _font()
    stream = BytesIO()
    doc = SimpleDocTemplate(stream, pagesize=A4, leftMargin=42, rightMargin=42,
                            topMargin=44, bottomMargin=46, title='RecurSolver - Loi giai')
    normal = ParagraphStyle('body', fontName=font, fontSize=10, leading=15,
                            textColor=colors.HexColor('#182331'), spaceAfter=7, splitLongWords=1)
    title = ParagraphStyle('title', parent=normal, fontSize=21, leading=27, spaceAfter=10)
    heading = ParagraphStyle('heading', parent=normal, fontSize=12, leading=17,
                             textColor=colors.HexColor('#17486c'), spaceBefore=12, keepWithNext=True)
    formula = ParagraphStyle('formula', parent=normal, fontSize=9, leading=14, leftIndent=9,
                             rightIndent=6, borderPadding=6, backColor=colors.HexColor('#f1f4f6'), alignment=TA_LEFT)
    story: list[Flowable] = []

    def add(text: object, style: ParagraphStyle=normal) -> None:
        # All solver/user strings are text, never ReportLab markup.
        story.append(Paragraph(escape(str(text)).replace('\n','<br/>'), style))

    add('RecurSolver | Lời giải', title)
    add('Phương pháp: ' + report.method.value)
    if mock:
        add('Lưu ý: BỘ GIẢI GIẢ (dữ liệu nhập sẵn).')
    if request is not None:
        add('Đề bài', heading)
        add(request.recurrence, formula)
        add('Điều kiện đầu: ' + (', '.join(f'{i}: {v}' for i,v in sorted(request.initial_conditions.items(), key=lambda item:int(item[0]))) or 'Không cung cấp'))
        add(f'Biến chỉ số: {request.variable}; chỉ số bắt đầu: {request.index_start}')
    add('Điều kiện áp dụng', heading)
    for c in report.conditions:
        add(c.text + (' (đã kiểm tra cấu trúc)' if c.checked else ' (giả thiết)'))
    add('Công thức được xuất dưới dạng mã LaTeX, không phải bản dàn công thức toán học.')
    for step in report.steps:
        add(f'Bước {step.number}. {step.title}', heading)
        add(step.explanation)
        for line in step.latex:
            add(line, formula)
    add('Kiểm chứng', heading)
    add(report.verification.headline)
    for detail in report.verification.details:
        add(detail)
    story.append(Spacer(1, 4))

    def footer(canvas: Canvas, document: SimpleDocTemplate) -> None:
        canvas.setFont(font, 9)
        canvas.setFillColor(colors.HexColor('#536272'))
        canvas.drawString(42, 25, 'RecurSolver')
        canvas.drawRightString(A4[0]-42, 25, f'Trang {document.page}')

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return stream.getvalue()
