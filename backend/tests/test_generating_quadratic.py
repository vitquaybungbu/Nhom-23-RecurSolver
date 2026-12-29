import pytest

from app.core.classifier.classifier import classify_source
from app.core.solvers.generating import solve_generating
from app.core.solvers.linear import evaluate, solve_linear


@pytest.mark.parametrize("source,radicand", [
    ("a(n)=a(n-1)+a(n-2),a(0)=0,a(1)=1",5),
    ("a(n)=-a(n-2),a(0)=1,a(1)=2",-1),
    ("a(n)=4*a(n-2)-4*a(n-4),a(0)=1,a(1)=2,a(2)=3,a(3)=4",2),
    ("a(n)=(1/2)*a(n-1)+(1/3)*a(n-2),a(3)=1/5,a(4)=2/7",57),
    ("a(n)=a(n-1)+a(n-2)+1,a(0)=0,a(1)=1",5),
])
def test_gf_closed_form(source,radicand):
    c=classify_source(source); s=solve_generating(c)
    assert s.status=="success" and s.verified
    assert any(getattr(r,"d",None)==radicand for r,_,_ in s.partial)
    assert all(evaluate(s.terms,s.start+m)==v for m,v in enumerate(s.values))
    direct=solve_linear(c)
    assert direct.status=="success" and direct.verified
    assert all(direct.value(s.start+m)==evaluate(s.terms,s.start+m) for m in range(20))


def test_gf_fallback_cubic_keeps_exact_fraction():
    s=solve_generating(classify_source("a(n)=a(n-2)+a(n-3),a(0)=0,a(1)=1,a(2)=1"))
    assert s.status=="unsupported" and s.verified and not s.terms
    assert s.denominator.degree==3
