"""Regression tests for exact irrational/complex characteristic roots."""
import pytest

from app.core.parser.errors import ParseError
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver


def _solve(recurrence: str, initial_conditions: dict[str, str]):
    request = RecurrenceRequest(
        recurrence=recurrence,
        variable="n",
        initial_conditions=initial_conditions,
    )
    return DispatchSolver().solve(request)


def test_irrational_roots_fibonacci_exact_formula():
    result = _solve("a(n)=a(n-1)+a(n-2)", {"0": "0", "1": "1"})
    roots = result["steps"][2]["data"]["roots"]
    assert len(roots) == 2
    assert all(root["value"]["d"] == 5 for root in roots)
    assert any(t["base"]["d"] == 5 for t in result["steps"][-1]["data"]["expression"])
    assert result["verification"]["numeric"]["passed"] is True


def test_complex_roots_exact_formula():
    result = _solve("a(n)=-a(n-2)", {"0": "0", "1": "1"})
    roots = result["steps"][2]["data"]["roots"]
    assert {(root["value"]["a"], root["value"]["b"], root["value"]["d"]) for root in roots} == {("0", "-1", -1), ("0", "1", -1)}
    formula = result["steps"][-1]["data"]["expression"]
    assert any(t["base"]["d"] == -1 for t in formula)
    assert result["verification"]["numeric"]["passed"] is True


def test_repeated_irrational_roots():
    result = _solve(
        "a(n)=4*a(n-2)-4*a(n-4)",
        {"0": "1", "1": "0", "2": "2", "3": "0"},
    )
    roots = result["steps"][2]["data"]["roots"]
    assert len(roots) == 2
    assert all(root["multiplicity"] == 2 for root in roots)
    assert result["verification"]["numeric"]["passed"] is True


def test_nonhomogeneous_resonance_with_rational_characteristic_root():
    result = _solve("a(n)=2*a(n-1)+n*2^n", {"0": "1"})
    particular = result["steps"][4]["data"]["expression"]
    assert any(term["base"] == "2" and term["power"] == 2 for term in particular)
    assert result["verification"]["numeric"]["passed"] is True


def test_irrational_roots_with_nonhomogeneous_forcing():
    result = _solve("a(n)=2*a(n-2)+n*2^n", {"0": "0", "1": "0"})
    assert result["steps"][2]["data"]["roots"][0]["value"]["d"] == 2
    assert result["steps"][-1]["data"]["expression"]
    assert result["verification"]["numeric"]["passed"] is True


def test_repeated_complex_roots():
    result = _solve(
        "a(n)=-2*a(n-2)-a(n-4)",
        {"0": "0", "1": "0", "2": "-2", "3": "0"},
    )
    roots = result["steps"][2]["data"]["roots"]
    assert {(root["value"]["a"], root["value"]["b"], root["value"]["d"]) for root in roots} == {("0", "-1", -1), ("0", "1", -1)}
    assert all(root["multiplicity"] == 2 for root in roots)
    assert any(t["power"] == 1 for t in result["steps"][-1]["data"]["expression"])
    assert result["verification"]["numeric"]["passed"] is True


def test_extra_inconsistent_initial_condition_is_rejected():
    with pytest.raises(ParseError):
        _solve("a(n)=a(n-1)+a(n-2)", {"0": "0", "1": "1", "2": "9"})
