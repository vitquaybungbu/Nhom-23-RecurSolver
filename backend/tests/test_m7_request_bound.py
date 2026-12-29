"""Python contract tests plus opt-in actual Lean compilation."""
import os
import sys
from copy import deepcopy
from dataclasses import replace
from fractions import Fraction

import pytest
from fastapi.testclient import TestClient

from app.api.verification import get_verifier
from app.core.algebra.rational import Rational
from app.core.classifier.classifier import classify
from app.core.parser.validator import process
from app.core.verification.lean_runner import run_lean
from app.core.verification.request_proof import (
    generate_core_lean,
    generate_request_lean,
    proof_problem,
)
from app.main import app
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver
from app.services.request_verification import RequestLeanVerifier, mathlib_project, request_problem
from app.services.solver import SolverOutput

CASES = [
    ('a(n)=5*a(n-1)-6*a(n-2)', {'0':'1','1':'4'}, 0),
    ('a(n)=4*a(n-1)-4*a(n-2)', {'0':'1','1':'4'}, 0),
    ('a(n)=1/2*a(n-1)', {'0':'3/4'}, 0),
    ('a(n)=2*a(n-1)+1', {'0':'0'}, 0),
    ('a(n)=2*a(n-1)+n*2^n', {'0':'1'}, 0),
    ('a(n)=2*a(n-1)', {'3':'8'}, 3),
    ('a(n)=a(n-1)', {'0':'0'}, 0),
    ('a(n)=-2*a(n-1)', {'0':'1'}, 0),
]


def make(case):
    source, initial, start = case
    req = RecurrenceRequest(recurrence=source, initial_conditions=initial, index_start=start)
    raw = DispatchSolver().solve(req)
    output = SolverOutput.model_validate(raw)
    c = classify(replace(process(source), initial_conditions={int(i): Rational.from_str(v) for i,v in initial.items()}))
    return req, output, c


@pytest.mark.parametrize('case', CASES)
def test_build_actual_m4_certificate(case):
    req, output, c = make(case)
    p = request_problem(req, output)
    source = generate_request_lean(p)
    assert 'import Mathlib' in source
    assert 'theorem candidate_step : Sat candidate' in source
    assert 'theorem closed_form' in source and 'sorry' not in source and 'axiom' not in source
    assert len(p.initial) == len(req.initial_conditions)
    assert p == proof_problem(c, output.method, output.steps)
    assert p.start == req.index_start
    assert p.initial == tuple(Fraction(v) for v in req.initial_conditions.values())
    for i in range(len(p.initial)):
        assert f'theorem candidate_initial_{i}' in source
    # Independently compare the emitted polynomial-exponential terms to the recurrence.
    def ev(terms, n):
        return sum((t.coefficient * n**t.power * t.base**n for t in terms), Fraction(0))
    for i, v in enumerate(p.initial):
        assert ev(p.candidate, p.start+i) == v
    for n in range(p.start+len(p.coefficients), p.start+20):
        assert ev(p.candidate,n) == sum(c*ev(p.candidate,n-i) for i,c in enumerate(p.coefficients,1)) + ev(p.forcing,n)


def test_request_not_solver_metadata():
    _req, output, c = make(CASES[0])
    before = proof_problem(c, output.method, output.steps)
    wrong = deepcopy(output.steps)
    for step in wrong:
        if step['kind'] == 'characteristic_equation':
            step['data']['coefficients'] = ['99', '88']
        if step['kind'] == 'initial_system':
            step['data']['equations'][0]['rhs'] = '999'
    assert proof_problem(c, output.method, wrong) == before
    wrong[-1]['data']['expression'][0]['coefficient'] = '999'
    after = proof_problem(c, output.method, wrong)
    assert after.initial == before.initial and after.coefficients == before.coefficients
    assert after.candidate != before.candidate
    assert '999 : ℚ' in generate_request_lean(after)


@pytest.mark.parametrize('bad', ['by sorry', '1/0', 1.5, True])
def test_reject_untrusted_term(bad):
    _, output, c = make(CASES[0])
    output.steps[-1]['data']['expression'][0]['coefficient'] = bad
    with pytest.raises((ValueError, TypeError, ZeroDivisionError)):
        proof_problem(c, output.method, output.steps)


