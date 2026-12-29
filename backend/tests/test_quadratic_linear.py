"""CP03: nghiem tuyen tinh thuan nhat trong mot truong bac hai."""
import random

import pytest

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.quadratic import Quadratic as Q
from app.core.algebra.rational import Rational as R
from app.core.classifier.classifier import classify_source
from app.core.solvers.linear import evaluate, format_terms, solve_linear


def solve(source):
    return solve_linear(classify_source(source))


def check_terms(solution, coefficients, initial, start=0, count=25):
    assert solution.status == "success" and solution.uses_quadratic
    assert solution.verified and solution.start == start
    expected = list(initial)
    for _ in range(count):
        expected.append(sum((c * expected[-i] for i, c in enumerate(coefficients, 1)), R(0)))
    for n, value in enumerate(expected, start):
        result = solution.value(n)
        assert isinstance(result, R)
        assert result == value and evaluate(solution.terms, n) == value


def test_fibonacci_closed_form():
    s = solve("a(n)=a(n-1)+a(n-2), a(0)=0, a(1)=1")
    phi, psi = Q(R(1, 2), R(1, 2), 5), Q(R(1, 2), R(-1, 2), 5)
    assert s.terms[phi].coeffs == (Q(0, R(1, 5), 5),)
    assert s.terms[psi].coeffs == (Q(0, R(-1, 5), 5),)
    assert "sqrt(5)" in format_terms(s.terms)
    check_terms(s, [R(1), R(1)], [R(0), R(1)])


def test_complex_roots():
    s = solve("a(n)=-a(n-2), a(0)=1, a(1)=2")
    assert {r for r, _ in s.roots} == {Q(0, 1, -1), Q(0, -1, -1)}
    check_terms(s, [R(0), R(-1)], [R(1), R(2)])


@pytest.mark.parametrize("radicand", [2, -1])
def test_repeated_roots(radicand):
    # (r^2 - d)^2
    s = solve(f"a(n)={2*radicand}*a(n-2)-{radicand**2}*a(n-4), "
              "a(0)=1, a(1)=2, a(2)=3, a(3)=4")
    assert sorted(m for _, m in s.roots) == [2, 2]
    assert all(len(p.coeffs) == 2 for p in s.terms.values())
    check_terms(s, [R(0), R(2*radicand), R(0), R(-radicand**2)], list(map(R, [1, 2, 3, 4])))


def test_mixed_rational_and_quadratic_roots():
    # (r - 3)(r^2 - r - 1)
    s = solve("a(n)=4*a(n-1)-2*a(n-2)-3*a(n-3), a(0)=1, a(1)=2, a(2)=4")
    assert any(r == 3 for r, _ in s.roots)
    check_terms(s, list(map(R, [4, -2, -3])), list(map(R, [1, 2, 4])))


def test_fractional_coefficients_and_shift():
    s = solve("a(n)=(1/2)*a(n-1)+(1/3)*a(n-2), a(3)=1/5, a(4)=2/7")
    check_terms(s, [R(1, 2), R(1, 3)], [R(1, 5), R(2, 7)], start=3)
    with pytest.raises(ValueError):
        s.value(2)


def test_zero_sequence_and_free_basis():
    s = solve("a(n)=a(n-1)+a(n-2), a(0)=0, a(1)=0")
    assert s.terms == {} and s.uses_quadratic
    check_terms(s, [R(1), R(1)], [R(0), R(0)])
    general = solve("a(n)=a(n-1)+a(n-2)")
    assert general.status == "success" and general.uses_quadratic
    assert general.start is None and general.verified is None
    assert len(general.free_basis) == 2


def test_multiple_fields_and_unsupported_scope():
    # (r²-2)*(r²+1)^2: tach duoc nghiem nhung khac truong.
    p = P([-2, 0, 1]) * P([1, 0, 1])**2
    source = "a(n)=" + "+".join(f"({-p[p.degree-i]})*a(n-{i})" for i in range(1, p.degree+1))
    s = solve(source)
    assert s.status == "success" and len(s.free_basis) == 6
    assert solve("a(n)=a(n-2)+a(n-3), a(0)=0, a(1)=1, a(2)=1").status == "unsupported"


def test_random_quadratic_recurrences():
    rng = random.Random(43)
    for _ in range(24):
        # r^2 + b*r + c; discriminate non-square or negative.
        d = rng.choice([-7, -3, -1, 2, 3, 5, 7])
        b = rng.randint(-3, 3)
        # (r-b)^2 - d, never has a zero root.
        coefficients = [R(2*b), R(d-b*b)]
        initial = [R(rng.randint(-5, 5), rng.randint(1, 4)) for _ in range(2)]
        start = rng.randint(0, 3)
        s = solve(f"a(n)=({coefficients[0]})*a(n-1)+({coefficients[1]})*a(n-2), "
                  f"a({start})={initial[0]}, a({start+1})={initial[1]}")
        check_terms(s, coefficients, initial, start)
