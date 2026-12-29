"""INT-02–05: adapt exact linear and generating solvers to the M8 raw contract."""

from collections.abc import Mapping
from dataclasses import replace
from typing import Any, cast

from app.core.algebra.polynomial import Polynomial
from app.core.algebra.quadratic import Quadratic
from app.core.algebra.rational import Rational
from app.core.classifier.classifier import Classification, RecurrenceType, classify
from app.core.classifier.exppoly import ExpPoly
from app.core.parser.conditions import split_equations
from app.core.parser.parser import parse
from app.core.parser.validator import process
from app.core.solvers.generating import series, solve_generating
from app.core.solvers.linear import (
    VERIFY_TERMS,
    QuadraticPolynomial,
    QuadraticTerms,
    Scalar,
    evaluate,
    solve_linear,
)
from app.schemas import SolveMethod
from app.schemas.recurrence import RecurrenceRequest
from app.services import algebraic_report
from app.services.asymptotic_solver import solve_asymptotic
from app.services.solver import ComputationLimit, MissingInitialConditions, UnsupportedRecurrence


def _step(kind: str, **data: Any) -> dict[str, Any]:
    return {"kind": kind, "data": data}


def _wire(value: Scalar) -> str | dict[str, str | int]:
    if isinstance(value, Quadratic):
        if value.is_rational():
            return str(value.a)
        return {'a': str(value.a), 'b': str(value.b), 'd': value.d}
    return str(value)


def _root_key(value: Scalar) -> tuple[int, int, Rational, Rational]:
    # Order rational values as before; algebraic values have deterministic field order.
    if isinstance(value, Quadratic):
        return (1, value.d, value.a, value.b)
    return (0, 0, value, Rational(0))


def _expression(terms: ExpPoly | QuadraticTerms) -> list[dict[str, Any]]:
    # Descending roots retain the historic sample presentation.
    entries = cast(Mapping[Scalar, Polynomial | QuadraticPolynomial], terms)
    return [{"coefficient": _wire(q), "power": j, "base": _wire(r)}
            for r, p in sorted(entries.items(), key=lambda item: _root_key(item[0]), reverse=True)
            for j, q in enumerate(cast(tuple[Scalar, ...], p.coeffs)) if not q.is_zero()]


