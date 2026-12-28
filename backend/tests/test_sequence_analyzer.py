import pytest

from app.core.fast_compute import first_terms, nth_term_fiduccia
from app.core.sequence import SequenceInputError, analyze_sequence, first_mismatch


def test_fibonacci_result():
    result = analyze_sequence(["1", "1", "2", "3", "5", "8"])
    assert result.to_dict() == {
        "order": 2,
        "coefficients": ["1", "1"],
        "recurrence": "a(n) = a(n-1) + a(n-2)",
        "initial_conditions": {"0": "1", "1": "1"},
        "terms_given": 6,
        "uniquely_determined": True,
        "terms_held_out_checked": 2,
    }


def test_not_enough_terms():
    result = analyze_sequence([1, 2, 7])
    assert not result.uniquely_determined
    assert result.terms_held_out_checked == 0


def test_first_mismatch():
    assert first_mismatch([1, 1, 2, 3, 6], [1, 1]) == 4
    assert first_mismatch([1, 1, 2, 3, 5], [1, 1]) is None


@pytest.mark.parametrize("coeffs, text", [
    ([3, -3, 1], "a(n) = 3*a(n-1) - 3*a(n-2) + a(n-3)"),
    ([-1], "a(n) = -a(n-1)"),
    ([0, 2], "a(n) = 2*a(n-2)"),
])
def test_recurrence_text(coeffs, text):
    init = [n * n + 1 if len(coeffs) == 3 else n + 1 for n in range(len(coeffs))]
    seq = first_terms(coeffs, init, 10)
    assert analyze_sequence(seq).recurrence_text() == text


@pytest.mark.parametrize("terms", [
    [1, 1, 2, 3, 5, 8, 13, 21], [0, 1, 4, 9, 16, 25, 36],
    [0, 0, 0, 0], [5, 1, 1, 1, 1], ["1", "1/2", "1/4", "1/8"],
])
def test_to_m6_reproduces_sequence(terms):
    result = analyze_sequence(terms)
    coeffs, init = result.to_m6()
    for n, value in enumerate(terms):
        assert str(nth_term_fiduccia(coeffs, init, n)) == str(value)


def test_to_m6_with_modulus():
    coeffs, init = analyze_sequence([1, 1, 2, 3, 5, 8]).to_m6()
    assert nth_term_fiduccia(coeffs, init, 10, 1000) == 89


def test_order_limit():
    with pytest.raises(SequenceInputError):
        analyze_sequence([0, 0, 0, 1], max_order=3)
    assert analyze_sequence([0, 0, 0, 1], max_order=4).order == 4
