from fractions import Fraction
from itertools import product
from random import Random

import pytest
from fastapi.testclient import TestClient

from app.core.sequence import analyze_sequence, first_mismatch
from app.core.sequence.reference import minimum_fit
from app.main import app


def check(values):
    terms = list(map(Fraction, values))
    actual = analyze_sequence(terms)
    ref = minimum_fit(terms)
    assert ref is not None
    assert actual.order == ref.order
    assert actual.uniquely_determined == ref.unique
    assert first_mismatch(terms, actual.coefficients) is None
    if ref.unique:
        assert tuple(actual.coefficients) == ref.coefficients


def test_exhaustive_small_prefixes():
    for n in range(1, 8):
        for values in product((-1, 0, 1), repeat=n):
            check(values)


def test_seeded_rational_prefixes():
    rng = Random(2305)
    for _ in range(250):
        check([Fraction(rng.randint(-5, 5), rng.randint(1, 5))
               for _ in range(rng.randint(1, 16))])


@pytest.mark.parametrize('values', [[0], [1], [0, 0, 1], [5, 1, 1, 1],
                                   [1, 0, 0, 0], [1, 2, 4], [0, 0, 0]])
def test_degenerate(values):
    check(values)


def test_no_supported_order():
    assert minimum_fit(list(map(Fraction, [0, 0, 1])), 2) is None


def test_split_invokes_bm_once(monkeypatch):
    from app.core.sequence import analyzer
    original = analyzer.berlekamp_massey
    calls = []

    def tracked(terms, max_order):
        calls.append(list(terms))
        return original(terms, max_order)

    monkeypatch.setattr(analyzer, 'berlekamp_massey', tracked)
    result = analyze_sequence([1, 2, 4, 8, 17], training_terms=3)
    assert calls == [[1, 2, 4]]
    assert result.first_holdout_mismatch == 4


@pytest.mark.parametrize('terms', [[5, 1, 1, 1, 1], [1, 2, 4, 8, 16]])
def test_transfer_api(terms):
    client = TestClient(app)
    result = analyze_sequence(terms)
    coeffs, init = result.to_m6()
    recurrence = 'a(n)=' + '+'.join(f'({c})*a(n-{i})' for i,c in enumerate(coeffs, 1))
    solved = client.post('/api/recurrence/solve', json={
        'recurrence': recurrence, 'initial_conditions': {str(i): str(a) for i,a in enumerate(init)},
        'method': 'AUTO'})
    assert solved.status_code == 200, solved.text
    for n, expected in enumerate(terms):
        computed = client.post('/api/sequence/compute', json={
            'coefficients': list(map(str, coeffs)), 'initial_values': list(map(str, init)),
            'n': str(n), 'modulus': '101'})
        assert computed.status_code == 200, computed.text
        assert int(computed.json()['value']) == expected % 101
