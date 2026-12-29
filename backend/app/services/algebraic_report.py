"""Exact root-sum fallback and its M8/M9 adapter, without approximating roots."""
import json
from fractions import Fraction
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from app.core.algebra.rational import Rational
from app.core.classifier.classifier import Classification
from app.core.explanation import (
    Condition,
    ExplanationError,
    Method,
    Report,
    StepKind,
    present_verification,
)
from app.core.explanation.explain import ExplainedStep
from app.core.solvers.linear import VERIFY_TERMS, evaluate
from app.core.solvers.linear_algebraic import solve_algebraic_linear
from app.schemas import (
    RecurrenceType,
    SolutionResult,
    SolutionStep,
    SolveMethod,
    VerificationResult,
)
from app.schemas import StepKind as ResultKind
from app.services.solver import SolverOutput, UnsupportedRecurrence

METHOD = 'ALGEBRAIC_ROOT_SUM'


class _Wire(BaseModel):
    model_config = ConfigDict(extra='forbid', strict=True)


class _Group(_Wire):
    factor: list[str] = Field(min_length=2)
    multiplicity: int = Field(ge=1)
    weights: list[list[str]]


class _Particular(_Wire):
    base: str
    multiplicity: int = Field(ge=0)
    polynomial: list[str]


class _Result(_Wire):
    representation: str
    start: int = Field(ge=0)
    groups: list[_Group] = Field(min_length=1)
    particular: list[_Particular]
    sequence: str = Field(pattern=r'^[A-Za-z][A-Za-z0-9_]*$')
    variable: str = Field(pattern=r'^[a-z]$')
    coefficients: list[str] = Field(min_length=1)
    initial: list[str]
    nonhomogeneous: bool


def solve(c: Classification) -> dict[str, Any]:
    # Bound the fallback separately from the existing explicit-root solver.
    if len(c.coefficients) > 12:
        raise UnsupportedRecurrence('Tổng nghiệm đại số hiện hỗ trợ cấp không quá 12.')
    try:
        solution = solve_algebraic_linear(c)
    except (ValueError, ArithmeticError) as error:
        raise UnsupportedRecurrence(str(error)) from error
    k = len(c.coefficients)
    initial = [c.problem.initial_conditions[solution.start + j] for j in range(k)]
    window = list(initial)
    if any(solution.value(solution.start + j) != q for j, q in enumerate(initial)):
        raise UnsupportedRecurrence('Tổng nghiệm đại số không khớp điều kiện đầu.')
    for n in range(solution.start + k, solution.start + k + VERIFY_TERMS):
        nxt = sum((q * window[-i] for i, q in enumerate(c.coefficients, 1)), Rational(0))
        nxt += evaluate(c.forcing, n)
        if solution.value(n) != nxt:
            raise UnsupportedRecurrence('Tổng nghiệm đại số không khớp truy hồi.')
        window = window[1:] + [nxt]
    data = {**solution.to_dict(), 'sequence': c.problem.sequence, 'variable': c.problem.variable,
            'coefficients': [str(q) for q in c.coefficients], 'initial': [str(q) for q in initial],
            'nonhomogeneous': bool(c.forcing)}
    return {'method': METHOD, 'steps': [{'kind': 'algebraic_result', 'data': data}],
            'verification': {'numeric': {'passed': True, 'terms_checked': VERIFY_TERMS}}}


def _parse(output: SolverOutput) -> _Result:
    try:
        if output.method != METHOD or len(output.steps) != 1 or output.steps[0]['kind'] != 'algebraic_result':
            raise ValueError('Invalid algebraic result')
        data = _Result.model_validate(output.steps[0]['data'])
        k = len(data.coefficients)
        if (data.representation != 'algebraic_root_sum' or len(data.initial) != k
                or sum((len(g.factor) - 1) * g.multiplicity for g in data.groups) != k
                or not Fraction(data.coefficients[-1])
                or any(Fraction(g.factor[-1]) != 1 or len(g.weights) != g.multiplicity
                       or any(len(w) >= len(g.factor) for w in g.weights) for g in data.groups)
                or any(not Fraction(p.base) for p in data.particular)
                or bool(data.particular) != data.nonhomogeneous):
            raise ValueError('Inconsistent algebraic result')
        return data
    except (ValidationError, ValueError, KeyError, TypeError, ZeroDivisionError) as error:
        raise ExplanationError('INVALID_SOLVER_OUTPUT', str(error)) from error


def _poly(values: list[str], var: str, latex: bool) -> str:
    parts: list[str] = []
    for j, value in enumerate(values):
        q = Fraction(value)
        if not q:
            continue
        magnitude = abs(q)
        coefficient = (rf'\frac{{{magnitude.numerator}}}{{{magnitude.denominator}}}'
                       if latex and magnitude.denominator != 1 else str(magnitude))
        power = '' if not j else var if j == 1 else (f'{var}^{{{j}}}' if latex else f'{var}^{j}')
        term = (coefficient if not power or magnitude != 1 else '') + ((' ' if latex else '*') if power and magnitude != 1 else '') + power
        parts.append(('-' if q < 0 else '+' if parts else '') + term)
    return ' '.join(parts) or '0'


def _parts(data: _Result, latex: bool) -> tuple[str, str, str]:
    root = 'r' if data.variable != 'r' else 'z'
    relative = r'\tau' if latex else 'tau'
    groups = []
    for g in data.groups:
        factor = _poly(g.factor, root, latex)
        weights = ' + '.join(f'({_poly(w, root, latex)})' + (f' {relative}^{{{j}}}' if latex else f'*{relative}^{j}')
                             for j, w in enumerate(g.weights))
        if latex:
            groups.append(rf'\sum_{{{factor}=0}}\left({weights}\right){root}^{{{relative}}}')
        else:
            groups.append(f'Sum[{factor}=0](({weights})*{root}^{relative})')
    particular = ' + '.join(f'({_poly(p.polynomial, data.variable, latex)})' +
                            (rf'\left({_poly([p.base], root, True)}\right)^{{{data.variable}}}' if latex
                             else f'*({p.base})^{data.variable}') for p in data.particular)
    return ' + '.join(groups), particular, relative


