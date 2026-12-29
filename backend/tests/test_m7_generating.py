"""M7.4: structured GF certificate, independent arithmetic and real Lean gate."""
from copy import deepcopy
from dataclasses import replace
from fractions import Fraction
import json
import os
import sys

import pytest
from fastapi.testclient import TestClient

from app.api.verification import get_verifier
from app.core.algebra.rational import Rational
from app.core.classifier.classifier import classify
from app.core.parser.validator import process
from app.core.solvers.dispatch import dispatch
from app.core.solvers.generating_coefficients import compile_generating_coefficients
from app.core.verification.generating_proof import coefficients, generating_problem, generate_generating_lean
from app.core.verification.lean_runner import run_lean
from app.main import app
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver
from app.services.request_verification import RequestLeanVerifier, _mathlib_project, _shared_library_built

CASES = [
    ('a(n)=a(n-1)+a(n-2)', {'0':'0','1':'1'}, 0),
    ('a(n)=-a(n-2)', {'0':'0','1':'1'}, 0),
    ('a(n)=2*a(n-1)+3^n', {'0':'1'}, 0),
    ('a(n)=a(n-1)+n', {'0':'0'}, 0),
    ('a(n)=a(n-1)+(n+1)*2^n+3^n', {'0':'0'}, 0),
    ('a(n)=2*a(n-1)+3^n', {'5':'1'}, 5),
    ('a(n)=1/2*a(n-1)-1/3*a(n-2)', {'0':'1/3','1':'2/3'}, 0),
    ('a(n)=a(n-1)+a(n-2)', {'3':'2','4':'3','5':'5'}, 3),
    ('a(n)=2*a(n-1)+n*2^n', {'0':'1'}, 0),
]


def make(case):
    source, initial, start = case
    req = RecurrenceRequest(recurrence=source, initial_conditions=initial, index_start=start, method='GENERATING_FUNCTION')
    c = classify(replace(process(source), initial_conditions={int(i):Rational.from_str(v) for i,v in initial.items()}))
    out = DispatchSolver().solve(req)
    data = json.loads(out.steps[-1].meta['generating_certificate'])
    return req,c,out,data


@pytest.mark.parametrize('case', CASES)
def test_coefficients_match_fiduccia_and_request(case):
    _,c,_,data = make(case)
    cert = generating_problem(c,data)
    p = cert.problem
    values = coefficients(cert,50)
    evaluator = compile_generating_coefficients(dispatch(c,'GENERATING_FUNCTION').result)
    assert values == tuple(Fraction(str(evaluator.value(p.start+i))) for i in range(50))
    assert values[:len(p.initial)] == p.initial
    k = len(p.coefficients)
    for i in range(k,len(values)):
        n = p.start+i
        assert values[i] == sum(q*values[i-j] for j,q in enumerate(p.coefficients,1)) + sum(t.coefficient*n**t.power*t.base**n for t in p.forcing)
    for i in range(cert.order, len(values)):
        assert values[i] == sum(b*values[i-cert.order+j] for j,b in enumerate(cert.feedback))
    src = generate_generating_lean(cert)
    assert 'theorem gf_zero_tail' in src and 'theorem residual_zero' in src and 'theorem closed_form' in src
    assert 'sorry' not in src and 'axiom' not in src
    assert all(f'theorem gf_boundary_{i}' in src for i in range(cert.order))


@pytest.mark.parametrize('key,value', [
    ('start',1), ('start',True), ('denominator',[]), ('denominator',['0','1']),
    ('denominator',['1','0']), ('numerator',['by sorry']), ('numerator',['1']*11),
    ('denominator',['1']*12), ('numerator',[True]), ('numerator',['1/0']),
    ('representation','wrong'), ('numerator',['1'+'0'*50]),
])
def test_invalid_metadata(key,value):
    _,c,_,data = make(CASES[0]); data[key]=value
    with pytest.raises((ValueError, TypeError, ArithmeticError)):
        generating_problem(c,data)


def test_wrong_fraction_is_not_replaced():
    _,c,_,data = make(CASES[0]); good = generating_problem(c,data)
    data['numerator'][0]='1'
    bad = generating_problem(c,data)
    assert coefficients(bad,2) != good.problem.initial
    assert generate_generating_lean(bad) != generate_generating_lean(good)


def test_scaled_fraction():
    _,c,_,data = make(CASES[0]); good = generating_problem(c,data)
    for key in ('numerator','denominator'):
        data[key]=[str(3*Fraction(v)) for v in data[key]]
    cert=generating_problem(c,data)
    assert coefficients(cert,40)==coefficients(good,40)


def test_polynomial_only_representation():
    _,c,_,data=make(CASES[0]); data.update(numerator=['1','2','3'], denominator=['1'])
    cert=generating_problem(c,data)
    assert cert.feedback == (0,0,0)
    assert coefficients(cert,6)==(1,2,3,0,0,0)
    assert 'exact residual_recurrence n' in generate_generating_lean(cert)


@pytest.mark.parametrize('code,status',[('pass','passed'),('raise SystemExit(1)','failed'),('print("declaration uses \'sorry\'")','not_verified')])
def test_adapter_status(code,status):
    req,_,out,_ = make(CASES[0])
    check=RequestLeanVerifier([sys.executable,'-c',code]).verify_generating_request(req,out)
    assert check.status.value==status


def test_unavailable_without_build(monkeypatch):
    monkeypatch.setattr('app.services.request_verification._mathlib_project',lambda:(None,None))
    req,_,out,_=make(CASES[0])
    assert RequestLeanVerifier().verify_generating_request(req,out).status.value=='unavailable'


def test_http_certificate(monkeypatch):
    req,_,_,_=make(CASES[0])
    def fake(source,command,timeout,*,cwd):
        assert 'gfSeed' in source and 'theorem closed_form' in source
        return {'compiled':True,'has_sorry':False}
    monkeypatch.setattr('app.services.request_verification.run_lean',fake)
    app.dependency_overrides[get_verifier]=lambda:RequestLeanVerifier([sys.executable,'-c','pass'])
    try:
        response=TestClient(app).post('/api/verification/lean',json=req.model_dump(mode='json'))
        assert response.status_code==200
        assert response.json()['lean']['status']=='passed'
        assert 'Fiduccia implementation is not formalized' in response.json()['lean']['log']
    finally:
        app.dependency_overrides.pop(get_verifier,None)


@pytest.mark.skipif(os.environ.get('RECURSOLVER_TEST_REAL_LEAN')!='1', reason='Requires built Mathlib and Lean')
@pytest.mark.parametrize('case', CASES)
def test_real_lean(case):
    _,c,_,data=make(case)
    cert=generating_problem(c,data)
    project,command=_mathlib_project()
    assert command is not None and _shared_library_built(project)
    assert run_lean(generate_generating_lean(cert),command,cwd=project)=={'compiled':True,'has_sorry':False}
    bad=replace(cert, numerator=(cert.numerator[0]+1,*cert.numerator[1:]) if cert.numerator else (Fraction(1),))
    check=run_lean(generate_generating_lean(bad),command,cwd=project)
    assert check is not None and not check['compiled']
