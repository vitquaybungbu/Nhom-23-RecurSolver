"""CP03–04 integration contract; actual Lean compilation is opt-in."""
import os
from fractions import Fraction

import pytest

from app.core.verification.algebraic_proof import algebraic_expression, power_sum_seed
from app.core.verification.generating_proof import coefficients, generating_problem
from app.core.verification.lean_runner import run_lean
from app.core.verification.request_proof import proof_problem
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver
from app.services.request_verification import (
    RequestLeanVerifier,
    _classification,
    extended_sources,
    mathlib_project,
    shared_library_built,
)
from app.services.solver import SolverOutput


def make(source, initial, method='AUTO', start=0):
    req = RecurrenceRequest(recurrence=source, initial_conditions=initial,
                            method=method, index_start=start)
    return req, SolverOutput.model_validate(DispatchSolver().solve(req))


CASES = [
    ('a(n)=a(n-1)+a(n-2)', {'0':'0','1':'1'}, 'AUTO', 0),
    ('a(n)=-a(n-2)', {'0':'1','1':'0'}, 'AUTO', 0),
    ('a(n)=a(n-1)+a(n-2)', {'3':'2','4':'3'}, 'AUTO', 3),
    ('a(n)=a(n-1)+a(n-2)', {'0':'0','1':'1'}, 'GENERATING_FUNCTION', 0),
    ('a(n)=2*a(n-1)+1', {'0':'0'}, 'GENERATING_FUNCTION', 0),
    ('a(n)=2*a(n-1)', {'3':'8'}, 'GENERATING_FUNCTION', 3),
    ('a(n)=a(n-2)+a(n-3)', {'0':'0','1':'1','2':'1'}, 'AUTO', 0),
    ('a(n)=a(n-2)+a(n-3)+n', {'3':'0','4':'1','5':'1'}, 'AUTO', 3),
]


@pytest.mark.parametrize('case', CASES)
def test_source_from_current_wire(case):
    req, output = make(*case)
    sources = extended_sources(req, output, True)
    assert sources and all('theorem closed_form' in src and 'sorry' not in src for src in sources)
    if output.method == 'GENERATING_FUNCTION':
        assert 'theorem gf_zero_tail' in sources[0]
        assert len(sources) == 1 + int(output.steps[-1]['data']['closed_form'])
    else:
        assert 'def powerSums0' in sources[0]


def test_fibonacci_trace():
    req, output = make(*CASES[0])
    c = _classification(req)
    final = output.steps[-1]['data']
    p = proof_problem(c, c.kind.value, [{'kind':'final_formula','data':{**final,'expression':[]}}])
    cert = algebraic_expression(p, final['expression'])
    group = cert.groups[0]
    assert group.factor == (Fraction(-1), Fraction(-1), Fraction(1))
    assert power_sum_seed(group.factor) == (Fraction(2), Fraction(1))
    assert group.weights == ((Fraction(-1,5), Fraction(2,5)),)


def test_missing_conjugate_rejected():
    req, output = make(*CASES[0])
    output.steps[-1]['data']['expression'].pop()
    with pytest.raises(ValueError):
        extended_sources(req, output, True)


def test_fraction_mismatch_rejected():
    req, output = make(*CASES[3])
    output.steps[-1]['data']['numerator'] = ['99']
    with pytest.raises(ValueError):
        extended_sources(req, output, True)


def test_root_sum_factor_tampering_rejected():
    req, output = make(*CASES[6])
    assert output.method == 'ALGEBRAIC_ROOT_SUM'
    output.steps[0]['data']['groups'][0]['factor'][0] = '99'
    with pytest.raises(ValueError):
        extended_sources(req, output, True)


def test_root_sum_weights_bound_to_candidate():
    req, output = make(*CASES[6])
    before = extended_sources(req, output, True)
    output.steps[0]['data']['groups'][0]['weights'][0][0] = '99'
    assert before != extended_sources(req, output, True)


def test_gf_expansion():
    req, output = make(*CASES[3])
    final = output.steps[-1]['data']
    c = _classification(req)
    p = proof_problem(c, c.kind.value, [{'kind':'final_formula','data':{**final,'expression':[]}}])
    assert coefficients(generating_problem(p, final), 8) == (0,1,1,2,3,5,8,13)


def test_gf_closed_formula_also_requires_compilation(monkeypatch, tmp_path):
    req, output = make(*CASES[3])
    monkeypatch.setattr('app.services.request_verification.mathlib_project', lambda: (tmp_path, ['fake']))
    monkeypatch.setattr('app.services.request_verification.shared_library_built', lambda _: True)
    monkeypatch.delenv('RECURSOLVER_LEAN', raising=False)
    seen = []
    def fake(source, *args, **kwargs):
        seen.append(source)
        return {'compiled':len(seen)==1, 'has_sorry':False}
    monkeypatch.setattr('app.services.request_verification.run_lean', fake)
    assert RequestLeanVerifier().verify_request(req, output) == {'compiled':False,'has_sorry':False}
    assert len(seen) == 2


@pytest.mark.skipif(os.environ.get('RECURSOLVER_TEST_REAL_LEAN') != '1', reason='Requires built Lean library')
@pytest.mark.parametrize('case', CASES)
def test_real_lean(case):
    req, output = make(*case)
    project, command = mathlib_project()
    assert command is not None and shared_library_built(project)
    for source in extended_sources(req, output, True):
        assert run_lean(source, command, cwd=project) == {'compiled':True,'has_sorry':False}
