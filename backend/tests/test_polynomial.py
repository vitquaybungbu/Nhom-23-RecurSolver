import copy
import pickle
import random

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.rational import Rational as R


def rand_poly(rng):
    return P(R(rng.randint(-9, 9), rng.randint(1, 6)) for _ in range(rng.randint(0, 6)))


def raises(exc, f):
    try:
        f()
    except exc:
        return True
    return False


def test_normalize():
    assert P([1, 2, 0, 0]).coeffs == (R(1), R(2))
    assert P([0, 0]).is_zero() and P().degree == -1
    assert P()[5] == 0 and P().leading() == 0


def test_basic():
    assert P([-2, 1]) * P([-3, 1]) == P([6, -5, 1])
    assert str(P([6, -5, 1])) == "x^2 - 5*x + 6"
    assert str(P([R(-1, 2), 0, -1])) == "-x^2 - 1/2"
    assert P([6, -5, 1])(2) == 0 and P([6, -5, 1])(R(1, 2)) == R(15, 4)
    assert P([1, 1]) ** 3 == P([1, 3, 3, 1]) and P() ** 0 == 1
    assert P([6, -5, 1]).derivative() == P([-5, 2])
    assert P([2, 4]).monic() == P([R(1, 2), 1])
    assert 1 - P.x() == P([1, -1])


def test_errors():
    assert raises(TypeError, lambda: P([0.5]))
    assert raises(TypeError, lambda: P([True]))
    assert raises(ValueError, lambda: P([1]) ** -1)
    assert raises(IndexError, lambda: P([1])[-1])
    assert raises(TypeError, lambda: list(P([1])))
    assert raises(AttributeError, lambda: setattr(P(), "coeffs", ()))


def test_hash_copy():
    assert P([3]) == 3 and hash(P([3])) == hash(3) and hash(P()) == hash(0)
    p = P([R(1, 2), 3])
    for q in (copy.copy(p), copy.deepcopy(p), pickle.loads(pickle.dumps(p))):
        assert q == p and hash(q) == hash(p)


def test_properties_random():
    rng = random.Random(2026)
    for _ in range(500):
        a, b, c = rand_poly(rng), rand_poly(rng), rand_poly(rng)
        v = R(rng.randint(-5, 5), rng.randint(1, 4))
        assert a + b == b + a and a * b == b * a
        assert (a * b) * c == a * (b * c)
        assert a * (b + c) == a * b + a * c
        assert (a - a).is_zero()
        assert (a * b)(v) == a(v) * b(v) and (a + b)(v) == a(v) + b(v)
        assert (a * b).derivative() == a.derivative() * b + a * b.derivative()
        if not (a.is_zero() or b.is_zero()):
            assert (a * b).degree == a.degree + b.degree


def test_vs_sympy():
    import sympy
    x = sympy.symbols("x")

    def sp(p):
        return sum((sympy.Rational(c.num, c.den) * x**i for i, c in enumerate(p.coeffs)), sympy.S(0))

    rng = random.Random(7)
    for _ in range(100):
        a, b = rand_poly(rng), rand_poly(rng)
        assert sympy.expand(sp(a) * sp(b) - sp(a * b)) == 0
        assert sympy.expand(sp(a) + sp(b) - sp(a + b)) == 0
        assert sympy.expand(sympy.diff(sp(a), x) - sp(a.derivative())) == 0
