import pytest
from test_explanation import build, mock_payload

from app.core.explanation import ExplanationError, SolutionStep, render_solution, render_step


def render(kind, data):
    return render_step(SolutionStep(number=1, kind=kind, data=data))


def term(coefficient, power, base):
    return {"coefficient": coefficient, "power": power, "base": base}


def test_full_mock_solution():
    assert render_solution(build(mock_payload())) == (
        ("k = 2",),
        ("r^{2} - 5 r + 6 = 0",),
        (r"r_{1} = 2 \quad (m_{1} = 1)", r"r_{2} = 3 \quad (m_{2} = 1)"),
        (r"a_n^{(h)} = A \cdot 2^{n} + B \cdot 3^{n}",),
        ("A + B = 1", "2 A + 3 B = 4"),
        ("A = -1", "B = 2"),
        (r"a_n = 2 \cdot 3^{n} - 2^{n}",),
    )


def test_repeated_negative_root():
    data = {"terms": [{"root": "-2", "constants": ["A1", "A2", "A3"]}]}
    assert render("homogeneous_solution", data) == (
        r"a_n^{(h)} = \left(A_{1} + A_{2} n + A_{3} n^{2}\right) \cdot \left(-2\right)^{n}",)


@pytest.mark.parametrize("terms,expected", [
    ([term("-1/2", 1, "1")], r"a_n = -\frac{1}{2} n"),
    ([term("3", 0, "1")], "a_n = 3"),
    ([term("1", 2, "1/3")], r"a_n = n^{2} \cdot \left(\frac{1}{3}\right)^{n}"),
    ([term("0", 0, "2")], "a_n = 0"),
    ([], "a_n = 0"),
])
def test_expression_edge_cases(terms, expected):
    assert render("final_formula", {"expression": terms}) == (expected,)


def test_characteristic_skips_zero_coefficient():
    assert render("characteristic_equation", {"coefficients": ["0", "4"]}) == ("r^{2} - 4 = 0",)


@pytest.mark.parametrize("kind,data,code", [
    ("constants", {"values": {r"\href{x}": "1"}}, "INVALID_VALUE"),
    ("constants", {"values": {"A": "1/0"}}, "INVALID_VALUE"),
    ("constants", {"values": {"A": "1.5"}}, "INVALID_VALUE"),
    ("final_formula", {"expression": "2^n"}, "INVALID_VALUE"),
    ("final_formula", {"expression": [term("1", 0, "0")]}, "INVALID_VALUE"),
])
def test_invalid_data(kind, data, code):
    with pytest.raises(ExplanationError) as info:
        render(kind, data)
    assert info.value.code == code
