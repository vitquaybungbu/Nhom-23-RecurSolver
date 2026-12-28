import pytest

from app.core.explanation import ExplanationError, explain_solution
from app.services.explanation import _ascii_formula, to_solution_result
from app.services.mock_solver import _HOMOGENEOUS, _NONHOMOGENEOUS
from test_explanation import build, mock_payload


def test_mock_solution_has_text_and_latex_for_every_step():
    steps = explain_solution(build(mock_payload()))
    assert [s.number for s in steps] == list(range(1, 8))
    assert all(s.title and s.explanation and s.latex for s in steps)
    assert "thuần nhất, cấp 2" in steps[0].explanation
    assert "nghiệm đơn" in steps[2].explanation


def test_repeated_root_wording():
    payload = mock_payload()
    payload[2]["data"]["roots"] = [{"value": "2", "multiplicity": 2}]
    payload[3]["data"]["terms"] = [{"root": "2", "constants": ["A", "B"]}]
    steps = explain_solution(build(payload))
    assert "nghiệm bội" in steps[2].explanation
    assert "bội m" in steps[3].explanation


def test_nonhomogeneous_wording():
    payload = mock_payload() + [{"kind": "particular_solution", "data": {
        "expression": [{"coefficient": "1", "power": 0, "base": "1"}]}}]
    steps = explain_solution(build(payload, "LINEAR_NON_HOMOGENEOUS"))
    assert len(steps) == 8
    assert "không thuần nhất" in steps[0].explanation
    assert "a_n^(p)" in steps[5].explanation


def test_bad_data_raises_explanation_error():
    payload = mock_payload()
    payload[6]["data"]["expression"] = "2^n"
    with pytest.raises(ExplanationError):
        explain_solution(build(payload))


@pytest.mark.parametrize("case,formula,method", [
    (_HOMOGENEOUS, "a(n) = 2*3^n - 2^n", "CHARACTERISTIC_EQUATION"),
    (_NONHOMOGENEOUS, "a(n) = 2^n - 1", "UNDETERMINED_COEFFICIENTS"),
])
def test_solution_result_from_mock(case, formula, method):
    result = to_solution_result(case)
    assert (result.formula, result.method.value) == (formula, method)
    assert [s.index for s in result.steps] == list(range(1, len(case["steps"]) + 1))
    assert result.steps[-1].kind.value == "RESULT"
    assert result.formula_latex == result.steps[-1].latex
    assert result.steps[0].meta["conditions"]
    assert result.verification.numeric.status.value == "not_verified"


@pytest.mark.parametrize("passed,checked,status", [
    (True, 100, "passed"), (True, 99, "not_verified"), (False, 5, "failed"),
])
def test_solution_result_verification(passed, checked, status):
    raw = {**_HOMOGENEOUS, "verification": {
        "numeric": {"passed": passed, "terms_checked": checked},
        "lean": {"compiled": True, "has_sorry": False},
    }}
    result = to_solution_result(raw)
    assert result.verification.numeric.status.value == status
    assert not result.verification.lean_verified  # không tin Lean do bộ giải khai


def test_ascii_formula_brackets_and_signs():
    terms = [{"coefficient": "-1/2", "power": 1, "base": "-3"}, {"coefficient": "4", "power": 2, "base": "1"},
             {"coefficient": "0", "power": 0, "base": "2"}, {"coefficient": "-1", "power": 0, "base": "1"}]
    assert _ascii_formula(terms, "n") == "a(n) = -(1/2)*n*(-3)^n + 4*n^2 - 1"
    assert _ascii_formula([], "n") == "a(n) = 0"


def test_solution_result_rejects_bad_output():
    with pytest.raises(ExplanationError):
        to_solution_result({"method": "LINEAR_HOMOGENEOUS", "steps": []})
