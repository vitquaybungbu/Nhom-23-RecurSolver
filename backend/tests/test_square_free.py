import random

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.polynomial_gcd import poly_gcd
from app.core.algebra.rational import Rational as R
from app.core.algebra.square_free import square_free


def rand_poly(rng, max_len=4):
    return P(R(rng.randint(-5, 5), rng.randint(1, 4)) for _ in range(rng.randint(1, max_len)))


def rand_input(rng):
    """Tich cac luy thua => chac chan co nhieu nghiem boi."""
    p = P([R(rng.choice([-3, -1, 1, 2, 5]), rng.randint(1, 3))])
    for _ in range(rng.randint(0, 3)):
        q = rand_poly(rng)
        if not q.is_zero():
            p = p * q ** rng.randint(1, 4)
    return p


def test_examples():
    x1, x2 = P([-1, 1]), P([-2, 1])
    assert square_free(2 * x1 * x2 ** 3) == (2, [(x1, 1), (x2, 3)])
    assert square_free(x1 ** 4) == (1, [(x1, 4)])
    assert square_free(x1 * x2) == (1, [(x1 * x2, 1)])
    assert square_free(P.x() ** 2) == (1, [(P.x(), 2)])
    assert square_free(P([1, 0, 1]) ** 2) == (1, [(P([1, 0, 1]), 2)])
    assert square_free(P([R(-3, 2)])) == (R(-3, 2), [])
    # chi(r) = r^2 - 4r + 4: nghiem 2 boi 2
    assert square_free(P([4, -4, 1])) == (1, [(x2, 2)])


def test_errors():
    for bad, err in ((P(), ValueError), (1, TypeError)):
        try:
            square_free(bad)
        except err:
            continue
        raise AssertionError(f"phai nem {err.__name__}")


def test_properties_random():
    rng = random.Random(46)
    for _ in range(500):
        p = rand_input(rng)
        lead, factors = square_free(p)
        prod = P([lead])
        for f, i in factors:
            assert f.degree > 0 and f.leading() == 1
            assert poly_gcd(f, f.derivative()) == 1
            prod = prod * f ** i
        assert prod == p
        mults = [i for _, i in factors]
        assert mults == sorted(set(mults))
        for k, (f, _) in enumerate(factors):
            for g, _ in factors[k + 1:]:
                assert poly_gcd(f, g) == 1


def test_vs_sympy():
    import sympy
    x = sympy.symbols("x")

    def sp(p):
        cs = [sympy.Rational(c.num, c.den) for c in reversed(p.coeffs)]
        return sympy.Poly(cs, x, domain="QQ")

    rng = random.Random(47)
    for _ in range(300):
        p = rand_input(rng)
        lead, factors = square_free(p)
        s_lead, s_factors = sympy.sqf_list(sp(p))
        assert s_lead == sympy.Rational(lead.num, lead.den)
        assert {i: f.monic() for f, i in s_factors if f.degree() > 0} == {i: sp(f) for f, i in factors}
