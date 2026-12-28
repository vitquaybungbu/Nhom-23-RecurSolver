import itertools
import random
from fractions import Fraction as F

import pytest

from app.core.fast_compute import first_terms
from app.core.sequence import SequenceInputError, berlekamp_massey, parse_terms


def satisfies(seq, coeffs):
    order = len(coeffs)
    return all(
        seq[n] == sum(c * seq[n - 1 - i] for i, c in enumerate(coeffs))
        for n in range(order, len(seq))
    )


def solvable(seq, order):
    """Đối chứng độc lập: khử Gauss xem có truy hồi cấp `order` hay không."""
    rows = [
        [F(seq[n - 1 - i]) for i in range(order)] + [F(seq[n])]
        for n in range(order, len(seq))
    ]
    rank = 0
    for col in range(order):
        pivot = next((r for r in range(rank, len(rows)) if rows[r][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for r in range(rank + 1, len(rows)):
            factor = rows[r][col] / rows[rank][col]
            rows[r] = [x - factor * y for x, y in zip(rows[r], rows[rank])]
        rank += 1
    return all(row[-1] == 0 for row in rows[rank:])


@pytest.mark.parametrize("terms, expected", [
    ([1, 1, 2, 3, 5, 8, 13, 21], [1, 1]),
    (["1", "1/2", "1/4", "1/8"], [F(1, 2)]),
    ([0, 1, 4, 9, 16, 25, 36], [3, -3, 1]),
    ([7, 7, 7], [1]),
    ([0, 0, 0, 0], []),
    ([5, 1, 1, 1], [1, 0]),
    ([1, 0, 0, 0], [0]),
])
def test_known_sequences(terms, expected):
    assert berlekamp_massey(terms) == expected


def test_minimal_order_exhaustive():
    for length in range(1, 8):
        for seq in itertools.product((-1, 0, 1, 2), repeat=length):
            coeffs = berlekamp_massey(seq)
            assert satisfies(seq, coeffs), seq
            smallest = next(k for k in range(length + 1) if solvable(seq, k))
            assert len(coeffs) == smallest, seq


def test_random_recurrences_with_m6():
    rng = random.Random(2026)
    for _ in range(500):
        k = rng.randint(1, 8)
        coeffs = [F(rng.randint(-4, 4), rng.randint(1, 3)) for _ in range(k)]
        init = [F(rng.randint(-5, 5), rng.randint(1, 3)) for _ in range(k)]
        seq = first_terms(coeffs, init, 2 * k + 10)
        found = berlekamp_massey(seq)
        order = len(found)
        assert order <= k and satisfies(seq, found)
        if order:  # đầu ra dùng thẳng được với M6
            assert first_terms(found, seq[:order], len(seq)) == seq
        # đủ 2L số hạng đầu là xác định đúng truy hồi đó
        if order:
            assert berlekamp_massey(seq[: 2 * order]) == found


def test_input_not_modified():
    terms = ["1", "2", "4"]
    berlekamp_massey(terms)
    assert terms == ["1", "2", "4"]


@pytest.mark.parametrize("bad", [
    [], "1,2,3", None, [1.0], [True], ["1.5"], ["1/0"], ["1/-2"], [" 1"],
    ["1\n"], ["1e3"], [None], [1] * 5001, ["9" * 10000],
])
def test_invalid_input(bad):
    with pytest.raises(SequenceInputError):
        parse_terms(bad)


def test_leading_zero_denominator_allowed():
    assert parse_terms(["2/04"]) == [F(1, 2)]
