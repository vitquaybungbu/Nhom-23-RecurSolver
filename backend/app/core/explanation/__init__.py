"""M8 - Explanation Engine. Hiện có: M8.1 (thu thập bước), M8.2 (dựng lời giải), M8.3 (LaTeX), M8.4 (tiếng Việt), M8.5 (điều kiện), M8.6 (kiểm chứng), M8.7 (xuất)."""
from .builder import build_solution
from .collector import StepCollector
from .conditions import Condition, list_conditions
from .explain import ExplainedStep, explain_solution
from .export import Report, build_report, to_json, to_markdown
from .latex import render_solution, render_step
from .models import ExplanationError, Method, RawStep, Solution, SolutionStep, StepKind
from .verification import Level, VerificationView, present_verification

__all__ = [
    "Condition",
    "ExplainedStep",
    "ExplanationError",
    "Level",
    "Method",
    "RawStep",
    "Report",
    "Solution",
    "SolutionStep",
    "StepCollector",
    "StepKind",
    "VerificationView",
    "build_report",
    "build_solution",
    "explain_solution",
    "list_conditions",
    "present_verification",
    "render_solution",
    "render_step",
    "to_json",
    "to_markdown",
]
