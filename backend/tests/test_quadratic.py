import random

import pytest
import sympy
from hypothesis import given
from hypothesis import strategies as st

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.quadratic import Quadratic as Q
from app.core.algebra.quadratic import RadicandTooLarge, sqrt_rational
from app.core.algebra.rational import Rational as R
from app.core.solvers.quadratic_roots import exact_roots

rationals = st.builds(R, st.integers(-50, 50), st.integers(1, 9))
numbers = st.builds(lambda a, b: Q(a, b, 5), rationals, rationals)


@given(numbers, numbers, numbers)
def test_field_laws(x, y, z):
    assert x + y == y + x and x * y == y * x
    assert (x * y) * z == x * (y * z)
    assert x * (y + z) == x * y + x * z
    if not x.is_zero():
        assert x * x.inverse() == 1
        assert x ** -2 * x * x == 1


def test_sqrt():
    assert sqrt_rational(R(12)) == Q(0, 2, 3)
    assert sqrt_rational(R(9, 4)) == R(3, 2)
    assert sqrt_rational(R(-1)) ** 2 == -1
    assert sqrt_rational(R(5, 2)) ** 2 == R(5, 2)
    with pytest.raises(RadicandTooLarge):
        sqrt_rational(R(10**13))
    with pytest.raises(ValueError):
        Q(0, 1, 2) + Q(0, 1, 3)


def evaluate(p, x):
    total = Q(0)
    for c in reversed(p.coeffs):
        total = total * x + c
    return total


def test_fibonacci_roots():
    roots, unresolved = exact_roots(P([-1, -1, 1]))
    half = R(1, 2)
    assert not unresolved
    assert {r for r, _ in roots} == {Q(half, half, 5), Q(half, -half, 5)}


def test_repeated_irrational_and_complex():
    roots, _ = exact_roots(P([-2, 0, 1]) ** 2 * P([-3, 1]))
    assert sorted(m for _, m in roots) == [1, 2, 2]
    roots, _ = exact_roots(P([1, 0, 1]))
    assert {r for r, _ in roots} == {Q(0, 1, -1), Q(0, -1, -1)}


def test_unresolved_is_reported():
    roots, unresolved = exact_roots(P([-1, -1, 0, 1]))  # x^3 - x - 1
    assert roots == [] and unresolved == [(P([-1, -1, 0, 1]), 1)]


def test_random_against_sympy():
    rng = random.Random(31)
    x = sympy.Symbol("x")
    for _ in range(300):
        p = P([rng.randint(-9, 9), rng.randint(-9, 9), 1])
        if rng.random() < 0.5:
            p = p * P([-rng.randint(-4, 4), 1])
        roots, unresolved = exact_roots(p)
        assert not unresolved and sum(m for _, m in roots) == p.degree
        assert all(evaluate(p, r).is_zero() for r, _ in roots)
        expr = sum(sympy.Rational(c.num, c.den) * x**i for i, c in enumerate(p.coeffs))
        expected = sympy.roots(sympy.Poly(expr, x))
        got = {sympy.Rational(r.a.num, r.a.den)
               + sympy.Rational(r.b.num, r.b.den) * sympy.sqrt(r.d): m for r, m in roots}
        assert len(got) == len(expected)
        for value, m in expected.items():
            assert any(m == n and sympy.simplify(value - g) == 0 for g, n in got.items())


def test_constructor_normalizes_radicals():
    real = Q(0, 1, 8)
    assert real == Q(0, 2, 2)
    assert hash(real) == hash(Q(0, 2, 2))
    assert {real: "ok"}[Q(0, 2, 2)] == "ok"
    assert real + Q(0, 1, 2) == Q(0, 3, 2)
    assert real * Q(0, 1, 2) == 4
    assert Q(1, R(-1, 2), 12) == Q(1, -1, 3)
    assert str(real) == "2*sqrt(2)"
    assert real.to_latex() == r"2 \sqrt{2}"


def test_constructor_normalizes_complex_radicals():
    z = Q(1, 1, -12)
    assert z == Q(1, 2, -3)
    assert z * z.conjugate() == 13
    assert z * z.inverse() == 1
    assert Q(0, 1, -16) ** 2 == -16
    assert Q(0, 1, -1) + Q(0, 1, -4) == Q(0, 3, -1)


def test_constructor_collapses_rational_cases():
    for z, value in [
        (Q(3, 2, 0), R(3)),
        (Q(3, 2, 1), R(5)),
        (Q(3, 2, 9), R(9)),
        (Q(2, -1, 4), R(0)),
        (Q(3, 0, 99), R(3)),
    ]:
        assert z.is_rational() and z.d == 1 and z.b.is_zero()
        assert z == value and value == z and hash(z) == hash(value)
    assert Q(2, -1, 4).is_zero()
    with pytest.raises(ZeroDivisionError):
        Q(2, -1, 4).inverse()
    assert sqrt_rational(R(0)) == 0


def test_constructor_rejects_invalid_radicands():
    with pytest.raises(TypeError):
        Q(0, 1, 2.5)
    with pytest.raises(RadicandTooLarge):
        Q(0, 1, 10**13)


@given(rationals, rationals, st.integers(1, 100),
       st.sampled_from([-7, -3, -2, -1, 2, 3, 5, 7]))
def test_square_factor_normalization(a, b, k, d):
    x, y = Q(a, b, k*k*d), Q(a, b*k, d)
    assert x == y and hash(x) == hash(y)
    assert x.d == (1 if b.is_zero() else d)
    assert x - y == 0
