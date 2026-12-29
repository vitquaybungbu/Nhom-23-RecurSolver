"""Integration: verify wire values, API output, export and Lean boundary."""
from fractions import Fraction as Q
from math import comb

import pytest
from fastapi.testclient import TestClient

from app.api.verification import get_verifier
from app.core.algebra.quadratic import Quadratic
from app.core.algebra.rational import Rational
from app.core.explanation.exact import exact_text
from app.core.explanation.models import ExplanationError
from app.core.solvers.linear import sum_exact
from app.main import app
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver

client = TestClient(app)


def rat(v):
    q = Q(v)
    return Rational(q.numerator, q.denominator)


def decode(v):
    return Quadratic(rat(v['a']), rat(v['b']), v['d']) if isinstance(v, dict) else Quadratic(rat(v))


def terms_value(terms, n):
    return sum_exact(decode(t['coefficient'])*decode(t['base'])**n*n**t['power'] for t in terms)


def request(coefficients, initial, forcing_text='', start=0, variable='n', name='a', method='AUTO'):
    rhs = '+'.join(f'({q})*{name}({variable}-{i})' for i,q in enumerate(coefficients,1)) + forcing_text
    return {'recurrence': f'{name}({variable})={rhs}', 'initial_conditions': {str(i+start):str(v) for i,v in enumerate(initial)},
            'index_start': start, 'variable': variable, 'method':method}


def direct(coefficients, initial, forcing, start):
    out = list(map(Q, initial))
    for n in range(start+len(out),start+len(out)+100):
        out.append(sum(Q(c)*out[-i] for i,c in enumerate(coefficients,1))+forcing(n))
    return out


CASES = [
    ([1,1], [0,1], '', lambda n:0, 0),
    ([0,-1], [1,2], '', lambda n:0, 0),
    ([0,4,0,-4], [1,2,3,4], '', lambda n:0, 0),
    (['1/2','1/3'], ['1/5','2/7'], '', lambda n:0, 3),
    ([1,1], [0,1], '+1', lambda n:1, 0),
    ([1,1,-1,2,-2], [1,0,3,2,4], '+n', lambda n:n, 0),
    ([1,1], [-1,-1], '+1', lambda n:1, 0),
]


@pytest.mark.parametrize('coefficients,initial,forcing_text,forcing,start', CASES)
@pytest.mark.parametrize('method', ['AUTO','GENERATING_FUNCTION'])
def test_exact_integration(coefficients, initial, forcing_text, forcing, start, method):
    p = request(coefficients,initial,forcing_text,start,method=method)
    raw = DispatchSolver().solve(RecurrenceRequest.model_validate(p))
    data = {s['kind']:s['data'] for s in raw['steps']}
    generating = method == 'GENERATING_FUNCTION'
    final = data['generating_result' if generating else 'final_formula']
    expected = direct(coefficients,initial,forcing,start)
    if generating:
        assert final['closed_form']
    for i,v in enumerate(expected,start):
        assert terms_value(final['expression'],i) == rat(v)
    if not generating:
        for eq in data['initial_system']['equations']:
            assert sum_exact(decode(q)*decode(data['constants']['values'][name]) for name,q in eq['coefficients'].items()) == rat(eq['rhs'])
    elif 'partial_fractions' in data:
        for m,v in enumerate(expected):
            assert sum_exact(decode(t['coefficient'])*decode(t['base'])**m*comb(m+t['power']-1,t['power']-1) for t in data['partial_fractions']['terms']) == rat(v)
    r = client.post('/api/recurrence/solve',json=p)
    assert r.status_code == 200, r.text
    body = r.json()
    assert body['verification']['numeric']['status'] == 'passed'
    assert body['verification']['lean']['status'] == 'not_verified'
    assert body['steps'][-1]['meta']['formula_start'] == str(start)
    if generating:
        assert body['method'] == method
        assert body['steps'][-1]['meta']['closed_form'] == 'true'
    if any(isinstance(t['base'],dict) for t in final['expression']):
        assert 'sqrt(' in body['formula']
        assert r'\sqrt' in body['formula_latex'] or r'\mathrm{i}' in body['formula_latex']
    for fmt in ['json','markdown']:
        export = client.post('/api/recurrence/export?format='+fmt,json=p)
        assert export.status_code == 200, export.text
        if fmt == 'json':
            assert export.json()['report']['verification']['level'] == 'numeric_only'