def report(output: SolverOutput, index_start: int) -> Report:
    data = _parse(output)
    if data.start != index_start:
        raise ExplanationError('INVALID_SOLVER_OUTPUT', 'Root-sum initial window mismatch')
    try:
        homogeneous, particular, relative = _parts(data, True)
        root = 'r' if data.variable != 'r' else 'z'
        name = data.sequence if len(data.sequence) == 1 else r'\mathrm{' + data.sequence.replace('_', r'\_') + '}'
        lhs = f'{name}_{{{data.variable}}}'
        formula = lhs + '=' + homogeneous + (' + ' + particular if particular else '')
        characteristic = _poly([str(-Fraction(v)) for v in reversed(data.coefficients)] + ['1'], root, True)
        factors = ' '.join(rf'\left({_poly(g.factor, root, True)}\right)^{{{g.multiplicity}}}' for g in data.groups)
        rows = [(StepKind.CLASSIFICATION, 'Nhận dạng truy hồi', 'Truy hồi tuyến tính hệ số hằng.', f'k={len(data.coefficients)}'),
                (StepKind.CHARACTERISTIC_EQUATION, 'Phương trình đặc trưng', 'Lập đa thức đặc trưng từ hệ số truy hồi.', characteristic+'=0'),
                (StepKind.ROOTS, 'Nhóm nghiệm đại số', 'Phân tích square-free; mỗi nhân tử xác định tập nghiệm và số bội, không dùng nghiệm gần đúng.', characteristic+'='+factors)]
        if particular:
            rows.append((StepKind.PARTICULAR_SOLUTION, 'Nghiệm riêng', 'Đối chiếu đồng nhất thức đa thức của vế phải.', lhs+'^{(p)}='+particular))
        rows.extend([(StepKind.INITIAL_SYSTEM, 'Điều kiện đầu', 'Lập hệ tuyến tính hữu tỷ bằng tổng lũy thừa nghiệm (đồng nhất thức Newton).',
                      r',\quad '.join(f'{name}_{{{data.start+j}}}={_poly([q],root,True)}' for j,q in enumerate(data.initial))),
                     (StepKind.CONSTANTS, 'Trọng số nghiệm', 'Giải hệ bằng Gauss–Jordan trên Q để tìm các đa thức trọng số.', lhs+'^{(h)}='+homogeneous),
                     (StepKind.FINAL_FORMULA, 'Công thức tổng nghiệm đại số', 'Tổng trên mọi nghiệm phức của từng nhân tử; công thức chính xác, chưa phải chứng minh Lean.',
                      formula+rf',\quad {relative}={data.variable}-{data.start},\quad {data.variable}\ge {data.start}')])
        checks = dict(output.verification or {})
        checks.pop('lean', None)
        return Report(method=Method.LINEAR_NONHOMOGENEOUS if data.nonhomogeneous else Method.LINEAR_HOMOGENEOUS,
                      steps=tuple(ExplainedStep(number=i, kind=kind, title=title, explanation=description, latex=(tex,))
                                  for i,(kind,title,description,tex) in enumerate(rows,1)),
                      conditions=(Condition(text=f'Công thức áp dụng từ chỉ số {data.start}.', checked=True),
                                  Condition(text='Các nhân tử square-free được biểu diễn chính xác trên Q.', checked=False)),
                      verification=present_verification(checks))
    except (ValueError, ZeroDivisionError) as error:
        raise ExplanationError('INVALID_SOLVER_OUTPUT', str(error)) from error


def unpack(output: SolverOutput, rendered: Report) -> SolutionResult:
    from app.services.explanation import numeric_check

    data = _parse(output)
    homogeneous, particular, relative = _parts(data, False)
    kinds = {StepKind.CLASSIFICATION: ResultKind.SETUP, StepKind.ROOTS: ResultKind.ROOTS,
             StepKind.INITIAL_SYSTEM: ResultKind.SOLVE_SYSTEM, StepKind.CONSTANTS: ResultKind.SOLVE_SYSTEM,
             StepKind.FINAL_FORMULA: ResultKind.RESULT}
    steps = [SolutionStep(index=s.number, kind=kinds.get(s.kind, ResultKind.TRANSFORM), title=s.title,
                          latex=s.latex[0], explanation=s.explanation, meta={'source_kind': s.kind.value})
             for s in rendered.steps]
    steps[0].meta['conditions'] = '\n'.join(c.text for c in rendered.conditions)
    steps[-1].meta.update(formula_start=str(data.start), representation=data.representation,
                          exceptions='{}', algebraic_root_sum=json.dumps(data.model_dump()))
    return SolutionResult(recurrence_type=RecurrenceType.LINEAR_NON_HOMOGENEOUS if data.nonhomogeneous else RecurrenceType.LINEAR_HOMOGENEOUS,
                          method=SolveMethod.UNDETERMINED_COEFFICIENTS if data.nonhomogeneous else SolveMethod.CHARACTERISTIC_EQUATION,
                          formula=f'{data.sequence}({data.variable}) = '+homogeneous+(' + '+particular if particular else '')+f'; {relative}={data.variable}-{data.start}',
                          formula_latex=steps[-1].latex, steps=steps,
                          verification=VerificationResult(numeric=numeric_check((output.verification or {}).get('numeric'))))
