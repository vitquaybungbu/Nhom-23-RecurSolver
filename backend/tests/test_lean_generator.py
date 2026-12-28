import random
from fractions import Fraction

import pytest

from app.core.fast_compute import first_terms
from app.core.verification import ClosedForm, LeanNotSupported, closed_form, generate_lean


def _from_roots(roots):
    poly = [1]
    for r in roots:
        poly = [x - r * y for x, y in zip(poly + [0], [0] + poly)]
    return [-v for v in poly[1:]]


def test_known_example():
    form = closed_form([5, -6], [1, 4])
    assert form.roots == (2, 3) and form.constants == (-1, 2)


def test_closed_form_matches_m6():
    rng = random.Random(2026)
    for _ in range(500):
        k = rng.randint(1, 4)
        coeffs = _from_roots(rng.sample([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5], k))
        init = [rng.randint(-20, 20) for _ in range(k)]
        form = closed_form(coeffs, init)
        for n, term in enumerate(first_terms(coeffs, init, 12)):
            assert sum(q * Fraction(r) ** n for r, q in zip(form.roots, form.constants)) == term


def test_file_shape():
    text = generate_lean([2, 1, -2], [0, 1, 1])
    assert "sorry" not in text and "Mathlib" not in text
    assert "omega" not in text
    assert text.count("sat_geo") == 4          # 1 định nghĩa + 3 nghiệm
    assert "(by decide) (by decide) (by decide)\n" in text


@pytest.mark.parametrize("coeffs,init,reason", [
    ([1, 1], [0, 1], "roots"),
    ([Fraction(1, 2)], [1], "not_integer"),
    ([1, 0], [1, 1], "zero_last_coeff"),
    ([1] * 7, [1] * 7, "order"),
])
def test_rejects(coeffs, init, reason):
    with pytest.raises(LeanNotSupported) as err:
        generate_lean(coeffs, init)
    assert err.value.reason == reason


def test_namespace_and_zero_form():
    text = generate_lean([5, -6], [0, 0], ClosedForm((), ()), namespace="Case1")
    assert text.count("Case1") == 2
    assert "theorem sat_0 : Sat (fun _ => (0 : Int))" in text


def test_characteristic_equation_in_lemma():
    text = generate_lean([5, -6], [1, 4])
    assert "(h : r^2 = 5 * r^1 + (-6))" in text


def test_repeated_roots_match_m6():
    rng = random.Random(7)
    for _ in range(300):
        k = rng.randint(2, 5)
        roots = [rng.choice([-3, -2, -1, 1, 2, 3]) for _ in range(k)]
        coeffs = _from_roots(roots)
        init = [rng.randint(-20, 20) for _ in range(k)]
        form = closed_form(coeffs, init)
        assert sorted(form.roots) == sorted(roots)
        for n, term in enumerate(first_terms(coeffs, init, 15)):
            assert sum(q * n ** j * Fraction(r) ** n for r, j, q
                       in zip(form.roots, form.powers, form.constants)) == term


def test_repeated_root_file():
    text = generate_lean([4, -4], [1, 4])          # a_n = (1 + n) * 2^n
    assert "(1 + 1 * (n : Int)) * (2 : Int)^n" in text
    assert "theorem sat_0" in text and "  grind" in text and "sorry" not in text


def test_distinct_roots_do_not_use_grind():
    assert "grind" not in generate_lean([5, -6], [1, 4])
