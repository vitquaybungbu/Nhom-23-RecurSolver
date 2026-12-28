import pytest

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.rational import Rational as R
from app.core.classifier.classifier import classify_source
from app.core.solvers.linear import solve_linear
from app.core.solvers.sturm import SturmLimit, count_real_roots, isolate_real_roots, sturm_sequence


def test_count_distinct_repeated_and_endpoint():
    p = P([-2, 0, 1]) ** 2 * P([0, 1]) ** 3
    assert count_real_roots(p) == 3
    assert count_real_roots(p, R(-2), R(0)) == 2
    assert count_real_roots(p, R(0), R(2)) == 1
    intervals = isolate_real_roots(p)
    assert [r.multiplicity for r in intervals] == [2, 3, 2]
    assert all(r.high-r.low <= R(1, 10**6) for r in intervals)
    assert all(count_real_roots(p, r.low, r.high) == 1 for r in intervals)


def test_irreducible_cubic_and_high_degree():
    p = P([-1, -1, 0, 1])
    (interval,) = isolate_real_roots(p)
    assert R(1324, 1000) < interval.low < interval.high < R(1325, 1000)
    p = P([1])
    for r in range(-5, 6):
        p *= P([-r, 1])
    roots = isolate_real_roots(p)
    assert len(roots) == 11
    assert all(interval.low < r <= interval.high for r, interval in zip(range(-5, 6), roots))


def test_no_real_roots_and_invalid_input():
    assert isolate_real_roots(P([1, 0, 1])) == ()
    assert count_real_roots(P([7])) == 0
    assert len(sturm_sequence(P([-1, 1]))) == 2
    with pytest.raises(ValueError):
        sturm_sequence(P())
    with pytest.raises(SturmLimit):
        sturm_sequence(P.x() ** 31 + 1)
    with pytest.raises(ValueError):
        isolate_real_roots(P.x(), R(0))


def test_linear_solver_reports_sturm_for_unresolved():
    solution = solve_linear(classify_source("a(n)=a(n-2)+a(n-3),a(0)=0,a(1)=1,a(2)=1"))
    assert solution.status == "unsupported"
    assert "Sturm" in solution.reason
    assert len(solution.real_root_intervals) == 1




def test_semi_infinite_bounds():
    p = P([-2, 0, 1])
    assert count_real_roots(p, low=R(100)) == 0
    assert count_real_roots(p, high=R(-100)) == 0
    assert count_real_roots(p, low=R(0)) == 1
    assert count_real_roots(p, high=R(0)) == 1
