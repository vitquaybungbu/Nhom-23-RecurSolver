from fractions import Fraction
from random import Random

import pytest

from app.core.fast_compute import nth_term_fiduccia, nth_term_matrix, nth_term_sequential
from app.core.fast_compute.polymod import poly_mulmod, poly_squaremod
from app.core.fast_compute.validation import RecurrenceInputError


def test_square_matches_general_product():
    rng = Random(2026)
    for mod in (None, 1, 2, 12, 10**9 + 7):
        for _ in range(100):
            k = rng.randint(1, 9)
            a = [rng.randint(-9, 9) for _ in range(rng.randint(0, 15))]
            c = [rng.randint(-4, 4) for _ in range(k)]
            assert poly_squaremod(a, c, mod) == poly_mulmod(a, a, c, mod)


def test_square_rational_and_validation():
    a = [Fraction(1, 2), Fraction(-3, 4), Fraction(7, 5)]
    c = [Fraction(2, 3), Fraction(-1, 2)]
    assert poly_squaremod(a, c) == poly_mulmod(a, a, c)
    with pytest.raises(RecurrenceInputError):
        poly_squaremod(a, c, 12)
    with pytest.raises(RecurrenceInputError):
        poly_squaremod([1], [])


def test_optimized_fiduccia_matches_independent_methods():
    rng = Random(2306)
    for mod in (None, 1, 12, 101):
        for _ in range(30):
            k = rng.randint(1, 6)
            c = [rng.randint(-3, 3) for _ in range(k)]
            a = [rng.randint(-5, 5) for _ in range(k)]
            n = rng.randint(0, 35)
            assert nth_term_fiduccia(c, a, n, mod) == nth_term_sequential(c, a, n, mod)
            assert nth_term_fiduccia(c, a, n, mod) == nth_term_matrix(c, a, n, mod)