def test_core_path_uses_request():
    _, output, c = make(CASES[0])
    assert 'theorem closed_form' in generate_core_lean(proof_problem(c, output.method, output.steps))


def test_duplicate_final_rejected():
    _, output, c = make(CASES[0])
    with pytest.raises(ValueError):
        proof_problem(c, output.method, output.steps + [output.steps[-1]])


@pytest.mark.parametrize('code,status', [('pass','passed'),('raise SystemExit(1)','failed'),("print(\"declaration uses 'sorry'\")",'not_verified')])
def test_adapter_process_status(code,status):
    req, output, _ = make(CASES[2])
    result = RequestLeanVerifier([sys.executable,'-c',code]).verify_request(req, output)
    assert result == {'compiled': status != 'failed', 'has_sorry': status == 'not_verified'}


def test_adapter_missing_lean(monkeypatch):
    monkeypatch.setattr('app.services.request_verification.mathlib_project',lambda: (None,None))
    monkeypatch.setattr('app.services.request_verification.find_lean',lambda: None)
    req, output, _ = make(CASES[0])
    assert RequestLeanVerifier().verify_request(req,output) is None


def test_http_rational_nonhomogeneous():
    req, _, _ = make(CASES[3])
    app.dependency_overrides[get_verifier] = lambda: RequestLeanVerifier([sys.executable,'-c','pass'])
    try:
        r = TestClient(app).post('/api/verification/lean',json=req.model_dump(mode='json'))
        assert r.status_code == 200, r.text
        assert r.json()['lean']['status'] == 'passed'  # fake subprocess, NOT a Lean proof
    finally:
        app.dependency_overrides.pop(get_verifier,None)


@pytest.mark.skipif(os.environ.get('RECURSOLVER_TEST_REAL_LEAN') != '1', reason='Requires built Mathlib and Lean')
@pytest.mark.parametrize('case', CASES)
def test_real_lean_accepts_and_rejects(case):
    _, output, c = make(case)
    project, command = mathlib_project()
    assert command is not None, 'Build Mathlib first'
    p = proof_problem(c, output.method, output.steps)
    assert run_lean(generate_request_lean(p), command, cwd=project) == {'compiled':True,'has_sorry':False}
    # A different initial value makes the candidate certificate invalid.
    wrong = replace(p, initial=(p.initial[0]+1,*p.initial[1:]))
    rejected = run_lean(generate_request_lean(wrong), command, cwd=project)
    assert rejected is not None and rejected['compiled'] is False
    from app.core.verification.request_proof import Term
    wrong = replace(p, candidate=(*p.candidate, Term(Fraction(1), 0, Fraction(1))))
    rejected = run_lean(generate_request_lean(wrong), command, cwd=project)
    assert rejected is not None and rejected['compiled'] is False


def test_request_adapter_ignores_false_solver_metadata():
    req, output, _ = make(CASES[0])
    before = request_problem(req, output)
    for step in output.steps:
        if step['kind'] == 'characteristic_equation':
            step['data']['coefficients'] = ['99', '88']
        elif step['kind'] == 'initial_system':
            step['data']['equations'][0]['rhs'] = '999'
    assert request_problem(req, output) == before
    output.steps[-1]['data']['expression'][0]['coefficient'] = '999'
    after = request_problem(req, output)
    assert after.candidate != before.candidate
    assert after.coefficients == before.coefficients and after.initial == before.initial


@pytest.mark.parametrize('field,value', [('start', 1), ('exceptions', {'0': '999'})])
def test_reject_mismatched_domain(field, value):
    req, output, _ = make(CASES[0])
    output.steps[-1]['data'][field] = value
    with pytest.raises(ValueError):
        request_problem(req, output)


@pytest.mark.parametrize('case', CASES)
def test_shared_proof_generation(case):
    req, output, _ = make(case)
    p = request_problem(req, output)
    source = generate_request_lean(p, use_shared_library=True)
    assert 'import Recursolver.LinearUniqueness' in source
    assert f'RecurSolver.window_unique (k := {len(p.coefficients)})' in source
    assert 'theorem candidate_step : Sat candidate' in source
    assert 'theorem closed_form' in source
    assert 'sorry' not in source and 'axiom' not in source


