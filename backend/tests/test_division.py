import random

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.rational import Rational as R


def rand_poly(rng, max_len=8):
    return P(R(rng.randint(-9, 9), rng.randint(1, 6)) for _ in range(rng.randint(0, max_len)))


def raises(exc, f):
    try:
        f()
    except exc:
        return True
    return False


def test_examples():
    a, b = P([6, -5, 1]), P([-2, 1])
    assert divmod(a, b) == (P([-3, 1]), P())
    assert divmod(P([1, 0, 1]), P([1, 1])) == (P([-1, 1]), P([2]))
    assert divmod(b, a) == (P(), b)
    assert divmod(a, 2) == (P([3, R(-5, 2), R(1, 2)]), P())
    assert divmod(1, b) == (P(), P([1])) and 1 % b == 1 and 1 // b == 0
    assert a.exact_div(b) == P([-3, 1])


def test_errors():
    assert raises(ZeroDivisionError, lambda: P([1]) // P())
    assert raises(ZeroDivisionError, lambda: P() % 0)
    assert raises(ValueError, lambda: P([1, 0, 1]).exact_div(P([1, 1])))
    assert raises(TypeError, lambda: P([1]) % 0.5)


def test_identity_random():
    rng = random.Random(33)
    for _ in range(2000):
        a, b = rand_poly(rng), rand_poly(rng, 5)
        if b.is_zero():
            continue
        q, r = divmod(a, b)
        assert q * b + r == a and r.degree < b.degree
        assert (a * b).exact_div(b) == a


def test_vs_sympy():
    import sympy
    x = sympy.symbols("x")

    def sp(p):
        cs = [sympy.Rational(c.num, c.den) for c in reversed(p.coeffs)] or [0]
        return sympy.Poly(cs, x, domain="QQ")

    rng = random.Random(34)
    for _ in range(300):
        a, b = rand_poly(rng), rand_poly(rng, 5)
        if b.is_zero():
            continue
        q, r = divmod(a, b)
        assert sympy.div(sp(a), sp(b)) == (sp(q), sp(r))
