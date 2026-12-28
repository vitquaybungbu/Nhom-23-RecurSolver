"""Integration regression for all M4 methods, including real HTTP routes."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.core.solvers import dispatch
from app.core.classifier.classifier import classify_source

client = TestClient(app)


def request(source, initial, method='AUTO', **kwargs):
    return {'recurrence': source, 'initial_conditions': initial, 'method': method, **kwargs}


@pytest.mark.parametrize('source,initial,method,expected', [
    ('a(n)=5*a(n-1)-6*a(n-2)', {'0':'1','1':'4'}, 'AUTO', 'CHARACTERISTIC_EQUATION'),
    ('a(n)=4*a(n-1)-4*a(n-2)', {'0':'1','1':'4'}, 'AUTO', 'CHARACTERISTIC_EQUATION'),
    ('a(n)=a(n-1)+a(n-2)', {'0':'0','1':'1'}, 'AUTO', 'CHARACTERISTIC_EQUATION'),
    ('a(n)=-a(n-2)', {'0':'0','1':'1'}, 'AUTO', 'CHARACTERISTIC_EQUATION'),
    ('a(n)=2*a(n-2)+n*2^n', {'0':'0','1':'0'}, 'AUTO', 'UNDETERMINED_COEFFICIENTS'),
    ('a(n)=a(n-1)+a(n-2)', {'0':'0','1':'1'}, 'GENERATING_FUNCTION', 'GENERATING_FUNCTION'),
    ('a(n)=2*a(n-1)+n*2^n', {'0':'1'}, 'GENERATING_FUNCTION', 'GENERATING_FUNCTION'),
    ('T(n)=2*T(n/2)+n', {'0':'1'}, 'AUTO', 'MASTER_THEOREM'),
    ('T(n)=T(n/2)+T(n/3)+n', {'0':'1'}, 'AUTO', 'AKRA_BAZZI'),
    ('T(n)=2*T(n/2)+n*log(n)', {'0':'1'}, 'AUTO', 'AKRA_BAZZI'),
    ('T(n)=2*T(n/2)+n', {'0':'1'}, 'AKRA_BAZZI', 'AKRA_BAZZI'),
])
def test_real_dispatch(source, initial, method, expected):
    r = client.post('/api/recurrence/solve', json=request(source, initial, method))
    assert r.status_code == 200, r.text
    data = r.json()
    assert data['method'] == expected
    assert data['formula'] and data['formula_latex'] and data['steps']
    assert r.headers['X-Mock'] == 'false'
    if expected in ('MASTER_THEOREM','AKRA_BAZZI'):
        assert data['verification']['numeric']['status'] == 'not_verified'
    else:
        assert data['verification']['numeric']['status'] == 'passed'
        assert data['verification']['numeric']['terms_checked'] >= 100


def test_no_legacy_symbolic_call(monkeypatch):
    import app.core.solvers.linear_symbolic as legacy
    def fail(*args):
        raise AssertionError('legacy symbolic solver invoked')
    monkeypatch.setattr(legacy, 'solve_linear_symbolic', fail)
    r = client.post('/api/recurrence/solve', json=request('a(n)=a(n-1)+a(n-2)', {'0':'0','1':'1'}))
    assert r.status_code == 200 and 'sum over roots' in r.json()['formula']


@pytest.mark.parametrize('method', ['AUTO','GENERATING_FUNCTION'])
def test_inconsistent_extra_conditions(method):
    r = client.post('/api/recurrence/solve', json=request('a(n)=a(n-1)+a(n-2)', {'0':'0','1':'1','2':'7'}, method))
    assert r.status_code == 422


@pytest.mark.parametrize('source,method', [('T(n)=T(n/2)+T(n/3)+n','MASTER_THEOREM'),('T(n)=2*T(n/2+1)+n','AUTO'),('T(n)=2*T(n/2)+2^n','AUTO'),('a(n)=2*a(n-1)','AKRA_BAZZI')])
def test_invalid_method_or_scope(source,method):
    r = client.post('/api/recurrence/solve', json=request(source, {'0':'1'}, method))
    assert r.status_code == 422


@pytest.mark.parametrize('method', ['AUTO','GENERATING_FUNCTION'])
def test_export_and_lean_unavailable(method):
    body = request('a(n)=a(n-1)+a(n-2)', {'0':'0','1':'1'}, method)
    r = client.post('/api/recurrence/export', json=body, params={'format':'json'})
    assert r.status_code == 200 and r.json()['report']['formula']
    r = client.post('/api/recurrence/export', json=body)
    assert r.status_code == 200 and '## Bước' in r.text
    r = client.post('/api/verification/lean', json=body)
    assert r.status_code == 200 and r.json()['lean']['status'] == 'unavailable'


def test_shifted_initial_index():
    body = request('a(n)=a(n-1)+a(n-2)', {'3':'2','4':'3'}, 'GENERATING_FUNCTION', index_start=3)
    r = client.post('/api/recurrence/solve', json=body)
    assert r.status_code == 200 and 'n-3' in r.json()['formula']


def test_core_master():
    result = dispatch(classify_source('T(n)=2*T(n/2)+n'))
    assert result.method == 'MASTER_THEOREM' and result.numeric is None


def test_explicit_master_does_not_fallback():
    r = client.post('/api/recurrence/solve', json=request('T(n)=2*T(n/2)+n*log(n)', {'0':'1'}, 'MASTER_THEOREM'))
    assert r.status_code == 422 and r.json()['code'] == 'MASTER_NOT_APPLICABLE'
