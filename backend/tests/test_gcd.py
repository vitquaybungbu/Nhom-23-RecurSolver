import random

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.polynomial_gcd import poly_gcd
from app.core.algebra.rational import Rational as R


def rand_poly(rng, max_len=6):
    return P(R(rng.randint(-9, 9), rng.randint(1, 6)) for _ in range(rng.randint(0, max_len)))


def test_examples():
    a = P([-1, 1]) ** 2 * P([-2, 1])          # (x-1)^2 (x-2)
    b = P([-1, 1]) * P([-3, 1])               # (x-1)(x-3)
    assert poly_gcd(a, b) == P([-1, 1])
    assert poly_gcd(a, a.derivative()) == P([-1, 1])
    assert poly_gcd(P([1, 0, 1]), P([1, 1])) == 1
    assert poly_gcd(P(), P()) == P()
    assert poly_gcd(P([2, 4]), P()) == P([R(1, 2), 1])
    assert poly_gcd(P(), P([2, 4])) == P([R(1, 2), 1])
    assert poly_gcd(P([5]), P([7])) == 1


def test_type_error():
    for bad in ((P([1]), 1), (1, P([1]))):
        try:
            poly_gcd(*bad)
        except TypeError:
            continue
        raise AssertionError("phai nem TypeError")


def test_properties_random():
    rng = random.Random(44)
    for _ in range(1000):
        a, b, c = rand_poly(rng), rand_poly(rng), rand_poly(rng, 4)
        g = poly_gcd(a, b)
        assert g == poly_gcd(b, a)
        if g.is_zero():
            assert a.is_zero() and b.is_zero()
        else:
            assert g.leading() == 1 and (a % g).is_zero() and (b % g).is_zero()
        assert poly_gcd(a * c, b * c) == c.monic() * g


def test_vs_sympy():
    import sympy
    x = sympy.symbols("x")

    def sp(p):
        cs = [sympy.Rational(c.num, c.den) for c in reversed(p.coeffs)] or [0]
        return sympy.Poly(cs, x, domain="QQ")

    rng = random.Random(45)
    for _ in range(300):
        c = rand_poly(rng, 4)
        a, b = rand_poly(rng) * c, rand_poly(rng) * c
        assert sympy.gcd(sp(a), sp(b)) == sp(poly_gcd(a, b))
