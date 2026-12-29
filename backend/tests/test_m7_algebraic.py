"""M7.3: test actual M4 metadata and the independent power-sum interpretation."""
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
from app.core.solvers.linear_algebraic import solve_algebraic_linear
from app.core.verification.algebraic_proof import algebraic_problem, generate_algebraic_lean, power_sum_seed
from app.core.verification.lean_runner import run_lean
from app.main import app
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver
from app.services.request_verification import RequestLeanVerifier, _mathlib_project, _shared_library_built

CASES = [
    ('a(n)=a(n-1)+a(n-2)', {'0':'0','1':'1'}, 0),
    ('a(n)=-a(n-2)', {'0':'0','1':'1'}, 0),
    ('a(n)=-2*a(n-2)-a(n-4)', {'0':'1','1':'2','2':'3','3':'4'}, 0),
    ('a(n)=2*a(n-2)+n*2^n', {'0':'0','1':'0'}, 0),
    ('a(n)=a(n-1)+a(n-2)', {'3':'2','4':'3','5':'5'}, 3),
    ('a(n)=a(n-1)+a(n-5)', {'0':'1','1':'2','2':'3','3':'4','4':'5'}, 0),
    ('a(n)=1/2*a(n-2)', {'0':'1/3','1':'2/3'}, 0),
    ('a(n)=2*a(n-1)-a(n-2)+2*a(n-3)', {'0':'1','1':'2','2':'3'}, 0),
]


def make(case):
    source, initial, start = case
    req = RecurrenceRequest(recurrence=source, initial_conditions=initial, index_start=start)
    c = classify(replace(process(source), initial_conditions={int(i):Rational.from_str(v) for i,v in initial.items()}))
    out = DispatchSolver().solve(req)
    data = json.loads(out.steps[-1].meta['algebraic_certificate'])
    return req,c,out,data


def evaluate(cert,t):
    p = cert.problem
    total = Fraction(0)
    for g in cert.groups:
        d = len(g.factor)-1
        v = list(power_sum_seed(g.factor))
        for _ in range(t):
            v = v[1:] + [-sum((g.factor[i]*v[i] for i in range(d)), Fraction(0))]
        total += sum((q*t**j*v[i] for j,w in enumerate(g.weights) for i,q in enumerate(w)), Fraction(0))
    n = p.start+t
    return total + sum((term.coefficient*n**term.power*term.base**n for term in p.candidate), Fraction(0))


@pytest.mark.parametrize('case', CASES)
def test_actual_certificate(case):
    _,c,_,data = make(case)
    cert = algebraic_problem(c,data)
    p = cert.problem
    solution = solve_algebraic_linear(c)
    for t in range(30):
        assert evaluate(cert,t) == Fraction(str(solution.value(p.start+t)))
    k = len(p.coefficients)
    for t,v in enumerate(p.initial):
        assert evaluate(cert,t) == v
    for t in range(k,30):
        n = p.start+t
        assert evaluate(cert,t) == sum(v*evaluate(cert,t-i) for i,v in enumerate(p.coefficients,1)) + sum(term.coefficient*n**term.power*term.base**n for term in p.forcing)
    for shared in (False,True):
        src = generate_algebraic_lean(cert,use_shared_library=shared)
        assert 'theorem candidate_step : Sat candidate' in src
        assert 'theorem closed_form' in src
        assert 'sorry' not in src and 'axiom' not in src
        assert ('import Recursolver.LinearUniqueness' in src) is shared
        for i in range(len(p.initial)):
            assert f'theorem candidate_initial_{i}' in src


