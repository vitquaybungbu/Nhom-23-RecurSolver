"""CP08: tach nhan tu bac hai va giai he lien hop tren Q."""
import random
from fractions import Fraction

import pytest

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.quadratic import Quadratic as Q
from app.core.algebra.rational import Rational as R
from app.core.classifier.classifier import classify_source
from app.core.solvers import quadratic_roots
from app.core.solvers.linear import solve_linear, sum_exact
from app.core.solvers.quadratic_roots import exact_roots


def recurrence(p, forcing=""):
    return "a(n)=" + "+".join(f"({-p[p.degree-i]})*a(n-{i})"
                             for i in range(1, p.degree+1)) + forcing


def at(p, r):
    value = Q(0)
    for c in reversed(p.coeffs):
        value = value*r+c
    return value


@pytest.mark.parametrize("factors", [
    [(P([-2,0,1]),1),(P([1,0,1]),1)],
    [(P([-2,0,1]),1),(P([-8,0,1]),1)],
    [(P([R(-1,2),R(1,3),1]),1),(P([R(3,4),0,1]),1)],
    [(P([-2,0,1]),2),(P([1,0,1]),2),(P([-3,1]),1)],
    [(P([-2,0,1]),1),(P([1,0,1]),1),(P([-3,0,1]),1)],
])
def test_split_quadratic_factors(factors):
    p = P([1])
    expected = {}
    for f,m in factors:
        p *= f**m
        roots, unresolved = exact_roots(f)
        assert not unresolved
        expected.update({r:m for r,_ in roots})
    roots, unresolved = exact_roots(p)
    assert not unresolved and dict(roots) == expected
    assert sum(m for _,m in roots) == p.degree
    assert all(at(p,r).is_zero() for r,_ in roots)


def test_partial_factorization_keeps_irreducible_remainder():
    cubic = P([-1,-1,0,1])
    roots, unresolved = exact_roots(P([-2,0,1])*cubic)
    assert dict(roots) == {Q(0,1,2):1,Q(0,-1,2):1}
    assert unresolved == [(cubic,1)]
    roots, unresolved = exact_roots(P([1,1,0,0,1]))
    assert not roots and len(unresolved) == 1


def test_factor_budget_no_false_roots(monkeypatch):
    p = P([-2,0,1])*P([1,0,1])
    monkeypatch.setattr(quadratic_roots, "MAX_FACTOR_CANDIDATES", 0)
    roots, unresolved = exact_roots(p)
    assert not roots and unresolved == [(p,1)]


def test_random_products():
    rng = random.Random(72)
    for _ in range(30):
        # Negative discriminant; two distinct monic irreducible quadratic factors.
        factors = [P([q*q+d,-2*q,1]) for q,d in
                   [(rng.randint(-3,3),2),(rng.randint(-3,3),3)]]
        p = factors[0]*factors[1]
        roots, unresolved = exact_roots(p)
        assert not unresolved and len(roots) == 4
        assert all(at(p,r).is_zero() and m==1 for r,m in roots)


@pytest.mark.parametrize("p,forcing,fn,start", [
    (P([-2,0,1])*P([1,0,1]), "", lambda n:0, 0),
    (P([-2,0,1])*P([1,0,1])**2, "+n^2", lambda n:n*n, 2),
    (P([-2,0,1])*P([1,0,1])*P([-3,0,1]), "", lambda n:0, 1),
    (P([-2,0,1])*P([1,0,1])*P([-1,1])**2, "+n", lambda n:n, 3),
    (P([R(-1,2),R(1,3),1])*P([R(3,4),0,1]), "+(1/2)^n", lambda n:Fraction(1,2)**n, 4),
])
def test_multifield_closed_form(p, forcing, fn, start):
    initial = [Fraction(i+1,i+2) for i in range(p.degree)]
    source = recurrence(p,forcing)+","+",".join(f"a({start+i})={v}" for i,v in enumerate(initial))
    s = solve_linear(classify_source(source))
    assert s.status == "success" and s.verified
    assert len({r.d for r,_ in s.roots if not r.is_rational()}) >= 2
    for r, m in s.roots:
        if not r.is_rational() and r in s.terms:
            assert s.terms[r.conjugate()].coeffs == tuple(c.conjugate() for c in s.terms[r].coeffs)
    coeffs = [Fraction(-p[p.degree-i].num,p[p.degree-i].den) for i in range(1,p.degree+1)]
    expected = initial[:]
    for n in range(start+p.degree,start+p.degree+25):
        expected.append(sum(c*expected[-i] for i,c in enumerate(coeffs,1))+fn(n))
    for n,v in enumerate(expected,start):
        got = s.value(n)
        assert isinstance(got,R) and Fraction(got.num,got.den) == v


def test_sum_exact_cancels_only_equal_radicals():
    x, y = Q(1,2,2), Q(2,3,-1)
    assert sum_exact([x,y,x.conjugate(),y.conjugate()]) == 6
    assert sum_exact([x,y,x.conjugate()]) == Q(4,3,-1)
    with pytest.raises(ValueError):
        sum_exact([x,y])
