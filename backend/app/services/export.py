"""M9.7 - Export Service: đóng gói lời giải của M8 thành file tải về."""
import json
from enum import Enum

from app.core.explanation import Report, to_json, to_markdown

MOCK_NOTICE = "> Lưu ý: lời giải này lấy từ BỘ GIẢI GIẢ (dữ liệu nhập sẵn)."


class ExportFormat(str, Enum):
    MARKDOWN = "markdown"
    JSON = "json"


def export_report(report: Report, fmt: ExportFormat, mock: bool) -> tuple[str, str, str]:
    """Trả (nội dung, media type, tên file)."""
    if fmt is ExportFormat.JSON:
        body = json.dumps({"mock": mock, "report": json.loads(to_json(report))}, ensure_ascii=False, indent=2)
        return body, "application/json", "loi_giai.json"
    text = to_markdown(report)
    if mock:
        text = f"{MOCK_NOTICE}\n\n{text}"
    return text, "text/markdown; charset=utf-8", "loi_giai.md"


from app.schemas import SolutionResult


def export_solution(result: SolutionResult, fmt: ExportFormat, mock: bool) -> tuple[str, str, str]:
    """Export new M4 methods, retaining the mock/report wrapper."""
    if fmt is ExportFormat.JSON:
        return json.dumps({"mock": mock, "report": result.model_dump(mode="json")}, ensure_ascii=False, indent=2), "application/json", "loi_giai.json"
    lines = ["# Lời giải", "", f"Phương pháp: {result.method.value}"]
    for step in result.steps:
        lines += ["", f"## Bước {step.index}. {step.title}", "", step.explanation, "", "$$", step.latex, "$$"]
    lines += ["", "## Kiểm chứng", "", f"Số học: {result.verification.numeric.status.value}; Lean: chưa kiểm chứng."]
    return "\n".join(lines), "text/markdown; charset=utf-8", "loi_giai.md"
