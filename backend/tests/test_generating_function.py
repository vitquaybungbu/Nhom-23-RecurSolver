from app.core.algebra.rational import Rational
from app.core.parser.errors import ParseError
import pytest

from app.core.classifier.classifier import classify_source
from app.core.solvers.generating_function import solve_generating_function


def _series(result, count):
    assert result.status == "success"
    num = result.numerator.coeffs
    den = result.denominator.coeffs
    assert den[0] == 1
    values = []
    for n in range(count):
        value = num[n] if n < len(num) else 0
        for j in range(1, min(n, len(den) - 1) + 1):
            value -= den[j] * values[n - j]
        values.append(value)
    return values


def _solve(source):
    return solve_generating_function(classify_source(source))


def test_fibonacci_generating_function_matches_textbook_example():
    result = _solve("a(n)=a(n-1)+a(n-2), a(0)=0, a(1)=1")
    assert result.status == "success"
    assert result.numerator.coeffs == (0, 1)
    assert result.denominator.coeffs == (1, -1, -1)
    assert _series(result, 12) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]


def test_homogeneous_order_three_with_rational_coefficients():
    result = _solve("a(n)=1/2*a(n-1)+1/3*a(n-2)-1/4*a(n-3), a(0)=2, a(1)=1, a(2)=3")
    assert result.status == "success"
    assert result.denominator.coeffs == (Rational(1), Rational(-1, 2), Rational(-1, 3), Rational(1, 4))
    seq = [Rational(2), Rational(1), Rational(3)]
    for n in range(3, 15):
        seq.append(Rational(1, 2) * seq[-1] + Rational(1, 3) * seq[-2] - Rational(1, 4) * seq[-3])
    assert _series(result, len(seq)) == seq


def test_geometric_forcing_and_boundary_terms():
    result = _solve("a(n)=2a(n-1)+3^n, a(0)=1")
    assert result.status == "success"
    seq = [1]
    for n in range(1, 14):
        seq.append(2 * seq[-1] + 3**n)
    assert _series(result, len(seq)) == seq


def test_polynomial_forcing_uses_reduced_common_denominator():
    result = _solve("a(n)=2a(n-1)+(n+1), a(0)=1")
    assert result.status == "success"
    # D(x) = (1-2x)(1-x)^2; khong co thua so mau phat sinh do cong phan thuc.
    assert result.denominator.coeffs == (1, -4, 5, -2)
    seq = [1]
    for n in range(1, 12):
        seq.append(2 * seq[-1] + n + 1)
    assert _series(result, len(seq)) == seq


def test_multiple_exponential_polynomial_forcing_terms():
    result = _solve("a(n)=a(n-1)+(n+1)*2^n+3^n, a(0)=0")
    assert result.status == "success"
    seq = [0]
    for n in range(1, 12):
        seq.append(seq[-1] + (n + 1) * 2**n + 3**n)
    assert _series(result, len(seq)) == seq


def test_nonzero_start_generates_shifted_sequence():
    result = _solve("a(n)=2a(n-1)+3^n, a(5)=1")
    assert result.status == "success" and result.start == 5
    seq = [1]
    for n in range(6, 14):
        seq.append(2 * seq[-1] + 3**n)
    assert _series(result, len(seq)) == seq


def test_missing_or_incomplete_initial_conditions_are_unsupported():
    result = _solve("a(n)=a(n-1)+a(n-2)")
    assert result.status == "unsupported"
    with pytest.raises(ParseError):
        _solve("a(n)=a(n-1)+a(n-2), a(0)=0")


def test_divide_and_conquer_is_not_accepted():
    result = _solve("T(n)=2T(n/2)+n")
    assert result.status == "unsupported"
