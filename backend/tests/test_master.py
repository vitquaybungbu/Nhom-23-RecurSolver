import math
from fractions import Fraction

import pytest
from hypothesis import given, settings, strategies as st

from app.core.solvers import MasterInputError, MasterNotApplicable, solve_master


@pytest.mark.parametrize("a, b, k, p, case, theta", [
    # Giáo trình, Ví dụ 2.23
    (1, 2, 0, 0, 2, "log n"),
    (2, 2, 1, 0, 2, "n*log n"),
    (8, 2, 2, 0, 1, "n^3"),
    (7, 2, 2, 0, 1, "n^(log_2(7))"),
    (2, 2, 0, 0, 1, "n"),
    (2, 2, 2, 0, 3, "n^2"),
    # Giáo trình, Bài 2.14
    (9, 3, 1, 0, 1, "n^2"),
    (1, "3/2", 0, 0, 2, "log n"),
    (3, 4, 1, 1, 3, "n*log n"),
    (2, 2, 3, 0, 3, "n^3"),
    # c* hữu tỷ không nguyên, k âm
    (8, 4, "3/2", 0, 2, "n^(3/2)*log n"),
    (1, 2, -1, 0, 1, "1"),
])
def test_textbook(a, b, k, p, case, theta):
    result = solve_master(a, b, [(1, k, p)])
    assert (result.case, result.formula) == (case, f"T(n) = Theta({theta})")


@pytest.mark.parametrize("a, b, f, reason", [
    (2, 2, [(1, 1, 1)], "log_gap"),       # n log n
    (2, 2, [(1, 1, -1)], "log_gap"),      # n / log n
    (1, 2, [(1, 0, 2)], "log_gap"),
    ("1/2", 2, [(1, 1, 0)], "a_below_1"),
    (2, 1, [(1, 1, 0)], "b_not_above_1"),
    (2, 2, [(-1, 2, 0), (5, 1, 0)], "f_not_positive"),
])
def test_not_applicable(a, b, f, reason):
    with pytest.raises(MasterNotApplicable) as info:
        solve_master(a, b, f)
    assert info.value.reason == reason


@pytest.mark.parametrize("a, b, f", [
    (2.0, 2, [(1, 1, 0)]), (True, 2, [(1, 1, 0)]), (2, "2.5", [(1, 1, 0)]),
    (2, 2, []), (2, 2, [(1, 1)]), (2, 2, [(0, 1, 0)]),
    (2, 2, [(1, 1, 0), (-1, 1, 0)]), (2, 2, [(1, 10**5, 0)]), (10**7, 2, [(1, 1, 0)]),
])
def test_bad_input(a, b, f):
    with pytest.raises(MasterInputError):
        solve_master(a, b, f)


def test_dominant_term_decides():
    result = solve_master(2, 2, [(100, 1, 0), (1, 2, 0), (-50, 0, 0)])
    assert result.formula == "T(n) = Theta(n^2)"


def test_exact_comparison_near_boundary():
    # log_2 3 = 1.5849625007..., float làm tròn không được quyết định thay
    assert solve_master(3, 2, [(1, "317/200", 0)]).case == 3   # 1.585
    assert solve_master(3, 2, [(1, "198/125", 0)]).case == 1   # 1.584


def test_steps_and_dict():
    data = solve_master(2, 2, [(1, 2, 0)]).to_dict()
    assert [s["kind"] for s in data["steps"]] == ["SETUP", "TRANSFORM", "TRANSFORM", "CHECK", "RESULT"]
    assert [s["index"] for s in data["steps"]] == [1, 2, 3, 4, 5]
    assert all(isinstance(v, str) for s in data["steps"] for v in s["meta"].values())


@settings(max_examples=200, deadline=None)
@given(a=st.integers(1, 9), b=st.integers(2, 5), k=st.integers(0, 4))
def test_against_direct_recursion(a, b, k):
    """T(b^m) tính trực tiếp: T(n)/dự đoán phải bị chặn và gần như không đổi."""
    result = solve_master(a, b, [(1, k, 0)])
    value, values = 1, []
    for m in range(1, 401):
        value = a * value + b ** (m * k)
        values.append(value)

    def normalized(m):
        exponent = math.log(a) / math.log(b) if result.case != 3 else k
        log_factor = math.log(m * math.log(b)) if result.case == 2 else 0
        return math.log(values[m - 1]) - exponent * m * math.log(b) - log_factor

    # sai khác giữa m=200 và m=400 nhỏ; hai bậc liền kề khi a gần b^k hội tụ chậm
    if a != b ** k and abs(math.log(a / b ** k)) > 0.05:
        assert abs(normalized(400) - normalized(200)) < 0.01
    elif a == b ** k:
        assert abs(normalized(400) - normalized(200)) < 0.01
