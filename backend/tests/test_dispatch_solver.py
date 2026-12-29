"""INT-02/03 integration tests: independent recurrence evaluation with Fraction."""
from fractions import Fraction as Q

import pytest
from fastapi.testclient import TestClient

from app.api.verification import get_verifier
from app.main import app
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver

client = TestClient(app)


def payload(recurrence, values, start=0, variable='n', method='AUTO'):
    return {'recurrence': recurrence, 'initial_conditions': {str(start+i): str(v) for i,v in enumerate(values)},
            'index_start': start, 'variable': variable, 'method': method}


def eval_formula(raw, n):
    return sum((Q(t['coefficient'])*n**t['power']*Q(t['base'])**n for t in raw), Q(0))


@pytest.mark.parametrize('problem,coefficients,forcing', [
    (payload('a(n)=5*a(n-1)-6*a(n-2)', [2,4]), [5,-6], lambda n: 0),
    (payload('a(n)=4*a(n-1)-4*a(n-2)', [1,4]), [4,-4], lambda n: 0),
    (payload('a(n)=a(n-1)/2', ['3/7']), [Q(1,2)], lambda n: 0),
    (payload('a(n)=-2*a(n-1)', [3]), [-2], lambda n: 0),
    (payload('a(n)=2*a(n-1)+1', [0]), [2], lambda n: 1),
    (payload('a(n)=2*a(n-1)+2^n', [1]), [2], lambda n: 2**n),
    (payload('a(n)=a(n-1)+n', [0]), [1], lambda n: n),
    (payload('a(n)=2*a(n-1)', [0]), [2], lambda n: 0),
    (payload('b(t+1)=2*b(t)', [1], 3, 't'), [2], lambda n: 0),
    (payload('a(n)=2*a(n-1)+0*a(n-2)', [99,1]), [2], lambda n: 0),
])
def test_real_solution_matches_request(problem, coefficients, forcing):
    raw = DispatchSolver().solve(RecurrenceRequest.model_validate(problem))
    steps = {s['kind']:s['data'] for s in raw['steps']}
    final = steps['final_formula']
    start = problem['index_start']
    values = list(map(Q, problem['initial_conditions'].values()))
    while len(values) < 105:
        n = start + len(values)
        values.append(sum(c*values[-i] for i,c in enumerate(coefficients,1)) + forcing(n))
    for n, value in enumerate(values,start):
        actual = Q(final['exceptions'][str(n)]) if str(n) in final['exceptions'] else eval_formula(final['expression'], n)
        assert actual == value
    for row in steps['initial_system']['equations']:
        assert sum(Q(c)*Q(steps['constants']['values'][name]) for name,c in row['coefficients'].items()) == Q(row['rhs'])
    response = client.post('/api/recurrence/solve', json=problem)
    assert response.status_code == 200, response.text
    assert response.headers['X-Mock'] == 'false'
    body = response.json()
    assert body['verification']['numeric']['status'] == 'passed'
    assert body['verification']['numeric']['terms_checked'] == 100
    assert body['verification']['lean']['status'] == 'not_verified'
    assert body['steps'][-1]['meta']['formula_start'] == str(final['start'])
    if final['exceptions']:
        assert '99' in body['formula_latex']
    if problem['variable'] == 't':
        assert body['formula'].startswith('b(t) = ')
        assert 'b_{t}' in body['formula_latex']
    exported = client.post('/api/recurrence/export?format=json', json=problem)
    assert exported.status_code == 200 and exported.json()['mock'] is False


@pytest.mark.parametrize('problem,code', [
    (payload('a(n)=a(n-1)+', [1]), 'SYNTAX_ERROR'),
    (payload('a(n)=a(n-1)+a(n-2)', [1]), 'SYNTAX_ERROR'),
    (payload('a(n)=a(n-1)*a(n-1)', [1]), 'UNSUPPORTED_RECURRENCE'),
])
def test_invalid_or_deferred_returns_422(problem, code):
    response = client.post('/api/recurrence/solve', json=problem)
    assert response.status_code == 422 and response.json()['code'] == code


@pytest.mark.parametrize('problem', [payload('a(n)=a(n-1)', [2], 3),
    payload('a(n)=2*a(n-1)+0*a(n-2)', [99,1])])
def test_legacy_lean_cannot_certify_shifted_window(problem):
    class MustNotRun:
        def verify(self, output):
            pytest.fail('M7 legacy generator must not run on shifted window')
    app.dependency_overrides[get_verifier] = MustNotRun
    try:
        result = client.post('/api/verification/lean', json=problem)
    finally:
        app.dependency_overrides.clear()
    assert result.status_code == 200
    assert result.json()['lean']['status'] == 'unavailable'
    assert result.json()['numeric']['status'] == 'passed'
