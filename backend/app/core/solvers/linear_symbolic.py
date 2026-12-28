"""M4.1-M4.3: bo giai tuyen tinh cho nghiem dac trung dai so (vo ti/phuc).

Nhan he so Rational cua project, dung SymPy de bieu dien nghiem dai so chinh xac.
Khong chuyen sang float. Ho tro nghiem boi va forcing P(n)*s**n.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import sympy as sp

from ..algebra.rational import Rational
from ..classifier.classifier import Classification


@dataclass(frozen=True)
class SymbolicLinearSolution:
    expression: sp.Expr
    roots: tuple[tuple[sp.Expr, int], ...]
    start: int
    verified: bool
    formula: str
    particular: sp.Expr
    initial_equations: tuple[str, ...]
    initial_equations_latex: tuple[str, ...]
    constants: tuple[str, ...]
    constants_latex: tuple[str, ...]
    roots_latex: tuple[str, ...]
    formula_latex: str
    particular_latex: str


def _q(value: Rational | int) -> sp.Rational:
    if isinstance(value, int):
        return sp.Integer(value)
    return sp.Rational(value.num, value.den)


def _polynomial_expr(poly: Any, n: sp.Symbol) -> sp.Expr:
    return sp.Add(*[_q(coef) * n**i for i, coef in enumerate(poly.coeffs)]) if poly.coeffs else sp.Integer(0)


def _forcing_particular(c: Classification, n: sp.Symbol, characteristic: sp.Expr) -> sp.Expr:
    """Laplace-style undetermined coefficients over exact algebraic extensions."""
    k = len(c.coefficients)
    result = sp.Integer(0)
    for base, polynomial in c.forcing.items():
        s = _q(base)
        r_symbol = sp.Symbol('r')
        remaining = sp.Poly(characteristic, r_symbol)
        multiplicity = 0
        factor = sp.Poly(r_symbol - s, r_symbol, domain='QQ')
        while remaining.degree() > 0:
            quotient, remainder = sp.div(remaining, factor)
            if not remainder.is_zero:
                break
            multiplicity += 1
            remaining = quotient
        degree = polynomial.degree
        coeffs = sp.symbols(f"q0:{degree + 1}")
        qpoly = sum(coeffs[j] * n**j for j in range(degree + 1))
        trial = n**int(multiplicity) * qpoly * s**n
        operator = sp.expand(trial - sum(_q(coef) * trial.subs(n, n-i) for i, coef in enumerate(c.coefficients, 1)))
        target = _polynomial_expr(polynomial, n) * s**n
        # Cancel s**n; polynomial identity in n determines q coefficients.
        residual = sp.cancel((operator - target) / (s**n))
        equations = sp.Poly(sp.expand(residual), n).all_coeffs()
        solved = sp.solve(equations, coeffs, dict=True)
        if not solved:
            raise ValueError(f"Khong tim duoc nghiem rieng cho forcing co so {base}")
        result += trial.subs(solved[0])
    return sp.simplify(result)


def solve_linear_symbolic(c: Classification, verify_terms: int = 100) -> SymbolicLinearSolution:
    if not c.coefficients:
        raise ValueError("Thieu he so truy hoi tuyen tinh")
    if c.valid_from is None or not c.problem.initial_conditions:
        raise ValueError("Can dieu kien dau lien tiep de xac dinh cac hang so")

    n, r = sp.symbols('n r')
    k = len(c.coefficients)
    characteristic = sp.expand(r**k - sum(_q(coef) * r**(k-i) for i, coef in enumerate(c.coefficients, 1)))
    poly = sp.Poly(characteristic, r, domain='QQ')
    roots = tuple((root, int(mult)) for root, mult in poly.all_roots(multiple=False))
    if len(roots) == 0:
        raise ValueError("Khong tim duoc nghiem cua phuong trinh dac trung")

    particular = _forcing_particular(c, n, characteristic)
    basis = [n**j * root**n for root, mult in roots for j in range(mult)]
    constants = sp.symbols(f"C1:{len(basis)+1}")
    start = c.valid_from - k
    indices = list(range(start, c.valid_from))
    given = c.problem.initial_conditions
    equations = [sp.Eq(sum(constants[i] * basis[i].subs(n, idx) for i in range(len(basis))) + particular.subs(n, idx), _q(given[idx])) for idx in indices]
    solved = sp.solve(equations, constants, dict=True)
    if not solved:
        raise ValueError("He dieu kien dau suy bien hoac khong tuong thich")
    expression = sp.simplify(particular + sum(constants[i] * basis[i] for i in range(len(basis))).subs(solved[0]))
    for index, value in given.items():
        if sp.simplify(expression.subs(n, index) - _q(value)) != 0:
            raise ValueError(f"Dieu kien dau tai {index} mau thuan voi cong thuc truy hoi")

    # Verify recurrence exactly for a finite forward window. simplify() is exact, not floating-point.
    checked = True
    for idx in range(c.valid_from, c.valid_from + verify_terms):
        lhs = sp.simplify(expression.subs(n, idx))
        rhs = sum(_q(coef) * expression.subs(n, idx-i) for i, coef in enumerate(c.coefficients, 1))
        forcing = sum(_polynomial_expr(p, n).subs(n, idx) * _q(base)**idx for base, p in c.forcing.items())
        if sp.simplify(lhs - rhs - forcing) != 0:
            checked = False
            break

    root_lines = tuple((sp.sstr(root), mult) for root, mult in roots)
    equation_lines = tuple(sp.sstr(eq) for eq in equations)
    equation_latex = tuple(sp.latex(eq) for eq in equations)
    return SymbolicLinearSolution(
        expression=expression, roots=roots, start=start, verified=checked,
        formula=sp.sstr(expression), particular=sp.sstr(particular),
        initial_equations=equation_lines,
        initial_equations_latex=equation_latex,
        constants=tuple(sp.sstr(solved[0][constant]) for constant in constants),
        constants_latex=tuple(sp.latex(solved[0][constant]) for constant in constants),
        roots_latex=tuple(sp.latex(root) for root, _ in roots),
        formula_latex=sp.latex(expression),
        particular_latex=sp.latex(particular),
    )
