from fractions import Fraction

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from app.core.fast_compute import (
    RecurrenceInputError,
    nth_term_fiduccia,
    nth_term_matrix,
    nth_term_sequential,
    x_pow_mod,
)

FIB = ([1, 1], [0, 1])


def test_fibonacci_known():
    assert nth_term_fiduccia(*FIB, 100) == 354224848179261915075
    assert nth_term_fiduccia(*FIB, 10**18, mod=10**9 + 7) == 209783453


def test_x_pow_known():
    assert x_pow_mod(0, [1, 1]) == [1, 0]
    assert x_pow_mod(10, [1, 1]) == [34, 55]


def test_small_n_k1_fraction_mod_one():
    assert nth_term_fiduccia([1, 1, 1], [0, 0, 1], 2) == 1
    assert nth_term_fiduccia([3], [2], 4) == 162
    assert nth_term_fiduccia([Fraction(1, 2)], [1], 5) == Fraction(1, 32)
    assert nth_term_fiduccia(*FIB, 50, mod=1) == 0


@pytest.mark.parametrize("call", [
    lambda: nth_term_fiduccia([], [], 3),
    lambda: nth_term_fiduccia([1, 1], [0], 3),
    lambda: nth_term_fiduccia([1, 1], [0, 1], -1),
    lambda: nth_term_fiduccia([0.5], [1], 3),
    lambda: x_pow_mod(-1, [1]),
    lambda: x_pow_mod(3, []),
])
def test_invalid(call):
    with pytest.raises(RecurrenceInputError):
        call()


coef = st.integers(-10**6, 10**6)


@settings(max_examples=200, deadline=None)
@given(k=st.integers(1, 6), n=st.integers(0, 200),
       q=st.one_of(st.none(), st.integers(1, 10**9 + 7)), data=st.data())
def test_equals_sequential(k, n, q, data):
    c = data.draw(st.lists(coef, min_size=k, max_size=k))
    a0 = data.draw(st.lists(coef, min_size=k, max_size=k))
    assert nth_term_fiduccia(c, a0, n, q) == nth_term_sequential(c, a0, n, q)


@settings(max_examples=100, deadline=None)
@given(k=st.integers(1, 8), n=st.integers(0, 10**18),
       q=st.integers(2, 10**9 + 7), data=st.data())
def test_equals_matrix_large_n(k, n, q, data):
    c = data.draw(st.lists(coef, min_size=k, max_size=k))
    a0 = data.draw(st.lists(coef, min_size=k, max_size=k))
    assert nth_term_fiduccia(c, a0, n, q) == nth_term_matrix(c, a0, n, q)
