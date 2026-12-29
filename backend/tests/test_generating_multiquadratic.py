"""CP09: ham sinh phan thuc don gian tren nhieu truong bac hai."""
from math import comb

import pytest

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.rational import Rational as R
from app.core.classifier.classifier import classify_source
from app.core.solvers.generating import series, solve_generating
from app.core.solvers.linear import evaluate, solve_linear, sum_exact


@pytest.mark.parametrize("source", [
    "a(n)=a(n-2)+2*a(n-4),a(0)=1,a(1)=2,a(2)=3,a(3)=4",
    "a(n)=3*a(n-4)+2*a(n-6)+n^2,a(3)=1,a(4)=2,a(5)=3,a(6)=4,a(7)=5,a(8)=6",
    # (r^2-2)(r^2+1)(r-1), cong huong voi n.
    "a(n)=a(n-1)+a(n-2)-a(n-3)+2*a(n-4)-2*a(n-5)+n,a(0)=1,a(1)=0,a(2)=3,a(3)=2,a(4)=4",
    "a(n)=-(1/3)*a(n-1)-(1/4)*a(n-2)-(1/4)*a(n-3)+(3/8)*a(n-4)+(-2)^n,a(2)=1/2,a(3)=2/3,a(4)=3/4,a(5)=4/5",
    "a(n)=a(n-2)+2*a(n-4)+10000^n+10001^n+10002^n+10003^n,a(0)=1,a(1)=2,a(2)=3,a(3)=4",
])
def test_multifield_generating_agrees_with_linear(source):
    c = classify_source(source)
    g, direct = solve_generating(c), solve_linear(c)
    assert g.status == direct.status == "success" and g.verified and direct.verified
    assert len({r.d for r,_,_ in g.partial if not r.is_rational()}) >= 2
    assert len(g.partial) == g.denominator.degree
    assert g.denominator[0] == 1
    assert series(g.numerator,g.denominator,len(g.values)) == list(g.values)
    for m,v in enumerate(g.values):
        assert evaluate(g.terms,g.start+m) == direct.value(g.start+m) == v
        # Kiem tra truc tiep he so phan thuc, doc lap voi buoc doi m -> n.
        assert sum_exact(a*comb(m+j-1,j-1)*r**m for r,j,a in g.partial) == v
    # So sanh he so cong thuc, bo qua cac he so 0 cuoi da thuc.
    def sparse(terms):
        return {(r,j):a for r,p in terms.items() for j,a in enumerate(p.coeffs)
                if not a.is_zero()}
    assert sparse(g.terms) == sparse(direct.terms)


@pytest.mark.parametrize("source,denominator", [
    ("a(n)=a(n-2)+2*a(n-4),a(0)=1,a(1)=0,a(2)=2,a(3)=0", P([1,0,-2])),
    ("a(n)=a(n-2)+2*a(n-4),a(0)=0,a(1)=0,a(2)=0,a(3)=0", P([1])),
    # (r-2)(r^3-r-1), phan cubic triet tieu -> con 2^n.
    ("a(n)=2*a(n-1)+a(n-2)-a(n-3)-2*a(n-4),a(0)=1,a(1)=2,a(2)=4,a(3)=8", P([1,-2])),
    # He so dac trung lon hon gioi han tim nghiem, nhung cuc lon da triet tieu.
    ("a(n)=10000000000002*a(n-1)-20000000000000*a(n-2),a(0)=1,a(1)=2",P([1,-2])),
])
def test_reduced_denominator_cancellation(source,denominator):
    g = solve_generating(classify_source(source))
    assert g.status == "success" and g.verified and g.denominator == denominator
    assert len(g.partial) == denominator.degree


def test_rational_forcing_candidates_not_lost():
    g = solve_generating(classify_source(
        "a(n)=2*a(n-1)+10000^n+10001^n+10002^n+10003^n,a(0)=1"))
    assert g.status == "success" and g.verified
    assert set(g.terms) == {R(c) for c in [2,10000,10001,10002,10003]}