@pytest.mark.parametrize('coefficients,initial,start', [([1,0,1],[1,2,3],0), ([1,0,1],[1,2,3],3), ([2,0],[99,1],0), ([2,-1],[0,0],0)])
def test_generating_fraction_and_exceptions(coefficients,initial,start):
    p = request(coefficients,initial,start=start,method='GENERATING_FUNCTION')
    raw = DispatchSolver().solve(RecurrenceRequest.model_validate(p))
    final = raw['steps'][-1]['data']
    num,den = list(map(Q,final['numerator'])),list(map(Q,final['denominator']))
    expected = direct(coefficients,initial,lambda n:0,start)
    series=[]
    for i in range(len(expected)-(final['start']-start)):
        series.append((num[i] if i<len(num) else 0)-sum(den[j]*series[i-j] for j in range(1,min(i,len(den)-1)+1)))
    assert series == expected[final['start']-start:]
    for index,value in final['exceptions'].items():
        assert Q(value) == expected[int(index)-start]
    r=client.post('/api/recurrence/solve',json=p)
    assert r.status_code==200,r.text
    if coefficients==[1,0,1]:
        assert r.json()['steps'][-1]['meta']['closed_form']=='false'
        assert '[x^' in r.json()['formula']
    if coefficients==[2,0]:
        assert '99' in r.json()['formula_latex']


@pytest.mark.parametrize('method',['AUTO','GENERATING_FUNCTION'])
def test_legacy_lean_guard(method):
    p=request([1,1],[0,1],method=method)
    class MustNotRun:
        def verify(self, output):
            pytest.fail('legacy Lean generator called for unsupported proof type')
    app.dependency_overrides[get_verifier]=MustNotRun
    try:
        r=client.post('/api/verification/lean',json=p)
        assert r.status_code==200 and r.json()['lean']['status']=='unavailable'
        assert r.json()['numeric']['status']=='passed'
    finally:
        app.dependency_overrides.clear()


@pytest.mark.parametrize('bad',[{'a':'0','b':'1','d':'-1'}, {'a':'0','b':'0','d':5}, {'a':'0','b':'1','d':0}, {'a':'0','b':'1','d':5,'latex':'x'}, {'a':1.2,'b':'1','d':5}])
def test_reject_bad_algebraic_wire(bad):
    with pytest.raises(ExplanationError):
        exact_text(bad,True)


def test_named_shifted_generating():
    p=request([1,1],[1,2],start=3,variable='t',name='b',method='GENERATING_FUNCTION')
    r=client.post('/api/recurrence/solve',json=p)
    assert r.status_code==200,r.text
    assert 'b_{m+3}' in r.json()['steps'][1]['latex']
    assert 'b_{t}' in r.json()['formula_latex'] and r't \ge 3' in r.json()['formula_latex']


@pytest.mark.parametrize('coefficients,initial,forcing_text,forcing', [
    ([5,-6],[2,4],'',lambda n:0),
    ([2],[1],'+2^n',lambda n:2**n),
    ([2,1,-1,-2],[1,2,4,8],'',lambda n:0),
])
def test_rational_generating(coefficients,initial,forcing_text,forcing):
    p=request(coefficients,initial,forcing_text,method='GENERATING_FUNCTION')
    raw=DispatchSolver().solve(RecurrenceRequest.model_validate(p))
    final=raw['steps'][-1]['data']
    assert final['closed_form']
    assert all(terms_value(final['expression'],i)==rat(v) for i,v in enumerate(direct(coefficients,initial,forcing,0)))
    r=client.post('/api/recurrence/solve',json=p)
    assert r.status_code==200,r.text
    assert r.json()['method']=='GENERATING_FUNCTION'


def test_generating_indeterminate_distinct_from_index():
    p=request([1,0,1],[1,2,3],variable='x',method='GENERATING_FUNCTION')
    r=client.post('/api/recurrence/solve',json=p)
    assert r.status_code==200,r.text
    body=r.json()
    assert '[z^x]' in body['formula'] and 'A(z)' in body['formula_latex']
