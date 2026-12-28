import random

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.rational import Rational as R
from app.core.classifier.classifier import classify_source
from app.core.solvers.generating import series, solve_generating
from app.core.solvers.linear import solve_linear


def solve(source):
    return solve_generating(classify_source(source))


def test_fibonacci_has_generating_function_and_closed_form():
    s = solve("a(n)=a(n-1)+a(n-2), a(0)=0, a(1)=1")
    assert s.status == "success" and s.verified
    assert (s.numerator, s.denominator) == (P([0, 1]), P([1, -1, -1]))


def test_series():
    assert series(P([1]), P([1, -2]), 5) == [1, 2, 4, 8, 16]


def test_irrational_part_cancels():
    # (x-2)(x^2-x-1): điều kiện đầu chỉ kích hoạt nghiệm 2
    s = solve("a(n)=3*a(n-1)-a(n-2)-2*a(n-3), a(0)=1, a(1)=2, a(2)=4")
    assert s.status == "success" and s.verified
    assert s.terms == {R(2): P([1])}


def test_agrees_with_characteristic_method():
    rng = random.Random(21)
    for _ in range(600):
        roots = [rng.choice([-3, -2, -1, 1, 2, 3]) for _ in range(rng.randint(1, 4))]
        poly = [1]
        for r in roots:
            poly = [a - r * b for a, b in zip(poly + [0], [0] + poly)]
        coeffs = [-c for c in poly[1:]]
        start = rng.randint(0, 4)
        source = "a(n)=" + "+".join(f"({c})*a(n-{i})" for i, c in enumerate(coeffs, 1))
        for _ in range(rng.randint(0, 2)):  # vế phải, có thể trùng nghiệm đặc trưng
            u, v, base = rng.randint(-3, 3), rng.randint(-3, 3), rng.choice([1, 2, -2, 5])
            source += f"+(({u})*n^2+({v}))*({base})^n"
        for i in range(len(coeffs)):
            source += f", a({start + i})={rng.randint(-5, 5)}"
        c = classify_source(source)
        g, direct = solve_generating(c), solve_linear(c)
        assert g.status == "success" and g.verified, source
        assert g.terms == direct.terms, source
