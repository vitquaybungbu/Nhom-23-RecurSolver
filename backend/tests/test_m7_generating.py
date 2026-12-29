"""Port M7 generating-fraction tests to the integrated certificate contract."""
import os
from dataclasses import replace
from fractions import Fraction

import pytest

from app.core.algebra.polynomial import Polynomial
from app.core.algebra.rational import Rational
from app.core.solvers.generating_coefficients import compile_fraction
from app.core.verification.generating_proof import (
    coefficients,
    generate_generating_lean,
    generating_problem,
)
from app.core.verification.lean_runner import run_lean
from app.core.verification.request_proof import proof_problem
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver
from app.services.request_verification import _classification, mathlib_project, shared_library_built

CASES = [
    ('a(n)=a(n-1)+a(n-2)', [0,1], 0),
    ('a(n)=-a(n-2)', [0,1], 0),
    ('a(n)=2*a(n-1)+3^n', [1], 0),
    ('a(n)=a(n-1)+n', [0], 0),
    ('a(n)=a(n-1)+(n+1)*2^n+3^n', [0], 0),
    ('a(n)=2*a(n-1)+3^n', [1], 5),
    ('a(n)=1/2*a(n-1)-1/3*a(n-2)', ['1/3','2/3'], 0),
    ('a(n)=a(n-1)+a(n-2)', [2,3], 3),
    ('a(n)=2*a(n-1)+n*2^n', [1], 0),
]


def make(case):
    source, initial, start = case
    req = RecurrenceRequest(recurrence=source, index_start=start, method='GENERATING_FUNCTION',
                            initial_conditions={str(start+i): str(v) for i,v in enumerate(initial)})
    c = _classification(req)
    data = DispatchSolver().solve(req)['steps'][-1]['data']
    p = proof_problem(c,c.kind.value,[{'kind':'final_formula','data':{**data,'expression':[]}}])
    return p, data


@pytest.mark.parametrize('case', CASES)
def test_coefficients_match_fiduccia_and_request(case):
    p, data = make(case)
    cert = generating_problem(p,data)
    values = coefficients(cert,50)
    evaluator = compile_fraction(Polynomial(Rational.from_str(v) for v in data['numerator']),
                                 Polynomial(Rational.from_str(v) for v in data['denominator']),p.start)
    assert values == tuple(Fraction(str(evaluator.value(p.start+i))) for i in range(50))
    assert values[:len(p.initial)] == p.initial
    for i in range(len(p.initial),len(values)):
        n = p.start+i
        assert values[i] == sum(q*values[i-j] for j,q in enumerate(p.coefficients,1)) + sum(t.coefficient*n**t.power*t.base**n for t in p.forcing)
    source = generate_generating_lean(cert)
    assert 'theorem gf_zero_tail' in source and 'theorem residual_zero' in source and 'theorem closed_form' in source
    assert 'sorry' not in source and 'axiom' not in source


@pytest.mark.parametrize('key,value', [
    ('start',1), ('start',True), ('denominator',[]), ('denominator',['0','1']),
    ('denominator',['1','0']), ('numerator',['by sorry']), ('numerator',['1']*11),
    ('denominator',['1']*12), ('numerator',[True]), ('numerator',['1/0']),
    ('representation','wrong'), ('numerator',['1'+'0'*50]),
])
def test_invalid_metadata(key,value):
    p,data = make(CASES[0])
    data[key] = value
    with pytest.raises((ValueError, TypeError, ArithmeticError)):
        generating_problem(p,data)


def test_wrong_fraction_is_not_replaced():
    p,data = make(CASES[0])
    good = generating_problem(p,data)
    data['numerator'][0] = '1'
    bad = generating_problem(p,data)
    assert coefficients(bad,2) != good.problem.initial
    assert generate_generating_lean(bad) != generate_generating_lean(good)


def test_scaled_fraction():
    p,data = make(CASES[0])
    good = generating_problem(p,data)
    for key in ('numerator','denominator'):
        data[key] = [str(3*Fraction(v)) for v in data[key]]
    assert coefficients(generating_problem(p,data),40) == coefficients(good,40)


def test_polynomial_only_representation():
    p,data = make(CASES[0])
    data.update(numerator=['1','2','3'], denominator=['1'])
    cert = generating_problem(p,data)
    assert cert.feedback == (0,0,0)
    assert coefficients(cert,6) == (1,2,3,0,0,0)
    assert 'exact residual_recurrence n' in generate_generating_lean(cert)


@pytest.mark.skipif(os.environ.get('RECURSOLVER_TEST_REAL_LEAN') != '1', reason='Requires built Mathlib')
@pytest.mark.parametrize('case', [CASES[0], CASES[2], CASES[5]])
def test_real_fraction_rejects_tampering(case):
    p,data = make(case)
    cert = generating_problem(p,data)
    project,command = mathlib_project()
    assert command is not None and shared_library_built(project)
    assert run_lean(generate_generating_lean(cert),command,cwd=project) == {'compiled':True,'has_sorry':False}
    bad = replace(cert,numerator=(cert.numerator[0]+1,*cert.numerator[1:]) if cert.numerator else (Fraction(1),))
    result = run_lean(generate_generating_lean(bad),command,cwd=project)
    assert result is not None and not result['compiled']
