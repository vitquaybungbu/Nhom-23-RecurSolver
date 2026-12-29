"""M9.4 - Explanation Service: nối đầu ra bộ giải với Module 8."""
import json
from fractions import Fraction
from typing import Any

from pydantic import ValidationError

from app.core.explanation import ExplanationError, Method, Report, StepKind, build_report
from app.core.explanation.exact import exact_text, is_zero
from app.core.explanation.verification import MIN_TERMS
from app.schemas import (
    LeanCheck,
    NumericCheck,
    RecurrenceType,
    SolutionResult,
    SolutionStep,
    SolveMethod,
    VerificationResult,
    VerificationStatus,
)
from app.schemas import StepKind as ResultKind

from . import algebraic_report, asymptotic_report
from .solver import SolverOutput


def explain(raw: Any, index_start: int) -> Report:
    try:
        output = SolverOutput.model_validate(raw)
    except ValidationError as error:
        raise ExplanationError("INVALID_SOLVER_OUTPUT", "Đầu ra bộ giải sai cấu trúc") from error
    if output.method == algebraic_report.METHOD:
        return algebraic_report.report(output, index_start)
    if output.method in asymptotic_report.METHODS:
        return asymptotic_report.report(output)
    checks = dict(output.verification or {})
    checks.pop("lean", None)  # kết quả Lean chỉ được lấy từ bộ kiểm chứng (M9.5)
    return build_report(output.method, output.steps, index_start, checks)


# ---- Chuyển lời giải M8 sang SolutionResult (Data Model bước 0) ----------

_METHODS = {
    Method.LINEAR_HOMOGENEOUS: (RecurrenceType.LINEAR_HOMOGENEOUS, SolveMethod.CHARACTERISTIC_EQUATION),
    Method.LINEAR_NONHOMOGENEOUS: (RecurrenceType.LINEAR_NON_HOMOGENEOUS, SolveMethod.UNDETERMINED_COEFFICIENTS),
}
_KINDS = {
    StepKind.GENERATING_SETUP: ResultKind.SETUP,
    StepKind.GENERATING_FRACTION: ResultKind.TRANSFORM,
    StepKind.PARTIAL_FRACTIONS: ResultKind.TRANSFORM,
    StepKind.GENERATING_RESULT: ResultKind.RESULT,
    StepKind.CLASSIFICATION: ResultKind.SETUP,
    StepKind.CHARACTERISTIC_EQUATION: ResultKind.TRANSFORM,
    StepKind.ROOTS: ResultKind.ROOTS,
    StepKind.HOMOGENEOUS_SOLUTION: ResultKind.TRANSFORM,
    StepKind.PARTICULAR_SOLUTION: ResultKind.TRANSFORM,
    StepKind.INITIAL_SYSTEM: ResultKind.SOLVE_SYSTEM,
    StepKind.CONSTANTS: ResultKind.SOLVE_SYSTEM,
    StepKind.FINAL_FORMULA: ResultKind.RESULT,
}


def _number(value: Fraction) -> str:
    """Số âm và phân số được đặt trong ngoặc để công thức không bị hiểu nhầm."""
    return str(value) if value >= 0 and value.denominator == 1 else f"({value})"


def _ascii_formula(expression: list[dict[str, Any]], variable: str, sequence: str = "a") -> str:
    """Các số hạng coefficient * n^power * base^n thành "a(n) = 2*3^n - 2^n"."""
    text = ""
    for term in expression:
        if isinstance(term['coefficient'], dict) or isinstance(term['base'], dict):
            if is_zero(term['coefficient']):
                continue
            coefficient_text = exact_text(term['coefficient'])
            base_text = exact_text(term['base'])
            power = f'*{variable}^{term["power"]}' if term['power'] else ''
            text += (' + ' if text else '') + f'({coefficient_text}){power}*({base_text})^{variable}'
            continue
        coefficient, base = Fraction(term["coefficient"]), Fraction(term["base"])
        if coefficient == 0:
            continue
        factors = []
        if term["power"]:
            factors.append(variable if term["power"] == 1 else f"{variable}^{term['power']}")
        if base != 1:
            factors.append(f"{_number(base)}^{variable}")
        size = abs(coefficient)
        if size != 1 or not factors:
            factors.insert(0, _number(size))
        sign = "-" if coefficient < 0 else "+"
        term_text = "*".join(factors)
        text += f" {sign} {term_text}" if text else (f"-{term_text}" if sign == "-" else term_text)
    return f"{sequence}({variable}) = {text or '0'}"


