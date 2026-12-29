from fractions import Fraction

from app.core.classifier.classifier import classify_source as classify
from app.core.solvers.linear import solve_linear


def solve(source: str):
    return solve_linear(classify(source))


def test_repeated_root_and_initial_conditions():
    result = solve("a(n)=2a(n-1)-a(n-2), a(0)=1, a(1)=3")
    assert result.status == "success"
    assert result.verified is True
    assert [result.value(n) for n in range(8)] == [1, 3, 5, 7, 9, 11, 13, 15]


def test_resonant_polynomial_forcing():
    # Characteristic root 1 has multiplicity 2; forcing n*1^n is resonant.
    result = solve("a(n)=2a(n-1)-a(n-2)+n*1^n, a(0)=0, a(1)=0")
    assert result.status == "success"
    assert result.verified is True
    values = [result.value(n) for n in range(8)]
    direct = [0, 0]
    for n in range(2, 8):
        direct.append(2 * direct[-1] - direct[-2] + n)
    assert values == direct


def test_negative_characteristic_root():
    result = solve("a(n)=-2a(n-1), a(0)=1")
    assert result.status == "success"
    assert result.verified is True
    assert [result.value(n) for n in range(7)] == [(-2) ** n for n in range(7)]


def test_rational_coefficients_with_rational_roots():
    result = solve("a(n)=5/6*a(n-1)-1/6*a(n-2), a(0)=1, a(1)=2")
    assert result.status == "success"
    assert result.verified is True
    direct = [1, 2]
    for _ in range(2, 8):
        direct.append(direct[-1] * Fraction(5, 6) - direct[-2] * Fraction(1, 6))
    assert [(result.value(n).num, result.value(n).den) for n in range(8)] == [
        (x.numerator, x.denominator) for x in direct
    ]


def test_multiple_exponential_polynomial_forcing_terms():
    result = solve(
        "a(n)=3a(n-1)-2a(n-2)+(n+1)*2^n+3*3^n, "
        "a(0)=1, a(1)=2"
    )
    assert result.status == "success"
    assert result.verified is True
    seq = [1, 2]
    for n in range(2, 20):
        seq.append(3 * seq[-1] - 2 * seq[-2] + (n + 1) * 2**n + 3 * 3**n)
    assert [result.value(n) for n in range(20)] == seq


def test_no_initial_conditions_returns_free_basis():
    result = solve("a(n)=4a(n-1)-4a(n-2)")
    assert result.status == "success"
    assert result.free_basis == ((0, 2), (1, 2))
    assert result.start is None
