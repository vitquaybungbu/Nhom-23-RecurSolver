from fractions import Fraction

import pytest
from fastapi.testclient import TestClient

from app.core.sequence import SequenceInputError, analyze_sequence
from app.main import app


@pytest.mark.parametrize(
    ('terms', 'split', 'coefficients'),
    [
        ([0, 1, 1, 2, 3, 5, 8], 4, [1, 1]),
        (['1', '1/2', '1/4', '1/8'], 2, [Fraction(1, 2)]),
        ([0, 0, 0, 0], 1, []),
        ([5, 1, 1, 1, 1, 1], 4, [1, 0]),
    ],
)
def test_holdout_success(terms, split, coefficients):
    result = analyze_sequence(terms, training_terms=split)
    assert result.coefficients == coefficients
    assert result.holdout_passed is True
    assert result.first_holdout_mismatch is None
    assert result.terms_held_out_checked == len(terms) - split
    assert result.uniquely_determined


def test_holdout_failure_does_not_refit():
    result = analyze_sequence([0, 1, 1, 2, 3, 9, 12], training_terms=4)
    assert result.coefficients == [1, 1]
    assert result.holdout_passed is False
    assert result.first_holdout_mismatch == 5
    assert result.terms_held_out_checked == 2
    with pytest.raises(SequenceInputError):
        result.to_m6()


def test_zero_prefix_does_not_hide_later_nonzero():
    result = analyze_sequence([0, 0, 1], training_terms=2)
    assert result.order == 0
    assert result.first_holdout_mismatch == 2
    assert result.holdout_passed is False


def test_uniqueness_only_uses_training_count():
    result = analyze_sequence([1, 2, 4, 8, 16], training_terms=1)
    assert not result.uniquely_determined
    assert result.holdout_passed is False


@pytest.mark.parametrize('split', [0, -1, 3, 4, True, 1.5])
def test_invalid_split(split):
    with pytest.raises(SequenceInputError):
        analyze_sequence([1, 2, 4], training_terms=split)


def test_legacy_is_retrospective():
    result = analyze_sequence([0, 1, 1, 2, 3, 5])
    assert result.training_terms is None
    assert result.holdout_passed is None
    assert result.terms_held_out_checked == 2


def test_api_holdout_and_legacy():
    client = TestClient(app)
    path = '/api/sequence/infer'
    body = {'terms': ['0', '1', '1', '2', '3', '9'], 'training_terms': 4}
    response = client.post(path, json=body)
    assert response.status_code == 200
    result = response.json()
    assert result['coefficients'] == ['1', '1']
    assert result['holdout_passed'] is False
    assert result['first_holdout_mismatch'] == 5
    assert result['training_terms'] == 4
    body.pop('training_terms')
    result = client.post(path, json=body).json()
    assert result['holdout_passed'] is None


@pytest.mark.parametrize('split', [0, 3, True, '1', 1.5])
def test_api_invalid_split(split):
    response = TestClient(app).post(
        '/api/sequence/infer', json={'terms': ['1', '2', '4'], 'training_terms': split}
    )
    assert response.status_code == 422


@pytest.mark.parametrize('term', ['1\n', '1/0', '1/00', '١'])
def test_api_invalid_rational(term):
    response = TestClient(app).post('/api/sequence/infer', json={'terms': ['1', term]})
    assert response.status_code == 422


def test_api_accepts_exact_fraction_with_leading_zero_denominator():
    response = TestClient(app).post(
        '/api/sequence/infer', json={'terms': ['2/04', '1/04', '1/08'], 'training_terms': 2}
    )
    assert response.status_code == 200
    assert response.json()['coefficients'] == ['1/2']
    assert response.json()['holdout_passed'] is True
