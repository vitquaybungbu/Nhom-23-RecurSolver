import math
from functools import lru_cache

import pytest
from hypothesis import given, settings, strategies as st

from app.core.solvers import (
    AkraBazziInputError, AkraBazziNotApplicable, MasterNotApplicable,
    solve_akra_bazzi, solve_master,
)


@pytest.mark.parametrize("branches, g, formula", [
    ([(2, "1/2")], [(1, 1, 1)], "n*log(n)^2"),          # khe hở trong giáo trình
    ([(2, "1/2")], [(1, 1, -1)], "n*log(log n)"),
    ([(2, "1/2")], [(1, 1, -2)], "n"),
    ([(1, "1/2")], [(1, 0, -1)], "log(log n)"),
    ([(1, "1/2")], [(1, 0, 0)], "log n"),
    ([(1, "1/5"), (1, "7/10")], [(1, 1, 0)], "n"),      # trung vị của trung vị
    ([(1, "1/3"), (1, "2/3")], [(1, 1, 0)], "n*log n"),
    ([(1, "3/5"), (1, "4/5")], [(1, 2, 0)], "n^2*log n"),
    ([(2, "1/4")], [(1, "1/2", 0)], "n^(1/2)*log n"),
])
def test_known(branches, g, formula):
    assert solve_akra_bazzi(branches, g).formula == f"T(n) = Theta({formula})"


def test_irrational_p():
    low = solve_akra_bazzi([(7, "1/2")], [(1, 2, 0)])
    assert low.formula == "T(n) = Theta(n^p) với p ≈ 2.807355"
    high = solve_akra_bazzi([(7, "1/2")], [(1, 3, 0)])
    assert high.formula == "T(n) = Theta(n^3)"


def test_errors():
    with pytest.raises(AkraBazziNotApplicable) as info:
        solve_akra_bazzi([(2, "1/2")], [(-1, 1, 0)])
    assert info.value.reason == "g_negative"
    for bad in ([], [(0, 1, 0)], [(1.5, 1, 0)]):
        with pytest.raises(AkraBazziInputError):
            solve_akra_bazzi([(2, "1/2")], bad)


def test_steps():
    data = solve_akra_bazzi([(1, "1/5"), (1, "7/10")], [(1, 1, 0)]).to_dict()
    assert [s["kind"] for s in data["steps"]] == ["SETUP", "ROOTS", "TRANSFORM", "RESULT"]
    assert all(isinstance(v, str) for s in data["steps"] for v in s["meta"].values())


@settings(max_examples=150, deadline=None)
@given(m=st.integers(0, 3), b=st.integers(2, 4), k=st.integers(0, 4), q=st.integers(0, 2))
def test_agrees_with_master(m, b, k, q):
    """a = b^m để c* = m hữu tỷ: hai định lý phải cho cùng kết quả."""
    a, g = b ** m, [(1, k, q)]
    akra = solve_akra_bazzi([(a, f"1/{b}")], g)
    try:
        assert akra.formula == solve_master(a, b, g).formula
    except MasterNotApplicable as error:
        assert error.reason == "log_gap" and k == m and q > 0


def test_against_direct_recursion_with_floor():
    @lru_cache(maxsize=None)
    def T(n):
        return 1 if n < 10 else T(n // 5) + T(7 * n // 10) + n

    ratios = [T(10**e) / 10**e for e in (5, 6, 7)]
    # T(n)/n tăng dần và bị chặn bởi 1/(1 - 0.2 - 0.7) = 10
    assert 5 < ratios[0] < ratios[1] < ratios[2] <= 10
