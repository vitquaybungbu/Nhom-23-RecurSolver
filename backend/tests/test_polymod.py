from fractions import Fraction

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from app.core.fast_compute import (
    RecurrenceInputError,
    companion_matrix,
    mat_pow,
    nth_term_sequential,
    poly_mul,
    poly_mulmod,
    poly_reduce,
)


def test_mul_known():
    assert poly_mul([1, 1], [1, 1]) == [1, 2, 1]
    assert poly_mul([1, 1], [-1, 1]) == [-1, 0, 1]
    assert poly_mul([1, 1], [1, 1], mod=2) == [1, 0, 1]
    assert poly_mul([], [1]) == []


def test_reduce_known():
    # Fibonacci: x^2 = x + 1, x^3 = 2x + 1, x^10 = 55x + 34
    assert poly_reduce([0, 0, 1], [1, 1]) == [1, 1]
    assert poly_reduce([0, 0, 0, 1], [1, 1]) == [1, 2]
    assert poly_reduce([0] * 10 + [1], [1, 1]) == [34, 55]


def test_reduce_coefficient_order():
    # chi = x^2 - 5x + 6  =>  x^2 = -6 + 5x
    assert poly_reduce([0, 0, 1], [5, -6]) == [-6, 5]


def test_reduce_pads_short_input_and_keeps_argument():
    p = [7]
    assert poly_reduce(p, [1, 1, 1]) == [7, 0, 0]
    assert p == [7]


def test_reduce_k1_and_mod_one():
    assert poly_reduce([0, 0, 0, 1], [3]) == [27]
    assert poly_mulmod([1, 1], [1, 1], [1, 1], mod=1) == [0, 0]


def test_fraction_exact():
    half = Fraction(1, 2)
    assert poly_reduce([0, 0, 1], [half]) == [Fraction(1, 4)]


@pytest.mark.parametrize("call", [
    lambda: poly_reduce([1], []),
    lambda: poly_reduce([0.5], [1]),
    lambda: poly_reduce([1], [1], mod=0),
    lambda: poly_mul([Fraction(1, 2)], [1], mod=7),
    lambda: nth_term_sequential([0.1, 1], [0, 1], 5),
])
def test_invalid(call):
    with pytest.raises(RecurrenceInputError):
        call()


coef = st.integers(-10**6, 10**6)
modulus = st.one_of(st.none(), st.integers(1, 10**9 + 7))


@settings(max_examples=200, deadline=None)
@given(k=st.integers(1, 6), n=st.integers(0, 80), q=modulus, data=st.data())
def test_x_power_gives_nth_term(k, n, q, data):
    """x^n mod chi = sum r_i x^i  =>  a_n = sum r_i a_i (nền của Fiduccia)."""
    c = data.draw(st.lists(coef, min_size=k, max_size=k))
    a0 = data.draw(st.lists(coef, min_size=k, max_size=k))
    r = poly_reduce([0] * n + [1], c, q)
    value = sum(x * y for x, y in zip(r, a0))
    if q is not None:
        value %= q
    assert value == nth_term_sequential(c, a0, n, q)


@settings(max_examples=200, deadline=None)
@given(k=st.integers(1, 6), i=st.integers(0, 60), j=st.integers(0, 60),
       q=modulus, data=st.data())
def test_mulmod_adds_exponents(k, i, j, q, data):
    c = data.draw(st.lists(coef, min_size=k, max_size=k))
    xi = poly_reduce([0] * i + [1], c, q)
    xj = poly_reduce([0] * j + [1], c, q)
    assert poly_mulmod(xi, xj, c, q) == poly_reduce([0] * (i + j) + [1], c, q)


@settings(max_examples=100, deadline=None)
@given(k=st.integers(1, 6), n=st.integers(0, 80), q=st.integers(2, 10**6),
       data=st.data())
def test_matches_companion_matrix(k, n, q, data):
    """Hàng cuối của M^n là [r_{k-1}, ..., r_0]: đối chiếu độc lập với M6.2."""
    c = data.draw(st.lists(coef, min_size=k, max_size=k))
    r = poly_reduce([0] * n + [1], c, q)
    assert mat_pow(companion_matrix(c), n, q)[k - 1] == r[::-1]
