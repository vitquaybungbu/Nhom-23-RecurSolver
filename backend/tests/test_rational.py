"""Test M3.1 Rational: unit + property-based + differential (voi Fraction)."""
from fractions import Fraction

import pytest
from hypothesis import given
from hypothesis import strategies as st

from app.core.algebra.rational import Rational, _gcd

ints = st.integers(min_value=-10**6, max_value=10**6)
dens = ints.filter(lambda d: d != 0)
rats = st.builds(Rational, ints, dens)


def to_frac(r: Rational) -> Fraction:
    return Fraction(r.num, r.den)


# ----------------------------------------------------------------- unit
def test_normalization():
    assert (Rational(6, -8).num, Rational(6, -8).den) == (-3, 4)
    assert (Rational(0, -5).num, Rational(0, -5).den) == (0, 1)
    assert Rational(4, 2) == 2


def test_zero_denominator():
    with pytest.raises(ZeroDivisionError):
        Rational(1, 0)
    with pytest.raises(ZeroDivisionError):
        Rational(0).inverse()
    with pytest.raises(ZeroDivisionError):
        Rational(1) / Rational(0)


def test_type_errors():
    with pytest.raises(TypeError):
        Rational(1.5)          # type: ignore[arg-type]
    with pytest.raises(TypeError):
        Rational(True)         # type: ignore[arg-type]
    assert Rational(1) != 1.0 or True  # khong nem loi khi so sanh


def test_basic_arith():
    a, b = Rational(1, 2), Rational(1, 3)
    assert a + b == Rational(5, 6)
    assert a - b == Rational(1, 6)
    assert a * b == Rational(1, 6)
    assert a / b == Rational(3, 2)
    assert 1 - a == Rational(1, 2)
    assert 3 / Rational(3, 4) == Rational(4)


def test_pow():
    assert Rational(2, 3) ** 3 == Rational(8, 27)
    assert Rational(2, 3) ** -2 == Rational(9, 4)
    assert Rational(5) ** 0 == 1
    assert Rational(0) ** 0 == 1          # quy uoc


def test_compare_and_hash():
    assert Rational(1, 3) < Rational(1, 2) < 1
    assert Rational(-1, 2) < 0
    assert hash(Rational(3)) == hash(3)
    assert len({Rational(1, 2), Rational(2, 4), Rational(-3, -6)}) == 1


def test_from_str():
    assert Rational.from_str("3") == 3
    assert Rational.from_str("-3/4") == Rational(-3, 4)
    assert Rational.from_str(" 6 / -8 ") == Rational(-3, 4)
    assert Rational.from_str("0.125") == Rational(1, 8)
    assert Rational.from_str("-2.5") == Rational(-5, 2)
    for bad in ("", "abc", "1/0x", "1.2.3", "--1"):
        with pytest.raises((ValueError, ZeroDivisionError)):
            Rational.from_str(bad)


def test_str_latex():
    assert str(Rational(-3, 4)) == "-3/4"
    assert str(Rational(5)) == "5"
    assert Rational(-3, 4).to_latex() == "-\\frac{3}{4}"
    assert Rational(7).to_latex() == "7"


def test_immutable():
    r = Rational(1, 2)
    with pytest.raises(AttributeError):
        r.num = 3  # type: ignore[misc]


# ------------------------------------------------- property-based (bat bien)
@given(ints, dens)
def test_invariants(n, d):
    r = Rational(n, d)
    assert r.den > 0                                   # I1
    assert _gcd(r.num, r.den) == 1                     # I2
    if r.num == 0:
        assert r.den == 1                              # I3


@given(ints, ints.filter(lambda x: x or True))
def test_gcd_vs_math(a, b):
    import math
    assert _gcd(a, b) == math.gcd(a, b)


# ------------------------------------------------- differential voi Fraction
@given(rats, rats)
def test_add_sub_mul_vs_fraction(a, b):
    assert to_frac(a + b) == to_frac(a) + to_frac(b)
    assert to_frac(a - b) == to_frac(a) - to_frac(b)
    assert to_frac(a * b) == to_frac(a) * to_frac(b)


@given(rats, rats.filter(lambda r: r.num != 0))
def test_div_vs_fraction(a, b):
    assert to_frac(a / b) == to_frac(a) / to_frac(b)
    assert (a / b) * b == a


@given(rats, rats)
def test_order_vs_fraction(a, b):
    assert (a < b) == (to_frac(a) < to_frac(b))
    assert (a <= b) == (to_frac(a) <= to_frac(b))
    assert (a == b) == (to_frac(a) == to_frac(b))


@given(rats, st.integers(min_value=-6, max_value=6))
def test_pow_vs_fraction(a, e):
    if a.num == 0 and e < 0:
        with pytest.raises(ZeroDivisionError):
            a ** e
    else:
        assert to_frac(a ** e) == to_frac(a) ** e


# ------------------------------------------------- tinh chat dai so
@given(rats, rats, rats)
def test_field_axioms(a, b, c):
    assert a + b == b + a
    assert a * b == b * a
    assert (a + b) + c == a + (b + c)
    assert a * (b + c) == a * b + a * c
    assert a + (-a) == 0
    assert a + 0 == a and a * 1 == a


@given(rats, rats)
def test_equal_implies_same_hash(a, b):
    if a == b:
        assert hash(a) == hash(b)