@pytest.mark.parametrize('case', CASES)
@pytest.mark.skipif(os.environ.get('RECURSOLVER_TEST_REAL_LEAN') != '1', reason='Requires built Lean library')
def test_real_shared_proof(case):
    from app.services.request_verification import shared_library_built
    req, output, _ = make(case)
    project, command = mathlib_project()
    assert command is not None and shared_library_built(project)
    p = request_problem(req, output)
    def run(problem):
        return run_lean(generate_request_lean(problem, use_shared_library=True), command, cwd=project)
    assert run(p) == {'compiled': True, 'has_sorry': False}
    wrong = replace(p, initial=(p.initial[0] + 1, *p.initial[1:]))
    result = run(wrong)
    assert result is not None and not result['compiled']
    from app.core.verification.request_proof import Term
    wrong = replace(p, candidate=(*p.candidate, Term(Fraction(1), 0, Fraction(1))))
    result = run(wrong)
    assert result is not None and not result['compiled']


def test_explicit_missing_lean_overrides_lake(monkeypatch, tmp_path):
    monkeypatch.setenv('RECURSOLVER_LEAN', 'missing-lean')
    monkeypatch.setattr('app.services.request_verification.mathlib_project',
                        lambda: (tmp_path, ['lake', 'env', 'lean']))
    monkeypatch.setattr('app.services.request_verification.find_lean', lambda: None)
    req, output, _ = make(CASES[0])
    assert RequestLeanVerifier().verify_request(req, output) is None


def test_unbound_verifier_fails_closed():
    _, output, _ = make(CASES[0])
    assert RequestLeanVerifier([sys.executable, '-c', 'pass']).verify(output) is None


def test_default_api_binds_real_request(monkeypatch, tmp_path):
    monkeypatch.delenv('RECURSOLVER_LEAN', raising=False)
    monkeypatch.setattr('app.services.request_verification.mathlib_project',
                        lambda: (tmp_path, ['lake', 'env', 'lean']))
    library = tmp_path / '.lake/build/lib/lean/Recursolver/LinearUniqueness.olean'
    library.parent.mkdir(parents=True)
    library.touch()
    seen = []
    def fake_run(source, command, timeout, *, cwd):
        assert 'import Recursolver.LinearUniqueness' in source
        assert cwd == tmp_path
        seen.append(source)
        return {'compiled': True, 'has_sorry': False}
    monkeypatch.setattr('app.services.request_verification.run_lean', fake_run)
    for case in (CASES[2], CASES[3], CASES[5]):
        req, output, _ = make(case)
        r = TestClient(app).post('/api/verification/lean', json=req.model_dump(mode='json'))
        assert r.status_code == 200, r.text
        assert r.json()['lean']['status'] == 'passed'  # simulated compiler only
        assert seen[-1] == generate_request_lean(request_problem(req, output), use_shared_library=True)
    assert len(seen) == 3


@pytest.mark.parametrize('source,initial,method', [
    ('a(n)=a(n-1)+a(n-2)', {'0':'0','1':'1'}, 'AUTO'),
    ('a(n)=2*a(n-1)', {'0':'1'}, 'GENERATING_FUNCTION'),
])
def test_extended_proofs_require_mathlib_or_explicit_command(monkeypatch, source, initial, method):
    req = RecurrenceRequest(recurrence=source, initial_conditions=initial, method=method)
    output = SolverOutput.model_validate(DispatchSolver().solve(req))
    monkeypatch.setattr('app.services.request_verification.mathlib_project', lambda: (None, None))
    monkeypatch.setattr('app.services.request_verification.find_lean', lambda: None)
    monkeypatch.delenv('RECURSOLVER_LEAN', raising=False)
    def never(*args, **kwargs):
        pytest.fail('missing Mathlib must not invoke Lean')
    monkeypatch.setattr('app.services.request_verification.run_lean', never)
    assert RequestLeanVerifier().verify_request(req, output) is None
