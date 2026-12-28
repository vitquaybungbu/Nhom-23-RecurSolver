"""M8.2 - Xếp các bước thành lời giải có cấu trúc."""
from collections.abc import Iterable

from .models import ExplanationError, Method, RawStep, Solution, SolutionStep, StepKind

_COMMON = frozenset({
    StepKind.CLASSIFICATION, StepKind.CHARACTERISTIC_EQUATION, StepKind.ROOTS,
    StepKind.HOMOGENEOUS_SOLUTION, StepKind.INITIAL_SYSTEM, StepKind.CONSTANTS,
    StepKind.FINAL_FORMULA,
})
REQUIRED_STEPS = {
    Method.GENERATING_FUNCTION: frozenset({StepKind.CLASSIFICATION, StepKind.GENERATING_SETUP, StepKind.GENERATING_FRACTION, StepKind.GENERATING_RESULT}),
    Method.LINEAR_HOMOGENEOUS: _COMMON,
    Method.LINEAR_NONHOMOGENEOUS: _COMMON | {StepKind.PARTICULAR_SOLUTION},
}
_ORDER = {kind: position for position, kind in enumerate(StepKind)}


def _check_multiplicities(by_kind: dict[StepKind, RawStep]) -> None:
    """Tổng bội các nghiệm phải bằng cấp truy hồi."""
    order = by_kind[StepKind.CLASSIFICATION].data["order"]
    try:
        total = sum(root["multiplicity"] for root in by_kind[StepKind.ROOTS].data["roots"])
    except (KeyError, TypeError):
        raise ExplanationError("INVALID_STEP", "roots: mỗi nghiệm cần 'multiplicity' kiểu int") from None
    if total != order:
        raise ExplanationError("INCONSISTENT_STEPS", f"Tổng bội nghiệm {total} khác cấp {order}")


def build_solution(method: Method | str, steps: Iterable[RawStep]) -> Solution:
    try:
        method = Method(method)
    except ValueError:
        raise ExplanationError("UNSUPPORTED_METHOD", f"Chưa hỗ trợ: {method!r}") from None

    by_kind: dict[StepKind, RawStep] = {}
    for step in steps:
        if step.kind in by_kind:
            raise ExplanationError("DUPLICATE_STEP", f"Bước lặp lại: {step.kind.value}")
        by_kind[step.kind] = step

    if method not in REQUIRED_STEPS:
        raise ExplanationError("UNSUPPORTED_METHOD", f"Cần adapter bước tiệm cận: {method.value}")
    required = REQUIRED_STEPS[method]
    missing = sorted(kind.value for kind in required - by_kind.keys())
    if missing:
        raise ExplanationError("MISSING_STEP", f"Thiếu bước: {missing}")
    optional = {StepKind.PARTIAL_FRACTIONS} if method is Method.GENERATING_FUNCTION else set()
    extra = sorted(kind.value for kind in by_kind.keys() - required - optional)
    if extra:
        raise ExplanationError("UNEXPECTED_STEP", f"Bước thừa với {method.value}: {extra}")

    if method is not Method.GENERATING_FUNCTION:
        _check_multiplicities(by_kind)

    ordered = sorted(by_kind.values(), key=lambda step: _ORDER[step.kind])
    return Solution(
        method=method,
        steps=tuple(
            SolutionStep(number=number, kind=step.kind, data=step.data)
            for number, step in enumerate(ordered, start=1)
        ),
    )
