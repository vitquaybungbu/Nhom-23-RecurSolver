"""M4.1-M4.3, M4.7 nối vào API: đổi kết quả solve_linear sang các bước của M8."""
from dataclasses import replace
from typing import Any

from app.core.algebra.rational import Rational
from app.core.classifier.classifier import Classification, RecurrenceType, classify
from app.core.parser.validator import process
from app.core.solvers.linear import VERIFY_TERMS, solve_linear
from app.core.solvers.linear_symbolic import solve_linear_symbolic
from app.schemas import SolveMethod
from app.schemas.recurrence import RecurrenceRequest

from .solver import MissingInitialConditions, UnsupportedRecurrence
from .linear_steps import _steps

_LINEAR = {
    RecurrenceType.LINEAR_HOMOGENEOUS: SolveMethod.CHARACTERISTIC_EQUATION,
    RecurrenceType.LINEAR_NON_HOMOGENEOUS: SolveMethod.UNDETERMINED_COEFFICIENTS,
}




def _classify(request: RecurrenceRequest) -> Classification:
    problem = process(request.recurrence, request.variable)
    given = {int(n): Rational(*map(int, v.split("/"))) for n, v in request.initial_conditions.items()}
    result = classify(replace(problem, initial_conditions=given))
    if result.kind is RecurrenceType.UNSUPPORTED:
        raise UnsupportedRecurrence(f"Chưa hỗ trợ: {result.reason}.")
    if result.kind not in _LINEAR:
        raise UnsupportedRecurrence("Truy hồi chia để trị chưa được nối vào endpoint này.")
    if request.method not in (SolveMethod.AUTO, _LINEAR[result.kind]):
        raise UnsupportedRecurrence(f"Phương pháp {request.method.value} không dùng cho bài này.")
    assert problem.order is not None
    if len(given) < problem.order:
        raise MissingInitialConditions(f"Cần {problem.order} điều kiện đầu.")
    if len(result.coefficients) != problem.order:
        raise UnsupportedRecurrence("Hệ số của số hạng xa nhất bằng 0; hãy bỏ số hạng đó.")
    return result




class LinearSolver:
    is_mock = False

    def solve(self, request: RecurrenceRequest) -> dict[str, Any]:
        classification = _classify(request)
        solution = solve_linear(classification)
        if solution.status != "success" and "vo ti hoac phuc" in solution.reason:
            # Nhanh dai so chinh xac tach rieng, khong ep nghiem ve Rational/float.
            try:
                symbolic = solve_linear_symbolic(classification)
            except (ValueError, NotImplementedError, TypeError) as error:
                raise UnsupportedRecurrence(f"Chưa giải được bằng nghiệm đại số: {error}.") from error
            roots = [
                {"value": str(root), "multiplicity": multiplicity,
                 "latex": symbolic.roots_latex[i]}
                for i, (root, multiplicity) in enumerate(symbolic.roots)
            ]
            homogeneous_terms = []
            constant_index = 0
            for i, (root, multiplicity) in enumerate(symbolic.roots):
                names = [f"C{constant_index + j + 1}" for j in range(multiplicity)]
                constant_index += multiplicity
                homogeneous_terms.append({
                    "root": str(root), "root_latex": symbolic.roots_latex[i],
                    "constants": names,
                })
            steps = [
                {"kind": "classification", "data": {"order": len(classification.coefficients)}},
                {"kind": "characteristic_equation", "data": {"coefficients": [str(x) for x in classification.coefficients]}},
                {"kind": "roots", "data": {"roots": roots}},
                {"kind": "homogeneous_solution", "data": {"terms": homogeneous_terms}},
            ]
            if classification.forcing:
                steps.append({"kind": "particular_solution", "data": {
                    "expression": [], "symbolic_latex": symbolic.particular_latex,
                }})
            steps.append({"kind": "initial_system", "data": {
                "equations": [
                    {"coefficients": {}, "rhs": str(value), "latex": latex}
                    for value, latex in zip(
                        [classification.problem.initial_conditions[n] for n in
                         range(symbolic.start, classification.valid_from)],
                        symbolic.initial_equations_latex,
                    )
                ]
            }})
            steps.append({"kind": "constants", "data": {
                "values": {f"C{i+1}": value for i, value in enumerate(symbolic.constants)},
                "latex_values": {f"C{i+1}": value for i, value in enumerate(symbolic.constants_latex)},
            }})
            steps.append({"kind": "final_formula", "data": {
                "expression": [], "symbolic_latex": symbolic.formula_latex,
                "symbolic_expression": symbolic.formula,
                "valid_for": f"n >= {symbolic.start}",
            }})
            return {
                "method": classification.kind.value,
                "steps": steps,
                "verification": {"numeric": {"passed": bool(symbolic.verified), "terms_checked": VERIFY_TERMS}},
            }
        if solution.status != "success" or solution.start is None:
            raise UnsupportedRecurrence(f"Chưa giải được: {solution.reason}.")
        # Điều kiện đầu thừa phải khớp công thức, không được lặng lẽ bỏ qua.
        for n, value in classification.problem.initial_conditions.items():
            if solution.value(n) != value:
                raise UnsupportedRecurrence(f"Điều kiện đầu tại {n} mâu thuẫn với truy hồi.")
        return {
            "method": classification.kind.value,
            "steps": _steps(classification, solution),
            "verification": {"numeric": {
                "passed": bool(solution.verified),
                "terms_checked": VERIFY_TERMS + len(classification.coefficients),
            }},
        }
