"""M4/M9 adapter. Keep M8's raw contract for rational-root solutions."""
from dataclasses import replace
from fractions import Fraction
import json
from typing import Any

from app.core.algebra.rational import Rational
from app.core.classifier.classifier import classify
from app.core.parser.validator import process
from app.core.solvers.dispatch import LINEAR, dispatch
from app.core.solvers.linear import Solution
from app.core.solvers.linear_algebraic import AlgebraicLinearSolution
from app.core.solvers.generating_function import GeneratingFunctionResult
from app.core.solvers.master import MasterNotApplicable
from app.schemas import SolutionResult, SolutionStep, StepKind, SolveMethod, RecurrenceType, VerificationResult, LeanCheck, VerificationStatus
from app.schemas.recurrence import RecurrenceRequest
from .linear_steps import _steps
from .explanation import numeric_check
from .solver import MissingInitialConditions, UnsupportedRecurrence


def _poly(coeffs, variable):
    parts = []
    for i, value in enumerate(coeffs):
        q = Fraction(str(value))
        if not q:
            continue
        a = abs(q)
        coefficient = str(a.numerator) if a.denominator == 1 else rf"\frac{{{a.numerator}}}{{{a.denominator}}}"
        body = ("" if i == 0 else variable if i == 1 else f"{variable}^{{{i}}}")
        piece = (coefficient if i == 0 or a != 1 else "") + body
        parts.append((q < 0, piece))
    return "".join(("-" if neg else "+" if j else "") + p for j, (neg, p) in enumerate(parts)) or "0"


def _new_result(c, result, variable):
    solution = result.result
    if not isinstance(solution, (AlgebraicLinearSolution, GeneratingFunctionResult)):
        return SolutionResult.model_validate(solution.to_dict())
    steps = []
    def add(kind, title, latex, explanation, **meta):
        steps.append(SolutionStep(index=len(steps)+1, kind=kind, title=title,
                                  latex=latex, explanation=explanation, meta=meta))
    add(StepKind.SETUP, "Nhận dạng truy hồi", f"k={len(c.coefficients)}", "Truy hồi tuyến tính hệ số hằng.")
    if isinstance(solution, GeneratingFunctionResult):
        assert solution.numerator is not None and solution.denominator is not None
        s = solution.start
        d = _poly([Rational(1), *(-v for v in c.coefficients)], "x")
        n = _poly(solution.numerator.coeffs, "x")
        den = _poly(solution.denominator.coeffs, "x")
        add(StepKind.TRANSFORM, "Lập hàm sinh", rf"A(x)=\sum_{{j\ge0}} a_{{{s}+j}}x^j", "Dịch chỉ số về 0.")
        add(StepKind.TRANSFORM, "Mẫu số truy hồi", f"D(x)={d}", "Nhân hàm sinh với đa thức truy hồi, xử lý điều kiện đầu và vế phải.")
        add(StepKind.TRANSFORM, "Phân thức hàm sinh", rf"A(x)=\frac{{{n}}}{{{den}}}", "Hàm sinh hữu tỷ chính xác.")
        latex = rf"a_{{{variable}}}=[x^{{{variable}-{s}}}]\frac{{{n}}}{{{den}}}"
        formula = f"a({variable}) = [x^({variable}-{s})] {solution.expression}"
        add(StepKind.RESULT, "Trích hệ số", latex, "Tính hệ số bằng phép rút gọn đa thức và Fiduccia.",
            generating_certificate=json.dumps({"representation": "rational_generating_function",
                "start": s, "numerator": [str(v) for v in solution.numerator.coeffs],
                "denominator": [str(v) for v in solution.denominator.coeffs]}, separators=(",", ":")))
    else:
        add(StepKind.TRANSFORM, "Phương trình đặc trưng", _poly(c.characteristic_polynomial().coeffs, "r")+"=0", "Lập đa thức đặc trưng.")
        factors = []
        pieces = []
        for i, g in enumerate(solution.groups, 1):
            f = _poly(g.factor.coeffs, "r")
            factors.append(rf"f_{{{i}}}(r)={f},\quad m_{{{i}}}={g.multiplicity}")
            weights = [rf"\left({_poly(q.coeffs, 'r')}\right)t^{{{j}}}" for j,q in enumerate(g.weights) if not q.is_zero()]
            if weights:
                pieces.append(rf"\sum_{{r:f_{{{i}}}(r)=0}}\left({' + '.join(weights)}\right)r^t")
        add(StepKind.ROOTS, "Nhóm nghiệm đại số", r"\begin{gathered}"+r"\\".join(factors)+r"\end{gathered}", "Mỗi nhóm gồm tất cả nghiệm của nhân tử không lặp; không xấp xỉ nghiệm.")
        add(StepKind.SOLVE_SYSTEM, "Xác định trọng số", r"S_f(j)=\sum_{f(r)=0}r^j", "Dùng Newton–Girard và Gauss–Jordan trên số hữu tỷ để xác định trọng số từ điều kiện đầu.")
        for p in solution.particular:
            base = _poly([p.base], "r")
            pieces.append(rf"\left({_poly(p.polynomial.coeffs, variable)}\right)\left({base}\right)^{{{variable}}}")
        latex = rf"a_{{{variable}}}="+(' + '.join(pieces) or '0')+rf",\quad t={variable}-{solution.start}"
        formula = f"a({variable}) = {solution.formula}".replace("t=n-", f"t={variable}-")
        add(StepKind.RESULT, "Nghiệm tường minh dạng tổng nghiệm", latex, "Biểu diễn chính xác bằng tổng hữu hạn trên các nghiệm đại số đã định nghĩa.",
            algebraic_certificate=json.dumps(solution.to_dict(), ensure_ascii=False, separators=(",", ":")))
    return SolutionResult(recurrence_type=RecurrenceType(c.kind.value), method=SolveMethod(result.method),
                          formula=formula, formula_latex=latex, steps=steps,
                          verification=VerificationResult(numeric=numeric_check(result.numeric), lean=LeanCheck()))


class DispatchSolver:
    is_mock = False

    def solve(self, request: RecurrenceRequest) -> dict[str, Any] | SolutionResult:
        problem = process(request.recurrence, request.variable)
        given = {int(n): Rational.from_str(v) for n,v in request.initial_conditions.items()}
        c = classify(replace(problem, initial_conditions=given))
        if c.kind in LINEAR and len(given) < (problem.order or 0):
            raise MissingInitialConditions(f"Cần {problem.order} điều kiện đầu.")
        try:
            result = dispatch(c, request.method.value)
        except MasterNotApplicable:
            raise
        except (ValueError, TypeError, ArithmeticError) as error:
            raise UnsupportedRecurrence(str(error)) from error
        if isinstance(result.result, Solution):
            return {"method": c.kind.value, "steps": _steps(c, result.result), "verification": {"numeric": result.numeric}}
        return _new_result(c, result, request.variable)
