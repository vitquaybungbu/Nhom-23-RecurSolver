"""INT-06: adapt classified divide-and-conquer problems to M4.4/M4.5.

Only exact rational polynomial/log-power cost expressions are normalized here.
The theorem implementations remain in M4, not in the API adapter.
"""

from fractions import Fraction as Q
from typing import Any

from app.core.classifier.classifier import Classification, RecurrenceType
from app.core.parser.ast import BinOp, Call, Expr, Neg, Var
from app.core.parser.conditions import eval_constant, is_constant
from app.core.solvers.akra_bazzi import AkraBazziResult, solve_akra_bazzi
from app.core.solvers.akra_exponent import AkraBazziInputError, AkraBazziNotApplicable
from app.core.solvers.master import (
    MasterInputError,
    MasterNotApplicable,
    MasterResult,
    solve_master,
)
from app.schemas import SolveMethod
from app.services.solver import MasterUnavailable, UnsupportedRecurrence


def _q(value: object) -> Q:
    return Q(str(value))


def _checked(terms: dict[tuple[Q, Q], Q]) -> dict[tuple[Q, Q], Q]:
    terms = {powers: c for powers, c in terms.items() if c}
    if len(terms) > 20 or any(abs(x.numerator) > 10**6 or x.denominator > 10**6
                             for powers, c in terms.items() for x in (*powers, c)):
        raise UnsupportedRecurrence('Chi phí vượt giới hạn chuẩn hóa đa thức/logarit.')
    return terms


def _cost(expr: Expr, variable: str) -> dict[tuple[Q, Q], Q]:
    """Map (power of n, power of log n) -> coefficient, with bounded expansion."""
    if is_constant(expr):
        return _checked({(Q(0), Q(0)): _q(eval_constant(expr))})
    if isinstance(expr, Var) and expr.name == variable:
        return {(Q(1), Q(0)): Q(1)}
    if isinstance(expr, Call) and expr.name == 'log' and isinstance(expr.arg, Var) and expr.arg.name == variable:
        return {(Q(0), Q(1)): Q(1)}
    if isinstance(expr, Neg):
        return {k: -v for k, v in _cost(expr.operand, variable).items()}
    if isinstance(expr, BinOp):
        left = _cost(expr.left, variable)
        if expr.op == '^' and is_constant(expr.right) and len(left) == 1:
            exponent = _q(eval_constant(expr.right))
            (k, p), c = next(iter(left.items()))
            if abs(exponent.numerator) <= 1000 and exponent.denominator <= 1000:
                if c == 1:
                    return _checked({(k*exponent, p*exponent): Q(1)})
                if exponent.denominator == 1 and abs(exponent.numerator) <= 20:
                    return _checked({(k*exponent, p*exponent): c**int(exponent)})
        elif expr.op in '+-*/':
            right = _cost(expr.right, variable)
            result = dict(left) if expr.op in '+-' else {}
            if expr.op in '+-':
                for powers, c in right.items():
                    result[powers] = result.get(powers, Q(0)) + (c if expr.op == '+' else -c)
                return _checked(result)
            if expr.op == '*':
                for (k,p), c in left.items():
                    for (l,q), d in right.items():
                        powers = (k+l, p+q)
                        result[powers] = result.get(powers, Q(0)) + c*d
                return _checked(result)
            if len(right) == 1:
                (l,q), d = next(iter(right.items()))
                return _checked({(k-l,p-q): c/d for (k,p),c in left.items()})
    raise UnsupportedRecurrence('Chi phí phải là tổng c*n^k*log(n)^p với hệ số và số mũ hữu tỷ; không hỗ trợ dạng này.')


def solve_asymptotic(c: Classification, requested: SolveMethod) -> dict[str, Any]:
    if requested not in (SolveMethod.AUTO, SolveMethod.MASTER_THEOREM, SolveMethod.AKRA_BAZZI):
        raise UnsupportedRecurrence('Phương pháp này không áp dụng cho truy hồi chia để trị.')
    if any(v <= 0 for v in c.problem.initial_conditions.values()):
        raise UnsupportedRecurrence('Điều kiện cơ sở nếu được cung cấp phải dương (giả thiết Theta(1)).')
    costs: dict[tuple[Q, Q], Q] = {}
    for scale, expr in c.forcing_terms:
        for powers, coefficient in _cost(expr, c.problem.variable).items():
            costs[powers] = costs.get(powers, Q(0)) + _q(scale)*coefficient
        costs = _checked(costs)
    terms = [(coef, k, p) for (k,p),coef in costs.items()]
    branches = [(_q(coef), _q(slope)) for (slope, _), coef in c.branches.items()]
    master_shape = c.kind is RecurrenceType.DIVIDE_AND_CONQUER
    fallback = ''
    result: MasterResult | AkraBazziResult
    try:
        if requested == SolveMethod.MASTER_THEOREM and not master_shape:
            raise MasterUnavailable('Master cần một kích thước con, hệ số >= 1 và không dịch chỉ số.', 'branch_shape')
        if master_shape and requested != SolveMethod.AKRA_BAZZI:
            a, b = branches[0]
            try:
                result = solve_master(a, 1/b, terms)
            except MasterNotApplicable as error:
                if requested == SolveMethod.AUTO and error.reason == 'log_gap':
                    fallback = error.message
                    result = solve_akra_bazzi(branches, terms)
                else:
                    raise MasterUnavailable(error.message, error.reason) from error
        else:
            result = solve_akra_bazzi(branches, terms)
    except (MasterInputError, AkraBazziInputError, AkraBazziNotApplicable) as error:
        raise UnsupportedRecurrence(str(error)) from error
    data = result.to_dict()
    # M4 uses canonical T(n); do not conflate an input variable named p with Akra's exponent p.
    setup = data['steps'][0]
    if (c.problem.sequence, c.problem.variable) != ('T', 'n'):
        setup['explanation'] = f'Đặt T(n) = {c.problem.sequence}({c.problem.variable}) theo ký hiệu chuẩn của định lý. ' + setup['explanation']
    if any(not offset.is_zero() for _, offset in c.branches):
        shifts = ', '.join(f'b={slope}, h={offset}, a={coef}' for (slope,offset),coef in c.branches.items())
        setup['explanation'] += f' Nhánh gốc: {shifts}. Công thức ở bước này bỏ độ lệch h hằng khi phân tích tiệm cận, không phải đẳng thức truy hồi gốc.'
        setup['meta']['branch_offsets'] = shifts
    if fallback:
        setup['explanation'] = 'AUTO chuyển Master sang Akra–Bazzi: ' + fallback + ' ' + setup['explanation']
        setup['meta']['auto_fallback'] = 'log_gap'
    setup['meta']['conditions'] += '; điều kiện cơ sở dương và bị chặn bởi hằng số được giả thiết, không phải chứng minh từ dữ liệu hữu hạn.'
    data['recurrence_type'] = c.kind.value
    return {'method': data['method'], 'steps': [{'kind': 'asymptotic_result', 'data': data}]}
