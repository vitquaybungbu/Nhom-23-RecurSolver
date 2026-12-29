"""Validate a request-bound raw solver result (including exported JSON).

Exit 0: finite exact comparison passed; 1: invalid/mismatch; 2: outside
numeric checking scope. This is not a formal proof or a check of every
intermediate derivation. The reference sequence is evaluated from the input
AST, not from the solver's coefficients or verification flags.
"""
import json
import sys
from fractions import Fraction as Q
from math import comb
from pathlib import Path

from app.core.algebra.quadratic import Quadratic, RadicandTooLarge
from app.core.algebra.rational import Rational
from app.core.classifier.classifier import RecurrenceType, classify
from app.core.explanation.exact import components
from app.core.parser.ast import BinOp, Call, Neg, Num, Var
from app.core.parser.conditions import split_equations
from app.core.parser.parser import parse
from app.core.parser.validator import process
from app.core.solvers.linear import sum_exact
from app.schemas.recurrence import RecurrenceRequest
from app.services.explanation import explain
from app.services.solver import SolverOutput

COUNT = 100
LINEAR = {RecurrenceType.LINEAR_HOMOGENEOUS, RecurrenceType.LINEAR_NON_HOMOGENEOUS}
THEOREMS = {'MASTER_THEOREM', 'AKRA_BAZZI'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def _q(r):
    return Q(str(r))


def _rat(q):
    return Rational(q.numerator, q.denominator)


def _exact(value):
    a, b, d = components(value)
    return Quadratic(_rat(a), _rat(b), d) if b else _rat(a)


def _eval_ast(expr, n, values, problem):
    if isinstance(expr, Num):
        return _q(expr.value)
    if isinstance(expr, Var) and expr.name == problem.variable:
        return Q(n)
    if isinstance(expr, Neg):
        return -_eval_ast(expr.operand, n, values, problem)
    if isinstance(expr, Call) and expr.name == problem.sequence:
        index = _eval_ast(expr.arg, n, values, problem)
        require(index.denominator == 1 and index in values, 'Invalid reference index')
        return values[int(index)]
    if isinstance(expr, BinOp):
        a = _eval_ast(expr.left, n, values, problem)
        b = _eval_ast(expr.right, n, values, problem)
        if expr.op == '+': return a + b
        if expr.op == '-': return a - b
        if expr.op == '*': return a * b
        if expr.op == '/': return a / b
        if expr.op == '^':
            require(b.denominator == 1 and abs(b) <= 10000, 'Exponent outside checker limits')
            return a ** int(b)
    raise ValueError('Unsupported AST expression in numeric checker')


def _formula(expression, n, partial=False):
    return sum_exact(_exact(t['coefficient']) * _exact(t['base']) ** n *
                     (comb(n+t['power']-1, t['power']-1) if partial else n**t['power'])
                     for t in expression)


def verify(request, raw, count=COUNT):
    """Return (report, number compared); None means structural check only."""
    output = SolverOutput.model_validate(raw)
    report = explain(raw, request.index_start)
    head = split_equations(parse(request.recurrence, request.variable))
    problem = process(request.recurrence + ''.join(
        f'; {head.sequence}({i})={v}' for i,v in request.initial_conditions.items()), request.variable)
    c = classify(problem)
    generating = output.method == 'GENERATING_FUNCTION'
    if output.method in THEOREMS:
        require(c.kind in {RecurrenceType.DIVIDE_AND_CONQUER, RecurrenceType.AKRA_BAZZI},
                'Theorem result does not match the input recurrence type')
        require(request.method.value in {'AUTO', output.method}, 'Wrong requested method')
        require(output.steps[0]['data']['recurrence_type'] == c.kind.value, 'Wrong recurrence type')
        return report, None
    require(c.kind in LINEAR and c.valid_from is not None, 'Expected linear recurrence with initial conditions')
    expected_method = ('CHARACTERISTIC_EQUATION' if c.kind is RecurrenceType.LINEAR_HOMOGENEOUS
                       else 'UNDETERMINED_COEFFICIENTS')
    require(output.method == ('GENERATING_FUNCTION' if generating else c.kind.value), 'Wrong output method')
    require(request.method.value in {'AUTO', 'GENERATING_FUNCTION' if generating else expected_method}, 'Wrong requested method')
    data = {step['kind']: step['data'] for step in output.steps}
    classification = data['classification']
    require(classification['order'] == len(c.coefficients), 'Wrong recurrence order')
    require(classification.get('sequence','a') == problem.sequence and classification.get('variable','n') == problem.variable,
            'Wrong sequence name or index variable')
    coefficients = data['generating_setup' if generating else 'characteristic_equation']['coefficients']
    require(list(map(Q, coefficients)) == list(map(_q, c.coefficients)), 'Coefficients differ from original request')
    if generating:
        require(bool(classification.get('nonhomogeneous')) == bool(c.forcing), 'Wrong forcing classification')
    final = data['generating_result' if generating else 'final_formula']
    start = c.valid_from - len(c.coefficients)
    require(final.get('start', request.index_start) == start, 'Incorrect formula start')
    values = {i:_q(v) for i,v in problem.initial_conditions.items()}
    exceptions = {str(i):v for i,v in values.items() if i < start}
    require({i:Q(v) for i,v in final.get('exceptions',{}).items()} == exceptions, 'Incorrect exceptional initial terms')
    for n in range(c.valid_from, c.valid_from + count):
        values[n] = _eval_ast(problem.rhs, n, values, problem)
    if generating:
        numerator, denominator = (list(map(Q, final[key])) for key in ('numerator','denominator'))
        require(bool(denominator) and denominator[0] == 1, 'Invalid generating denominator')
        series = []
        for n in range(start, c.valid_from+count):
            m = n-start
            value = (numerator[m] if m < len(numerator) else Q(0)) - sum(
                denominator[j]*series[m-j] for j in range(1,min(m,len(denominator)-1)+1))
            require(value == values[n], f'Generating fraction mismatch at n={n}')
            series.append(value)
            if 'partial_fractions' in data:
                require(_formula(data['partial_fractions']['terms'], m, partial=True) == _rat(value),
                        f'Partial fractions mismatch at n={n}')
    if not generating or final['closed_form']:
        for n in range(start, c.valid_from+count):
            require(_formula(final['expression'], n) == _rat(values[n]), f'Formula mismatch at n={n}')
    return report, len(values)


def check(path: str) -> int:
    try:
        content = json.loads(Path(path).read_text(encoding='utf-8-sig'))
        request = RecurrenceRequest.model_validate(content['request'])
        report, checked = verify(request, content['output'])
        if 'report' in content:
            require(content['report'] == report.model_dump(mode='json'), 'Exported report differs from raw output')
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError, RadicandTooLarge) as error:
        print(f'[ERROR] {type(error).__name__}: {error}')
        return 1
    if checked is None:
        print('[UNVERIFIED] Theorem report structure checked; no independent asymptotic proof.')
        return 2
    print(f'[OK] Exact comparison of {checked} terms (including initial window); not a proof.')
    return 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) != 2:
        sys.exit('Usage: python check_solver.py file.json')
    sys.exit(check(sys.argv[1]))
