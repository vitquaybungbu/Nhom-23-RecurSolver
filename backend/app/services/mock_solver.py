"""BỘ GIẢI GIẢ: chỉ trả dữ liệu nhập sẵn cho 2 bài mẫu. Thay bằng bộ giải của Người 2."""
from typing import Any

from app.schemas import SolveMethod
from app.schemas.recurrence import RecurrenceRequest

from .solver import UnsupportedRecurrence


def _step(kind: str, **data: Any) -> dict[str, Any]:
    return {"kind": kind, "data": data}


def _term(coefficient: str, base: str) -> dict[str, Any]:
    return {"coefficient": coefficient, "power": 0, "base": base}


_HOMOGENEOUS: dict[str, Any] = {"method": "LINEAR_HOMOGENEOUS", "steps": [
    _step("classification", order=2),
    _step("characteristic_equation", coefficients=["5", "-6"]),
    _step("roots", roots=[{"value": "2", "multiplicity": 1}, {"value": "3", "multiplicity": 1}]),
    _step("homogeneous_solution", terms=[{"root": "2", "constants": ["A"]}, {"root": "3", "constants": ["B"]}]),
    _step("initial_system", equations=[{"coefficients": {"A": "1", "B": "1"}, "rhs": "1"},
                                       {"coefficients": {"A": "2", "B": "3"}, "rhs": "4"}]),
    _step("constants", values={"A": "-1", "B": "2"}),
    _step("final_formula", expression=[_term("2", "3"), _term("-1", "2")]),
]}

_NONHOMOGENEOUS: dict[str, Any] = {"method": "LINEAR_NON_HOMOGENEOUS", "steps": [
    _step("classification", order=1),
    _step("characteristic_equation", coefficients=["2"]),
    _step("roots", roots=[{"value": "2", "multiplicity": 1}]),
    _step("homogeneous_solution", terms=[{"root": "2", "constants": ["A"]}]),
    _step("particular_solution", expression=[_term("-1", "1")]),
    _step("initial_system", equations=[{"coefficients": {"A": "1"}, "rhs": "1"}]),
    _step("constants", values={"A": "1"}),
    _step("final_formula", expression=[_term("1", "2"), _term("-1", "1")]),
]}

_CASES = {
    ("a(n)=5*a(n-1)-6*a(n-2)", (("0", "1"), ("1", "4"))): _HOMOGENEOUS,
    ("a(n)=2*a(n-1)+1", (("0", "0"),)): _NONHOMOGENEOUS,
}


_METHODS = {
    "LINEAR_HOMOGENEOUS": SolveMethod.CHARACTERISTIC_EQUATION,
    "LINEAR_NON_HOMOGENEOUS": SolveMethod.UNDETERMINED_COEFFICIENTS,
}


class MockSolver:
    is_mock = True

    def solve(self, request: RecurrenceRequest) -> dict[str, Any]:
        key = (request.recurrence.replace(" ", ""), tuple(sorted(request.initial_conditions.items())))
        if request.variable != "n" or key not in _CASES:
            raise UnsupportedRecurrence("Bộ giải giả chỉ có 2 bài mẫu.")
        case = _CASES[key]
        # không được trả lời giải của phương pháp này dưới tên phương pháp khác
        if request.method not in (SolveMethod.AUTO, _METHODS[case["method"]]):
            raise UnsupportedRecurrence(f"Bộ giải giả chưa hỗ trợ phương pháp {request.method.value} cho bài này.")
        return case
