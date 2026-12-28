"""Theorem integration tests, including real requests, export and Lean scope."""
import pytest
from fastapi.testclient import TestClient

from app.api.verification import get_verifier
from app.main import app

client = TestClient(app)


def request(source, method='AUTO', **extra):
    return {'recurrence': source, 'method': method, **extra}


@pytest.mark.parametrize('source,method,selected,theta', [
    ('T(n)=2*T(n/2)+1','AUTO','MASTER_THEOREM','n'),
    ('T(n)=2*T(n/2)+n','AUTO','MASTER_THEOREM','n*log n'),
    ('T(n)=2*T(n/2)+n^2','MASTER_THEOREM','MASTER_THEOREM','n^2'),
    ('T(n)=8*T(n/4)+n^(3/2)','AUTO','MASTER_THEOREM','n^(3/2)*log n'),
    ('T(n)=2*T(n/2)+n*log(n)','AUTO','AKRA_BAZZI','n*log(n)^2'),
    ('T(n)=2*T(n/2)+n/log(n)','AUTO','AKRA_BAZZI','n*log(log n)'),
    ('T(n)=2*T(n/2)+n*log(n)^(-2)','AUTO','AKRA_BAZZI','n'),
    ('T(n)=T(n/3)+T(2*n/3)+n','AUTO','AKRA_BAZZI','n*log n'),
    ('T(n)=T(n/5)+T(7*n/10)+n','AUTO','AKRA_BAZZI','n'),
    ('T(n)=2*T(n/2)+n','AKRA_BAZZI','AKRA_BAZZI','n*log n'),
    ('T(n)=2*T(n/2)+(n+1)*(n-1)+1','AUTO','MASTER_THEOREM','n^2'),
    ('T(n)=2*T(n/2)+2*n^2-n^2+n','AUTO','MASTER_THEOREM','n^2'),
    ('T(n)=T(n/2+1)+1','AUTO','AKRA_BAZZI','log n'),
])
def test_theorem(source,method,selected,theta):
    response = client.post('/api/recurrence/solve',json=request(source,method))
    assert response.status_code == 200,response.text
    data=response.json()
    assert response.headers['X-Mock']=='false'
    assert data['method']==selected
    assert data['formula']==f'T(n) = Theta({theta})'
    assert data['formula_latex']==data['steps'][-1]['latex']
    assert data['steps'][0]['meta']['conditions']
    assert data['verification']['numeric']['status']=='not_verified'
    assert data['verification']['numeric']['terms_checked']==0
    assert data['verification']['lean']['status']=='not_verified'


@pytest.mark.parametrize('source,method,code', [
    ('T(n)=2*T(n/2)+n*log(n)','MASTER_THEOREM','MASTER_NOT_APPLICABLE'),
    ('T(n)=T(n/3)+T(2*n/3)+n','MASTER_THEOREM','MASTER_NOT_APPLICABLE'),
    ('T(n)=2*T(n/2)+2^n','AUTO','UNSUPPORTED_RECURRENCE'),
    ('T(n)=2*T(n/2)+n-n','AUTO','UNSUPPORTED_RECURRENCE'),
    ('T(n)=2*T(n/2)-n','AUTO','MASTER_NOT_APPLICABLE'),
    ('T(n)=2*T(n/2)+n','GENERATING_FUNCTION','UNSUPPORTED_RECURRENCE'),
    ('T(n)=2*T(n/2)+n/(n-n)','AUTO','UNSUPPORTED_RECURRENCE'),
    ('a(n)=2*a(n-1)','AUTO','MISSING_INITIAL_CONDITIONS'),
])
def test_errors(source,method,code):
    response=client.post('/api/recurrence/solve',json=request(source,method))
    assert response.status_code==422,response.text
    assert response.json()['code']==code


def test_optional_base_conditions():
    source='T(n)=2*T(n/2)+n'
    assert client.post('/api/recurrence/solve',json=request(source,initial_conditions={'1':'1'},index_start=1)).status_code==200
    assert client.post('/api/recurrence/solve',json=request(source,initial_conditions={'1':'-1'},index_start=1)).status_code==422


def test_metadata_alias_offsets_and_auto_fallback():
    r=client.post('/api/recurrence/solve',json=request('Cost(t)=Cost(t/2+1)+1',variable='t')).json()
    assert 'Cost(t)' in r['steps'][0]['explanation']
    assert 'h=1' in r['steps'][0]['meta']['branch_offsets']
    assert 'không phải đẳng thức' in r['steps'][0]['explanation']
    r=client.post('/api/recurrence/solve',json=request('T(n)=2*T(n/2)+n/log(n)')).json()
    assert r['steps'][0]['meta']['auto_fallback']=='log_gap'
    assert r['recurrence_type']=='DIVIDE_AND_CONQUER'


@pytest.mark.parametrize('source', ['T(n)=2*T(n/2)+n','T(n)=2*T(n/2)+n/log(n)'])
def test_export_and_no_false_lean(source):
    payload=request(source)
    for fmt in ('json','markdown'):
        r=client.post('/api/recurrence/export?format='+fmt,json=payload)
        assert r.status_code==200,r.text
        if fmt=='json':
            report=r.json()['report']
            assert report['verification']['level']=='not_verified'
            assert report['conditions'][0]['checked'] is False
            assert report['steps'][-1]['kind']=='asymptotic_result'
        else:
            assert r'\Theta' in r.text and 'giả thiết' in r.text
    class Never:
        def verify(self,output):
            pytest.fail('legacy Lean must not run on asymptotic output')
    app.dependency_overrides[get_verifier]=Never
    try:
        r=client.post('/api/verification/lean',json=payload)
        assert r.status_code==200,r.text
        assert r.json()['lean']['status']=='unavailable'
        assert r.json()['numeric']['status']=='not_verified'
    finally:
        app.dependency_overrides.clear()


def test_m5_transfer_preserves_rational_lags():
    r=client.post('/api/sequence/infer',json={'terms':['0','1','1','2','3','5','8','13']}).json()
    recurrence='a(n)='+'+'.join(f'({v})*a(n-{i})' for i,v in enumerate(r['coefficients'],1))
    result=client.post('/api/recurrence/solve',json=request(recurrence,initial_conditions=r['initial_conditions']))
    assert result.status_code==200,result.text
    assert result.json()['verification']['numeric']['status']=='passed'
    result=client.post('/api/sequence/compute',json={'coefficients':r['coefficients'],'initial_values':list(r['initial_conditions'].values()),'n':'20','modulus':'1000000007','method':'AUTO'})
    assert result.status_code==200 and result.json()['value']=='6765'


def test_bad_asymptotic_output_never_claims_verification():
    from app.core.explanation import ExplanationError
    from app.schemas.recurrence import RecurrenceRequest
    from app.services.dispatch_solver import DispatchSolver
    from app.services.explanation import to_solution_result
    raw=DispatchSolver().solve(RecurrenceRequest.model_validate(request('T(n)=2*T(n/2)+n')))
    raw['verification']={'numeric':{'passed':True,'terms_checked':100}}
    with pytest.raises(ExplanationError):
        to_solution_result(raw)
    with pytest.raises(ExplanationError):
        to_solution_result({'method':'LINEAR_HOMOGENEOUS','steps':[{'kind':'asymptotic_result','data':{}}]})
