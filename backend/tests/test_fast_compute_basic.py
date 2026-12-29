from fractions import Fraction

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from app.core.fast_compute import (
    RecurrenceInputError,
    companion_matrix,
    first_terms,
    mat_mul,
    mat_pow,
    nth_term_matrix,
    nth_term_sequential,
)

FIB = ([1, 1], [0, 1])
TRIB = ([1, 1, 1], [0, 0, 1])


# ---------- M6.1 tuần tự ----------
def test_fibonacci_first_terms():
    assert first_terms(*FIB, 10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

def test_tribonacci():
    assert first_terms(*TRIB, 8) == [0, 0, 1, 1, 2, 4, 7, 13]

def test_nth_matches_first_terms():
    ts = first_terms(*FIB, 40)
    assert all(nth_term_sequential(*FIB, n) == ts[n] for n in range(40))

def test_mod():
    assert nth_term_sequential(*FIB, 100, mod=10**9 + 7) == 354224848179261915075 % (10**9 + 7)

def test_fraction_exact():
    # a_n = a_{n-1}/2, a_0 = 1  ->  1/2^n
    assert nth_term_sequential([Fraction(1, 2)], [Fraction(1)], 5) == Fraction(1, 32)

def test_k1_and_small_n():
    assert nth_term_sequential([3], [2], 0) == 2
    assert nth_term_sequential([3], [2], 4) == 2 * 81

def test_count_zero():
    assert first_terms(*FIB, 0) == []

@pytest.mark.parametrize("args", [
    ([], [], 3), ([1, 1], [0], 3), ([1, 1], [0, 1], -1), ([1], [1], 1.5),
])
def test_invalid(args):
    with pytest.raises(RecurrenceInputError):
        nth_term_sequential(*args)

def test_invalid_mod():
    with pytest.raises(RecurrenceInputError):
        nth_term_sequential([1, 1], [0, 1], 5, mod=0)
    with pytest.raises(RecurrenceInputError):
        nth_term_sequential([Fraction(1), 1], [0, 1], 5, mod=7)


# ---------- M6.2 ma trận ----------
def test_companion():
    assert companion_matrix([5, -6]) == [[5, -6], [1, 0]]

def test_mat_pow_identity_and_one():
    M = companion_matrix([1, 1])
    assert mat_pow(M, 0) == [[1, 0], [0, 1]]
    assert mat_pow(M, 1) == M

def test_mat_mul_shape_error():
    with pytest.raises(ValueError):
        mat_mul([[1, 2]], [[1, 2]])

def test_fib_matrix_known():
    assert nth_term_matrix(*FIB, 100) == 354224848179261915075
    assert nth_term_matrix(*FIB, 10**18, mod=10**9 + 7) == 209783453  # F(10^18) mod 1e9+7

def test_matrix_small_n_returns_init():
    assert nth_term_matrix(*TRIB, 2) == 1

def test_matrix_negative_coeffs():
    # a_n = 5a_{n-1} - 6a_{n-2}, a0=1, a1=4  ->  a_n = 2*2^n - 3^n ... kiểm bằng tuần tự
    for n in range(30):
        assert nth_term_matrix([5, -6], [1, 4], n) == nth_term_sequential([5, -6], [1, 4], n)


# ---------- property-based: ma trận ≡ tuần tự ----------
@settings(max_examples=200, deadline=None)
@given(
    k=st.integers(1, 6),
    data=st.data(),
    n=st.integers(0, 120),
)
def test_matrix_equals_sequential(k, data, n):
    coeffs = data.draw(st.lists(st.integers(-9, 9), min_size=k, max_size=k))
    init = data.draw(st.lists(st.integers(-9, 9), min_size=k, max_size=k))
    assert nth_term_matrix(coeffs, init, n) == nth_term_sequential(coeffs, init, n)

@settings(max_examples=200, deadline=None)
@given(
    k=st.integers(1, 6),
    data=st.data(),
    n=st.integers(0, 300),
    q=st.integers(1, 10**9 + 7),
)
def test_matrix_equals_sequential_mod(k, data, n, q):
    coeffs = data.draw(st.lists(st.integers(-10**6, 10**6), min_size=k, max_size=k))
    init = data.draw(st.lists(st.integers(-10**6, 10**6), min_size=k, max_size=k))
    assert nth_term_matrix(coeffs, init, n, q) == nth_term_sequential(coeffs, init, n, q)

@settings(max_examples=100, deadline=None)
@given(e1=st.integers(0, 60), e2=st.integers(0, 60), q=st.integers(2, 10**6))
def test_mat_pow_additive_exponent(e1, e2, q):
    M = companion_matrix([3, -2, 5])
    assert mat_pow(M, e1 + e2, q) == mat_mul(mat_pow(M, e1, q), mat_pow(M, e2, q), q)
