"""Exercise the new root-sum route without weakening the older solver tests."""
import json
from fractions import Fraction

import pytest
from fastapi.testclient import TestClient

from app.core.algebra.polynomial import Polynomial
from app.core.algebra.rational import Rational
from app.core.solvers.linear_algebraic import AlgebraicLinearSolution, AlgebraicRootGroup
from app.core.solvers.nonhomogeneous import ParticularTerm
from app.main import app

client = TestClient(app)


def _poly(values):
    return Polynomial(Rational.from_str(v) for v in values)


@pytest.mark.parametrize('variable,sequence,start,forcing', [
    ('n', 'a', 0, False), ('t', 'b', 3, True), ('r', 'seq_1', 2, False),
])
def test_root_sum_api(variable, sequence, start, forcing, monkeypatch):
    # This test checks API behavior without requiring an installed Lean executable.
    monkeypatch.setattr('app.services.request_verification.mathlib_project', lambda: (None, None))
    monkeypatch.setattr('app.services.request_verification.find_lean', lambda: None)
    p = {'recurrence': f'{sequence}({variable})={sequence}({variable}-2)+{sequence}({variable}-3)' + (f'+{variable}' if forcing else ''),
         'variable': variable, 'index_start': start,
         'initial_conditions': {str(start+i): str(v) for i, v in enumerate([0, 1, 1])}}
    response = client.post('/api/recurrence/solve', json=p)
    assert response.status_code == 200, response.text
    assert response.headers['X-Mock'] == 'false'
    result = response.json()
    assert result['verification']['numeric']['status'] == 'passed'
    assert result['verification']['numeric']['terms_checked'] == 100
    assert result['verification']['lean']['status'] == 'not_verified'
    assert result['formula'].startswith(f'{sequence}({variable}) = Sum[')
    assert r'\sum_' in result['formula_latex']
    assert result['formula_latex'] == result['steps'][-1]['latex']
    data = json.loads(result['steps'][-1]['meta']['algebraic_root_sum'])
    assert data['start'] == start and data['representation'] == 'algebraic_root_sum'
    solution = AlgebraicLinearSolution(start, tuple(AlgebraicRootGroup(_poly(g['factor']), g['multiplicity'], tuple(_poly(w) for w in g['weights'])) for g in data['groups']),
        tuple(ParticularTerm(Rational.from_str(g['base']), g['multiplicity'], _poly(g['polynomial'])) for g in data['particular']))
    values = list(map(Fraction, [0, 1, 1]))
    for n in range(start+3, start+103):
        values.append(values[-2]+values[-3]+(n if forcing else 0))
    assert [Fraction(str(solution.value(n))) for n in range(start, start+103)] == values
    exported = client.post('/api/recurrence/export?format=json', json=p)
    assert exported.status_code == 200
    assert exported.json()['output']['steps'][0]['data'] == data
    markdown = client.post('/api/recurrence/export?format=markdown', json=p)
    assert markdown.status_code == 200 and r'\sum_' in markdown.text
    lean = client.post('/api/verification/lean', json=p)
    assert lean.status_code == 200 and lean.json()['lean']['status'] == 'unavailable'


def test_explicit_roots_keep_existing_contract():
    response = client.post('/api/recurrence/solve', json={'recurrence':'a(n)=a(n-1)+a(n-2)', 'initial_conditions':{'0':'0','1':'1'}})
    assert response.status_code == 200
    assert 'algebraic_root_sum' not in response.json()['steps'][-1]['meta']
