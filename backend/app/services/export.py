"""M9.7 - Export Service: đóng gói lời giải của M8 thành file tải về."""

import json
from enum import Enum
from typing import Any

from app.core.explanation import Report, to_json, to_markdown
from app.schemas.recurrence import RecurrenceRequest
from app.services.pdf_export import render_pdf
from app.services.solver import SolverOutput

MOCK_NOTICE = "> Lưu ý: lời giải này lấy từ BỘ GIẢI GIẢ (dữ liệu nhập sẵn)."


class ExportFormat(str, Enum):
    MARKDOWN = "markdown"
    JSON = "json"
    PDF = "pdf"


def export_report(report: Report, fmt: ExportFormat, mock: bool,
                  request: RecurrenceRequest | None = None, raw: dict[str, Any] | None = None) -> tuple[str | bytes, str, str]:
    """Trả (nội dung, media type, tên file)."""
    if fmt is ExportFormat.PDF:
        return render_pdf(report, mock, request), "application/pdf", "loi_giai.pdf"
    if fmt is ExportFormat.JSON:
        payload = {"mock": mock, "report": json.loads(to_json(report))}
        if request is not None and raw is not None:
            output = SolverOutput.model_validate(raw).model_dump(mode="json")
            # Never publish a Lean claim originating from a solver.
            if output["verification"]:
                output["verification"].pop("lean", None)
            payload.update(request=request.model_dump(mode="json"), output=output)
        body = json.dumps(payload, ensure_ascii=False, indent=2)
        return body, "application/json", "loi_giai.json"
    text = to_markdown(report)
    if mock:
        text = f"{MOCK_NOTICE}\n\n{text}"
    return text, "text/markdown; charset=utf-8", "loi_giai.md"
