"""CP07: he so bat dinh voi nghiem dac trung huu ti, vo ti va phuc."""
from fractions import Fraction

import pytest

from app.core.algebra.rational import Rational as R
from app.core.classifier.classifier import classify_source
from app.core.solvers.linear import evaluate, solve_linear


@pytest.mark.parametrize("source,coefficients,forcing,start,initial", [
    ("a(n)=a(n-1)+a(n-2)+1", [1, 1], lambda n: 1, 0, [0, 1]),
    ("a(n)=a(n-1)+a(n-2)+n^2-2*n+3", [1, 1],
     lambda n: n*n-2*n+3, 0, [2, 3]),
    ("a(n)=-a(n-2)+3^n", [0, -1], lambda n: 3**n, 0, [1, 2]),
    ("a(n)=-a(n-2)+n*(1/2)^n+(-2)^n-1", [0, -1],
     lambda n: n*Fraction(1, 2)**n+(-2)**n-1, 3, [Fraction(1, 3), Fraction(2, 5)]),
    # (r-2)(r^2-r-1): cong huong don voi 2^n.
    ("a(n)=3*a(n-1)-a(n-2)-2*a(n-3)+2^n", [3, -1, -2],
     lambda n: 2**n, 0, [1, 2, 3]),
    # (r-1)^2(r^2+1)^2: cong huong boi hai, nghiem phuc boi hai.
    ("a(n)=2*a(n-1)-3*a(n-2)+4*a(n-3)-3*a(n-4)+2*a(n-5)-a(n-6)+n^2",
     [2, -3, 4, -3, 2, -1], lambda n: n*n, 0, [1, 0, 2, 3, 4, 5]),
])
def test_exact_nonhomogeneous(source, coefficients, forcing, start, initial):
    given = ",".join(f"a({start+i})={value}" for i, value in enumerate(initial))
    solution = solve_linear(classify_source(source + "," + given))
    assert solution.status == "success" and solution.uses_quadratic
    assert solution.verified and solution.start == start
    # Kiem tra doc lap bang Fraction, khong dung forcing cua classifier hay verify cua solver.
    values = list(map(Fraction, initial))
    for n in range(start+len(values), start+len(values)+30):
        values.append(sum(c*values[-i] for i, c in enumerate(coefficients, 1))+forcing(n))
    for n, want in enumerate(values, start):
        result = solution.value(n)
        assert isinstance(result, R)
        assert Fraction(result.num, result.den) == want


def test_general_solution_and_double_resonance():
    c = classify_source("a(n)=2*a(n-1)-3*a(n-2)+4*a(n-3)-3*a(n-4)+2*a(n-5)-a(n-6)+n^2")
    s = solve_linear(c)
    assert s.status == "success" and s.start is None and s.verified is None
    assert len(s.free_basis) == 6
    assert s.terms[R(1)].degree == 4
    assert s.terms[R(1)][0] == s.terms[R(1)][1] == R(0)
    for n in range(6, 16):
        assert evaluate(s.terms, n) - sum(
            h*evaluate(s.terms, n-i) for i, h in enumerate(c.coefficients, 1)
        ) == n*n


def test_zero_homogeneous_component():
    # a(n)=-1 la nghiem rieng cua a(n)=a(n-1)+a(n-2)+1.
    s = solve_linear(classify_source("a(n)=a(n-1)+a(n-2)+1,a(0)=-1,a(1)=-1"))
    assert s.status == "success" and s.verified
    assert len(s.terms) == 1 and s.value(10) == -1


def test_unsupported_nonhomogeneous_keeps_diagnostics():
    s = solve_linear(classify_source("a(n)=a(n-2)+a(n-3)+1,a(0)=0,a(1)=1,a(2)=1"))
    assert s.status == "unsupported" and s.real_root_intervals
    # (r^2-2)(r^2+1)^2: Yun tach duoc hai nhan tu khac boi.
    s = solve_linear(classify_source("a(n)=3*a(n-4)+2*a(n-6)+1,a(0)=0,a(1)=1,a(2)=2,a(3)=3,a(4)=4,a(5)=5"))
    assert s.status == "success" and s.verified