def _join_latex(lines: tuple[str, ...]) -> str:
    if len(lines) == 1:
        return lines[0]
    return r"\begin{gathered} " + r" \\ ".join(lines) + r" \end{gathered}"


def numeric_check(payload: dict[str, Any] | None) -> NumericCheck:
    """Cùng quy tắc với M8.6: đạt khi khớp từ 100 số hạng. `payload` đã qua explain()."""
    if payload is None:
        return NumericCheck()
    checked = payload["terms_checked"]
    if not payload["passed"]:
        status = VerificationStatus.FAILED
    elif checked >= MIN_TERMS:
        status = VerificationStatus.PASSED
    else:
        status = VerificationStatus.NOT_VERIFIED
    return NumericCheck(status=status, terms_checked=checked)


def to_solution_result(raw: Any, index_start: int = 0, variable: str = "n") -> SolutionResult:
    """Đầu ra bộ giải -> SolutionResult. Kết quả Lean không lấy từ bộ giải."""
    report = explain(raw, index_start)  # chặn dữ liệu sai trước
    output = SolverOutput.model_validate(raw)
    if output.method == algebraic_report.METHOD:
        return algebraic_report.unpack(output, report)
    if output.method in asymptotic_report.METHODS:
        return asymptotic_report.unpack(output)
    classification = next(s["data"] for s in output.steps if s["kind"] == "classification")
    generating = report.method is Method.GENERATING_FUNCTION
    if generating:
        recurrence_type = RecurrenceType.LINEAR_NON_HOMOGENEOUS if classification.get('nonhomogeneous') else RecurrenceType.LINEAR_HOMOGENEOUS
        method = SolveMethod.GENERATING_FUNCTION
    else:
        recurrence_type, method = _METHODS[report.method]
    final_kind = StepKind.GENERATING_RESULT if generating else StepKind.FINAL_FORMULA
    final = next(s['data'] for s in output.steps if s['kind'] == final_kind.value)
    sequence = classification.get("sequence", "a")
    steps = [
        SolutionStep(
            index=step.number, kind=_KINDS[step.kind], title=step.title,
            latex=_join_latex(step.latex), explanation=step.explanation,
            meta={"source_kind": step.kind.value},
        )
        for step in report.steps
    ]
    # Data Model chưa có chỗ cho điều kiện áp dụng (M8.5): giữ tạm ở meta của bước đầu.
    steps[0].meta["conditions"] = "\n".join(c.text for c in report.conditions)

    if "start" in final:
        steps[-1].meta["formula_start"] = str(final["start"])
        steps[-1].meta["exceptions"] = json.dumps(final.get("exceptions", {}))

    if generating:
        steps[-1].meta['closed_form'] = str(final['closed_form']).lower()
        steps[-1].meta['generating_fraction'] = json.dumps({k: final[k] for k in ('numerator','denominator','start')})
    symbol = 'z' if variable == 'x' else 'x'
    if generating:
        steps[-1].meta['generating_variable'] = symbol
    exponent = variable if not final.get('start') else f'({variable}-{final["start"]})'
    formula = _ascii_formula(final['expression'], variable, sequence) if not generating or final['closed_form'] else f'{sequence}({variable}) = [{symbol}^{exponent}] A({symbol})' 
    return SolutionResult(
        recurrence_type=recurrence_type,
        method=method,
        formula=formula,
        formula_latex=steps[-1].latex,
        steps=steps,
        verification=VerificationResult(
            numeric=numeric_check((output.verification or {}).get("numeric")),
            lean=LeanCheck(),
        ),
    )
