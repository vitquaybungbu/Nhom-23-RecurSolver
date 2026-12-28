"""M8.7 - Gộp M8.1-M8.6 thành một bản lời giải và xuất ra Markdown / JSON."""
from collections.abc import Iterable, Mapping
from typing import Any

from pydantic import BaseModel, ConfigDict

from .builder import build_solution
from .collector import StepCollector
from .conditions import Condition, list_conditions
from .explain import ExplainedStep, explain_solution
from .models import Method
from .verification import VerificationView, present_verification


class Report(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    method: Method
    steps: tuple[ExplainedStep, ...]
    conditions: tuple[Condition, ...]
    verification: VerificationView


def build_report(
    method: Method | str,
    steps: Iterable[Mapping[str, Any]],
    index_start: int = 0,
    verification: dict[str, Any] | None = None,
) -> Report:
    """Cửa vào duy nhất của M8 cho M9. Mọi dữ liệu sai đều ném ExplanationError."""
    solution = build_solution(method, StepCollector.from_payload(steps).steps)
    return Report(
        method=solution.method,
        steps=explain_solution(solution),
        conditions=list_conditions(solution, index_start),
        verification=present_verification(verification),
    )


def to_json(report: Report) -> str:
    return report.model_dump_json(indent=2)


def to_markdown(report: Report) -> str:
    lines = ["# Lời giải", "", "## Điều kiện áp dụng", ""]
    lines += [
        f"- {c.text} ({'đã kiểm tra' if c.checked else 'giả thiết'})" for c in report.conditions
    ]
    for step in report.steps:
        lines += ["", f"## Bước {step.number}. {step.title}", "", step.explanation]
        for formula in step.latex:
            lines += ["", "$$", formula, "$$"]
    lines += ["", "## Kiểm chứng", "", f"**{report.verification.headline}**", ""]
    lines += [f"- {detail}" for detail in report.verification.details]
    return "\n".join(lines) + "\n"
