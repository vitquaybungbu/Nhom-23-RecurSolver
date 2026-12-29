"""Port M7 root-sum regression cases from main to the current raw contract."""
import os
from copy import deepcopy
from fractions import Fraction

import pytest

from app.core.verification.algebraic_proof import (
    algebraic_problem,
    generate_algebraic_lean,
    power_sum_seed,
)
from app.core.verification.lean_runner import run_lean
from app.schemas.recurrence import RecurrenceRequest
from app.services import algebraic_report
from app.services.request_verification import _classification, mathlib_project, shared_library_built

CASES = [
    ('a(n)=a(n-1)+a(n-2)', [0, 1], 0),
    ('a(n)=-a(n-2)', [0, 1], 0),
    ('a(n)=-2*a(n-2)-a(n-4)', [1, 2, 3, 4], 0),
    ('a(n)=2*a(n-2)+n*2^n', [0, 0], 0),
    ('a(n)=a(n-1)+a(n-2)', [2, 3], 3),
    ('a(n)=a(n-1)+a(n-5)', [1, 2, 3, 4, 5], 0),
    ('a(n)=1/2*a(n-2)', ['1/3', '2/3'], 0),
    ('a(n)=2*a(n-1)-a(n-2)+2*a(n-3)', [1, 2, 3], 0),
]


def make(case):
    source, initial, start = case
    req = RecurrenceRequest(recurrence=source, index_start=start,
                            initial_conditions={str(start+i): str(v) for i,v in enumerate(initial)})
    c = _classification(req)
    data = algebraic_report.solve(c)['steps'][0]['data']
    return c, data


def evaluate(cert, t):
    total = Fraction(0)
    for g in cert.groups:
        d = len(g.factor)-1
        state = list(power_sum_seed(g.factor))
        for _ in range(t):
            state = state[1:] + [-sum((g.factor[i]*state[i] for i in range(d)), Fraction(0))]
        total += sum((q*t**j*state[i] for j,w in enumerate(g.weights) for i,q in enumerate(w)), Fraction(0))
    n = cert.problem.start+t
    return total + sum((u.coefficient*n**u.power*u.base**n for u in cert.problem.candidate), Fraction(0))


@pytest.mark.parametrize('case', CASES)
def test_actual_certificate(case):
    c, data = make(case)
    cert = algebraic_problem(c, data)
    p = cert.problem
    values = [evaluate(cert,t) for t in range(30)]
    assert tuple(values[:len(p.initial)]) == p.initial
    for t in range(len(p.initial),30):
        n = p.start+t
        assert values[t] == sum(q*values[t-i] for i,q in enumerate(p.coefficients,1)) + sum(u.coefficient*n**u.power*u.base**n for u in p.forcing)
    for shared in (False,True):
        source = generate_algebraic_lean(cert, use_shared_library=shared)
        assert 'theorem candidate_step : Sat candidate' in source
        assert 'theorem closed_form' in source
        assert 'sorry' not in source and 'axiom' not in source
        assert ('import Recursolver.LinearUniqueness' in source) is shared


@pytest.mark.parametrize('change', ['start','factor','multiplicity','weight','injection','dimension','particular','empty','wrong_factor','repeated_factor'])
def test_reject_invalid_metadata(change):
    c, data = make(CASES[0])
    bad = deepcopy(data)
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


def test_wrong_candidate_not_replaced():
    c, data = make(CASES[0])
    good = algebraic_problem(c,data)
    data['groups'][0]['weights'][0][0] = '2'
    bad = algebraic_problem(c,data)
    assert bad.problem.initial == good.problem.initial
    assert evaluate(bad,0) != good.problem.initial[0]
    assert generate_algebraic_lean(bad) != generate_algebraic_lean(good)


@pytest.mark.skipif(os.environ.get('RECURSOLVER_TEST_REAL_LEAN') != '1', reason='Requires built Mathlib')
@pytest.mark.parametrize('case', [CASES[0], CASES[4], CASES[5]])
def test_real_root_sum_rejects_tampering(case):
    c, data = make(case)
    project, command = mathlib_project()
    assert command is not None and shared_library_built(project)
    cert = algebraic_problem(c,data)
    assert run_lean(generate_algebraic_lean(cert,use_shared_library=True),command,cwd=project) == {'compiled':True,'has_sorry':False}
    weights = data['groups'][0]['weights'][0]
    if weights:
        weights[0] = str(Fraction(weights[0])+1)
    else:
        weights.append('1')
    bad = algebraic_problem(c,data)
    result = run_lean(generate_algebraic_lean(bad,use_shared_library=True),command,cwd=project)
    assert result is not None and not result['compiled']
