"""M4.1-M4.3, M4.7 nối vào API: đổi kết quả solve_linear sang các bước của M8."""
from dataclasses import replace
from typing import Any

from app.core.algebra.rational import Rational
from app.core.classifier.classifier import Classification, RecurrenceType, classify
from app.core.classifier.exppoly import ExpPoly
from app.core.parser.validator import process
from app.core.solvers.linear import VERIFY_TERMS, Solution, evaluate, solve_linear
from app.core.solvers.linear_symbolic import solve_linear_symbolic
from app.schemas import SolveMethod
from app.schemas.recurrence import RecurrenceRequest

from .solver import MissingInitialConditions, UnsupportedRecurrence

_LINEAR = {
    RecurrenceType.LINEAR_HOMOGENEOUS: SolveMethod.CHARACTERISTIC_EQUATION,
    RecurrenceType.LINEAR_NON_HOMOGENEOUS: SolveMethod.UNDETERMINED_COEFFICIENTS,
}


def _expression(terms: ExpPoly) -> list[dict[str, Any]]:
    return [
        {"coefficient": str(c), "power": power, "base": str(base)}
        for base, poly in sorted(terms.items(), key=lambda item: item[0])
        for power, c in enumerate(poly.coeffs)
        if not c.is_zero()
    ]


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


def _steps(c: Classification, s: Solution) -> list[dict[str, Any]]:
    assert s.start is not None and c.valid_from is not None
    given = c.problem.initial_conditions
    # Phần thuần nhất = nghiệm cuối trừ nghiệm riêng; hằng số đọc theo cơ sở n^j r^n.
    basis = [(j, r) for r, m in s.roots for j in range(m)]
    names = [f"C{i}" for i in range(1, len(basis) + 1)]
    # Giải lại không điều kiện đầu thì `terms` chính là nghiệm riêng.
    bare = replace(c, problem=replace(c.problem, initial_conditions={}), valid_from=None)
    particular = solve_linear(bare).terms
    constants = {}
    for name, (j, r) in zip(names, basis):
        total = s.terms[r][j] if r in s.terms else Rational(0)
        extra = particular[r][j] if r in particular else Rational(0)
        constants[name] = total - extra

    equations = [
        {
            "coefficients": {name: str(Rational(n) ** j * r ** n) for name, (j, r) in zip(names, basis)},
            "rhs": str(given[n] - evaluate(particular, n)),
        }
        for n in range(s.start, c.valid_from)
    ]
    homogeneous, position = [], 0
    for r, multiplicity in s.roots:
        homogeneous.append({"root": str(r), "constants": names[position:position + multiplicity]})
        position += multiplicity

    data: list[tuple[str, dict[str, Any]]] = [
        ("classification", {"order": len(c.coefficients)}),
        ("characteristic_equation", {"coefficients": [str(x) for x in c.coefficients]}),
        ("roots", {"roots": [{"value": str(r), "multiplicity": m} for r, m in s.roots]}),
        ("homogeneous_solution", {"terms": homogeneous}),
    ]
    if c.forcing:
        data.append(("particular_solution", {"expression": _expression(particular)}))
    data += [
        ("initial_system", {"equations": equations}),
        ("constants", {"values": {name: str(v) for name, v in constants.items()}}),
        ("final_formula", {"expression": _expression(s.terms)}),
    ]
    return [{"kind": kind, "data": payload} for kind, payload in data]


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