@pytest.mark.parametrize('change', ['start','factor','multiplicity','weight','injection','dimension','particular','empty','wrong_factor','repeated_factor'])
def test_reject_invalid_metadata(change):
    _,c,_,data = make(CASES[0]); bad = deepcopy(data)
    if change == 'start': bad['start'] = 2
    if change == 'factor': bad['groups'][0]['factor'][-1] = '2'
    if change == 'multiplicity': bad['groups'][0]['multiplicity'] = True
    if change == 'weight': bad['groups'][0]['weights'][0] += ['1']
    if change == 'injection': bad['groups'][0]['weights'][0][0] = 'by sorry'
    if change == 'dimension': bad['groups'][0]['factor'] = ['-1','1']
    if change == 'particular': bad['particular'] = [{'base':'0','polynomial':['1']}]
    if change == 'empty': bad['groups'] = []
    if change == 'wrong_factor': bad['groups'][0]['factor'] = ['-2','-1','1']
    if change == 'repeated_factor': bad['groups'][0]['factor'] = ['1','-2','1']
    with pytest.raises((ValueError, TypeError, ArithmeticError)):
        algebraic_problem(c,bad)


def test_wrong_candidate_not_replaced_by_solver():
    _,c,_,data = make(CASES[0]); bad = deepcopy(data)
    bad['groups'][0]['weights'][0][0] = '2'
    cert = algebraic_problem(c,bad)
    assert cert.problem.initial == (0,1)
    assert evaluate(cert,0) != 0
    assert generate_algebraic_lean(cert) != generate_algebraic_lean(algebraic_problem(c,data))


@pytest.mark.parametrize('code,status',[('pass','passed'),('raise SystemExit(1)','failed'),('print("declaration uses \'sorry\'")','not_verified')])
def test_adapter_process_status(code,status):
    req,_,out,_ = make(CASES[0])
    check = RequestLeanVerifier([sys.executable,'-c',code]).verify_algebraic_request(req,out)
    assert check.status.value == status  # subprocess mock, not Lean
    if status == 'passed':
        assert 'complex-root equivalence is not formalized' in check.log


def test_unavailable_without_mathlib(monkeypatch):
    monkeypatch.setattr('app.services.request_verification._mathlib_project',lambda:(None,None))
    req,_,out,_ = make(CASES[0])
    assert RequestLeanVerifier().verify_algebraic_request(req,out).status.value == 'unavailable'


def test_http_certificate(monkeypatch):
    req,_,_,_ = make(CASES[0])
    def fake(source,command,timeout,*,cwd):
        assert 'powerSums0' in source and 'theorem closed_form' in source
        return {'compiled':True,'has_sorry':False}
    monkeypatch.setattr('app.services.request_verification.run_lean',fake)
    app.dependency_overrides[get_verifier] = lambda: RequestLeanVerifier([sys.executable,'-c','pass'])
    try:
        r = TestClient(app).post('/api/verification/lean',json=req.model_dump(mode='json'))
        assert r.status_code == 200 and r.json()['lean']['status'] == 'passed'
        assert 'power-sum' in r.json()['lean']['log']
    finally:
        app.dependency_overrides.pop(get_verifier,None)


@pytest.mark.skipif(os.environ.get('RECURSOLVER_TEST_REAL_LEAN') != '1', reason='Requires built Mathlib and Lean')
@pytest.mark.parametrize('case', CASES)
def test_real_lean_certificate(case):
    _,c,_,data = make(case)
    cert = algebraic_problem(c,data)
    project,command = _mathlib_project()
    assert command is not None and _shared_library_built(project)
    for shared in (False, True):
        check = run_lean(generate_algebraic_lean(cert,use_shared_library=shared),command,cwd=project)
        assert check == {'compiled':True,'has_sorry':False}
    bad = replace(cert,problem=replace(cert.problem,initial=(cert.problem.initial[0]+1,*cert.problem.initial[1:])))
    check = run_lean(generate_algebraic_lean(bad,use_shared_library=True),command,cwd=project)
    assert check is not None and not check['compiled']
    tampered = deepcopy(data)
    w = tampered['groups'][0]['weights'][0]
    if w: w[0] = str(Fraction(w[0])+1)
    else: w.append('1')
    bad = algebraic_problem(c,tampered)
    check = run_lean(generate_algebraic_lean(bad,use_shared_library=True),command,cwd=project)
    assert check is not None and not check['compiled']
