from fractions import Fraction

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.rational import Rational as R
from app.core.algebra.square_free import square_free
from app.core.classifier.classifier import RecurrenceType as T
from app.core.classifier.classifier import classify_source as cs
from app.core.parser.errors import ParseError


def test_project_example():
    c = cs("a(n)=5a(n-1)-6a(n-2)+2^n, a(0)=1, a(1)=4")
    assert c.kind is T.LINEAR_NON_HOMOGENEOUS
    assert c.coefficients == (5, -6) and c.forcing == {R(2): P([1])} and c.valid_from == 2
    assert c.characteristic_polynomial() == P([6, -5, 1])


def test_pipeline_to_yun():
    c = cs("a(n)=4a(n-1)-4a(n-2)")
    assert c.kind is T.LINEAR_HOMOGENEOUS
    assert square_free(c.characteristic_polynomial()) == (1, [(P([-2, 1]), 2)])


@pytest.mark.parametrize("src,forcing", [
    ("n", {1: P([0, 1])}),
    ("(n+1)^2 - n^2 - 2n - 1", {}),
    ("n*3^(n+1) + 1/2^n", {3: P([0, 3]), R(1, 2): P([1])}),
    ("(-1)^n + 2^(2n-1)", {-1: P([1]), 4: P([R(1, 2)])}),
    ("(2^n + 1)^2", {4: P([1]), 2: P([2]), 1: P([1])}),
    ("n^0 - 2^n/2^n", {}),
])
def test_forcing_forms(src, forcing):
    c = cs("a(n)=a(n-1)+" + src)
    assert c.forcing == forcing, c.reason
    assert c.kind is (T.LINEAR_NON_HOMOGENEOUS if forcing else T.LINEAR_HOMOGENEOUS)


def test_coefficients_simplify():
    c = cs("a(n)=2(a(n-1)+n)/4 + 0*a(n-2), a(0)=1, a(1)=7")
    assert c.coefficients == (R(1, 2),) and c.forcing == {1: P([0, R(1, 2)])}
    assert c.valid_from == 2  # KHONG phai 1: a(1)=7 khong theo cong thuc
    assert cs("a(n)=(n-n+3)a(n-1)").coefficients == (3,)


@pytest.mark.parametrize("src,kind", [
    ("T(n)=2T(n/2)+n", T.DIVIDE_AND_CONQUER),
    ("T(n)=T(2n/3)+1", T.DIVIDE_AND_CONQUER),
    ("T(n)=T(n/2)+T(n/2)+n", T.DIVIDE_AND_CONQUER),
    ("T(n)=T(n/3)+T(2n/3)+n log(n)", T.AKRA_BAZZI),
    ("T(n)=2T(n/2+1)+n", T.AKRA_BAZZI),
    ("T(n)=T(n/2)/2+n", T.AKRA_BAZZI),
])
def test_divide_kinds(src, kind):
    assert cs(src).kind is kind


@pytest.mark.parametrize("src", [
    "a(n)=a(n-1)^2", "a(n)=n*a(n-1)", "a(n)=a(n-1)*a(n-2)", "a(n)=1/a(n-1)",
    "a(n)=2^a(n-1)", "a(n)=log(a(n-1))", "a(n)=a(n-1)-a(n-1)+1", "a(n)=a(n-1)+log(n)",
    "a(n)=a(n-1)+1/n", "a(n)=a(n-1)+n^(1/2)", "a(n)=a(n-1)+n^n", "a(n)=a(n-1)+n^51",
    "a(n)=a(n-1)+2^(n+999999999)", "a(n)=a(n-1)/(n-n)", "T(n)=T(n/2)+T(n-1)", "T(n)=-T(n/2)+n",
])
def test_unsupported_has_reason(src):
    c = cs(src)
    assert c.kind is T.UNSUPPORTED and c.reason


def test_zero_divisor_in_forcing():
    with pytest.raises(ParseError):
        cs("a(n)=a(n-1)+1/(n-n)")


small = st.integers(-4, 4)


@settings(max_examples=200)
@given(st.lists(small, min_size=1, max_size=4), small, small, st.sampled_from([-3, -1, 2, 3]),
       st.lists(st.integers(-9, 9), min_size=4, max_size=4), st.integers(4, 9))
def test_decomposition_matches_original(hs, p, q, s, previous, n):
    """Gia tri ve phai goc = sum c_i a(n-i) + sum P_s(n) s^n voi a tuy y."""
    text = "+".join(f"({h})a(n-{i})" for i, h in enumerate(hs, 1))
    c = cs(f"a(n)={text} + (({p})n+({q}))*({s})^n")
    a = previous[: len(hs)]
    expected = sum(h * x for h, x in zip(hs, a)) + (p * n + q) * s ** n
    if not any(hs):
        assert c.kind is T.UNSUPPORTED
        return
    got = sum(Fraction(h.num, h.den) * x for h, x in zip(c.coefficients, a))
    for base, poly in c.forcing.items():
        v = poly(n) * base ** n
        got += Fraction(v.num, v.den)
    assert got == expected


pieces = st.sampled_from(["a(n-1)", "a(n/2)", "n", "(", ")", "+", "-", "*", "/", "^",
                          "0", "2", "50", "999", "log"])


@settings(max_examples=1500, deadline=None)
@given(st.lists(pieces, max_size=14).map("".join))
def test_never_crashes(s):
    try:
        cs("a(n)=" + s)
    except ParseError:
        pass