class DispatchSolver:
    is_mock = False

    def solve(self, request: RecurrenceRequest) -> dict[str, Any]:
        try:
            return self._solve(request)
        except ValueError as error:
            # Python 3.11+ may reject conversion of enormous exact integers.
            # Keep parser exceptions and unexpected implementation errors distinct.
            if 'integer string conversion' in str(error):
                raise ComputationLimit('Kết quả chính xác quá lớn để chuyển thành chuỗi.') from error
            raise

    def _solve(self, request: RecurrenceRequest) -> dict[str, Any]:
        head = split_equations(parse(request.recurrence, request.variable))
        source = request.recurrence + ''.join(
            f'; {head.sequence}({i})={v}' for i, v in request.initial_conditions.items())
        problem = process(source, request.variable)
        c = classify(problem)
        if c.kind in (RecurrenceType.DIVIDE_AND_CONQUER, RecurrenceType.AKRA_BAZZI):
            return solve_asymptotic(c, request.method)
        methods = {
            RecurrenceType.LINEAR_HOMOGENEOUS: SolveMethod.CHARACTERISTIC_EQUATION,
            RecurrenceType.LINEAR_NON_HOMOGENEOUS: SolveMethod.UNDETERMINED_COEFFICIENTS,
        }
        method = methods.get(c.kind)
        if method is None:
            raise UnsupportedRecurrence(c.reason or 'Dạng truy hồi chưa được hỗ trợ.')
        if request.method not in (SolveMethod.AUTO, method, SolveMethod.GENERATING_FUNCTION):
            raise UnsupportedRecurrence(f'Phương pháp {request.method.value} chưa hỗ trợ cho dạng truy hồi này.')
        if not problem.initial_conditions:
            raise MissingInitialConditions('Cần nhập điều kiện đầu để giải.')
        if request.method == SolveMethod.GENERATING_FUNCTION:
            return self._generating(c)
        solution = solve_linear(c)
        if solution.status != 'success':
            return algebraic_report.solve(c)
        assert solution.start is not None and c.valid_from is not None
        # Reuse M4's free solution to obtain its particular term, not a second algorithm.
        particular: ExpPoly | QuadraticTerms = {}
        if c.forcing:
            free = solve_linear(replace(c, problem=replace(problem, initial_conditions={}), valid_from=None))
            if free.status != 'success':
                raise UnsupportedRecurrence(free.reason)
            particular = free.terms
        roots = sorted(solution.roots, key=lambda item: _root_key(item[0]), reverse=True)
        names: dict[tuple[Scalar, int], str] = {}
        homogeneous = []
        for r, multiplicity in roots:
            constants = []
            for j in range(multiplicity):
                name = f'C{len(names)+1}'
                names[(r, j)] = name
                constants.append(name)
            homogeneous.append({'root': _wire(r), 'constants': constants})
        equations = [
            {'coefficients': {name: _wire(r**n * Rational(n)**j) for (r,j),name in names.items()},
             'rhs': str(problem.initial_conditions[n] - evaluate(particular, n)), 'index': n}
            for n in range(solution.start, c.valid_from)]
        solution_map = cast(Mapping[Scalar, Polynomial | QuadraticPolynomial], solution.terms)
        particular_map = cast(Mapping[Scalar, Polynomial | QuadraticPolynomial], particular)
        values = {name: _wire((solution_map[r][j] if r in solution_map else Rational(0))
                            - (particular_map[r][j] if r in particular_map else Rational(0)))
                  for (r,j), name in names.items()}
        steps = [
            _step('classification', order=len(c.coefficients), sequence=problem.sequence, variable=problem.variable),
            _step('characteristic_equation', coefficients=[str(q) for q in c.coefficients]),
            _step('roots', roots=[{'value': _wire(r), 'multiplicity': m} for r,m in roots]),
            _step('homogeneous_solution', terms=homogeneous),
        ]
        if c.forcing:
            steps.append(_step('particular_solution', expression=_expression(particular)))
        steps.extend([
            _step('initial_system', equations=equations),
            _step('constants', values=values),
            _step('final_formula', expression=_expression(solution.terms), start=solution.start,
                  exceptions={str(n): str(q) for n,q in sorted(solution.exceptions.items())}),
        ])
        return {'method': c.kind.value, 'steps': steps,
                'verification': {'numeric': {'passed': solution.verified,
                                             'terms_checked': VERIFY_TERMS}}}

    def _generating(self, c: Classification) -> dict[str, Any]:
        g = solve_generating(c)
        if not g.values or g.verified is None:
            raise UnsupportedRecurrence(g.reason or 'Generating function unavailable.')
        # Some M4 cases return a verified rational fraction without a closed form.
        # Check the fraction separately before publishing a coefficient-extraction result.
        fraction_ok = series(g.numerator, g.denominator, len(g.values)) == list(g.values)
        closed = g.status == 'success' and g.verified is True
        if not fraction_ok:
            raise UnsupportedRecurrence('Generating function failed numeric verification.')
        p = c.problem
        exceptions = {str(n): str(v) for n, v in sorted(p.initial_conditions.items()) if n < g.start}
        steps = [
            _step('classification', order=len(c.coefficients), sequence=p.sequence, variable=p.variable,
                  nonhomogeneous=bool(c.forcing)),
            _step('generating_setup', start=g.start, coefficients=[str(q) for q in c.coefficients]),
            _step('generating_fraction', numerator=[str(q) for q in g.numerator.coeffs],
                  denominator=[str(q) for q in g.denominator.coeffs]),
        ]
        if closed and g.partial:
            steps.append(_step('partial_fractions', terms=[{'base': _wire(r), 'power': j, 'coefficient': _wire(a)}
                                                          for r, j, a in g.partial]))
        steps.append(_step('generating_result', expression=_expression(g.terms) if closed else [],
                           closed_form=closed, start=g.start, exceptions=exceptions,
                           numerator=[str(q) for q in g.numerator.coeffs], denominator=[str(q) for q in g.denominator.coeffs],
                           reason='' if closed else (g.reason or 'Closed form not verified; use coefficient extraction.')))
        return {'method': 'GENERATING_FUNCTION', 'steps': steps,
                'verification': {'numeric': {'passed': True, 'terms_checked': VERIFY_TERMS}}}
