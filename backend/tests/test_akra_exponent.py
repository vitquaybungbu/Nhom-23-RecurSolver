import math
from fractions import Fraction as F

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from app.core.solvers.akra_exponent import (
    WIDTH,
    AkraBazziInputError,
    AkraBazziNotApplicable,
    compare_with_p,
    find_exponent,
    parse_branches,
)


@pytest.mark.parametrize("branches, p", [
    ([(2, "1/2")], 1),
    ([(7, "1/2")], None),                       # log_2 7
    ([("1/4", "1/2")], -2),
    ([(1, "1/2")], 0),
    ([(2, "1/4")], F(1, 2)),
    ([(1, "1/3"), (1, "2/3")], 1),              # quicksort lệch
    ([(1, "3/4"), (1, "1/4")], 1),
    ([(1, "3/5"), (1, "4/5")], 2),              # 9/25 + 16/25
    ([(1, "1/5"), (1, "7/10")], None),          # trung vị của trung vị
])
def test_known(branches, p):
    result = find_exponent(branches)
    assert result.exact == p
    assert result.high - result.low <= WIDTH


def test_irrational_value():
    assert abs(find_exponent([(7, "1/2")]).value - math.log2(7)) < 1e-11
    p = find_exponent([(1, "1/5"), (1, "7/10")]).value
    assert abs(0.2 ** p + 0.7 ** p - 1) < 1e-10


def test_compare_very_close():
    terms = parse_branches([(3, "1/2")])  # p = log_2 3 = 1.584962500721156181...
    assert compare_with_p(F("1.584962500721156181453738"), terms) == -1
    assert compare_with_p(F("1.584962500721156181453739"), terms) == 1


def test_same_b_merged():
    assert parse_branches([(1, "1/2"), (1, "2/4")]) == ((F(2), F(1, 2)),)


@pytest.mark.parametrize("branches, reason", [
    ([(0, "1/2")], "a_not_positive"), ([(-1, "1/2")], "a_not_positive"),
    ([(1, 1)], "b_out_of_range"), ([(1, 0)], "b_out_of_range"), ([(1, 2)], "b_out_of_range"),
])
def test_not_applicable(branches, reason):
    with pytest.raises(AkraBazziNotApplicable) as info:
        find_exponent(branches)
    assert info.value.reason == reason


@pytest.mark.parametrize("branches", [
    [], [(1,)], [(1, 0.5)], [(True, "1/2")], [(1, "1/2")] * 21,
    [(1000000, "999999/1000000")],  # p quá lớn
])
def test_bad_input(branches):
    with pytest.raises(AkraBazziInputError):
        find_exponent(branches)


branch = st.tuples(st.fractions(F(1, 10), 10, max_denominator=20),
                   st.fractions(F(1, 20), F(9, 10), max_denominator=20))


@settings(max_examples=100, deadline=None)
@given(st.lists(branch, min_size=1, max_size=4))
def test_root_is_bracketed(branches):
    result = find_exponent(branches)
    total = lambda p: sum(float(a) * float(b) ** float(p) for a, b in branches)
    assert total(result.low - F(1, 10**6)) > 1 > total(result.high + F(1, 10**6))
