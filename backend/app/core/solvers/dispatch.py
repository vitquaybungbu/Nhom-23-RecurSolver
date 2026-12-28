"""M4 unified entry point. No symbolic-library solver is called here."""
from dataclasses import dataclass, replace
from fractions import Fraction
from typing import Callable

from ..algebra.rational import Rational
from ..classifier.classifier import Classification, RecurrenceType
from ..parser.ast import BinOp, Call, Expr, Neg, Var
from ..parser.conditions import eval_constant, is_constant
from .akra_bazzi import AkraBazziResult, solve_akra_bazzi
from .generating_coefficients import compile_generating_coefficients
from .generating_function import GeneratingFunctionResult, solve_generating_function
from .linear import Solution, solve_linear, evaluate
from .linear_algebraic import AlgebraicLinearSolution, solve_algebraic_linear
from .master import MasterResult, solve_master, MasterNotApplicable

LINEAR = {RecurrenceType.LINEAR_HOMOGENEOUS, RecurrenceType.LINEAR_NON_HOMOGENEOUS}
DIVIDE = {RecurrenceType.DIVIDE_AND_CONQUER, RecurrenceType.AKRA_BAZZI}


@dataclass(frozen=True)
class DispatchResult:
    method: str
    result: Solution | AlgebraicLinearSolution | GeneratingFunctionResult | MasterResult | AkraBazziResult
    numeric: dict[str, int | bool] | None = None


def _check(c: Classification, value: Callable[[int], Rational]) -> dict[str, int | bool]:
    """Compare to independent forward iteration; count only actual comparisons."""
    assert c.valid_from is not None
    k = len(c.coefficients)
    start = c.valid_from - k
    given = c.problem.initial_conditions
    terms = [given[start + i] for i in range(k)]
    stop = max(c.valid_from + 100, max(given) + 1)
    for n in range(c.valid_from, stop):
        terms.append(sum((coef * terms[-i] for i, coef in enumerate(c.coefficients, 1)), Rational(0))
                     + evaluate(c.forcing, n))
        if n in given and terms[-1] != given[n]:
            raise ValueError(f"Dieu kien dau tai {n} mau thuan voi truy hoi")
    for i, expected in enumerate(terms):
        if value(start + i) != expected:
            return {"passed": False, "terms_checked": i + 1}
    return {"passed": True, "terms_checked": len(terms)}


def _frac(x: Rational) -> Fraction:
    return Fraction(x.num, x.den)


def _monomial(e: Expr, variable: str) -> tuple[Fraction, Fraction, Fraction]:
    """Strict subset: c*n^k*log(n)^q; reject unsupported syntax."""
    if is_constant(e):
        return _frac(eval_constant(e)), Fraction(0), Fraction(0)
    if isinstance(e, Var) and e.name == variable:
        return Fraction(1), Fraction(1), Fraction(0)
    if isinstance(e, Call) and e.name == "log" and isinstance(e.arg, Var) and e.arg.name == variable:
        return Fraction(1), Fraction(0), Fraction(1)
    if isinstance(e, Neg):
        c, k, q = _monomial(e.operand, variable)
        return -c, k, q
    if isinstance(e, BinOp):
        if e.op in ("*", "/"):
            a, k, q = _monomial(e.left, variable)
            b, l, p = _monomial(e.right, variable)
            if e.op == "*":
                return a*b, k+l, q+p
            if b == 0:
                raise ValueError("Chia cho 0")
            return a/b, k-l, q-p
        if e.op == "^" and is_constant(e.right):
            a, k, q = _monomial(e.left, variable)
            exponent = _frac(eval_constant(e.right))
            if a == 1:
                return a, k*exponent, q*exponent
            if exponent.denominator == 1 and abs(exponent) <= 1000:
                return a**exponent.numerator, k*exponent, q*exponent
    raise ValueError("Chi ho tro tong c*n^k*log(n)^q cho chia de tri")


def _growth_terms(e: Expr, variable: str, scale: Fraction):
    if isinstance(e, Neg):
        yield from _growth_terms(e.operand, variable, -scale)
    elif isinstance(e, BinOp) and e.op in ("+", "-"):
        yield from _growth_terms(e.left, variable, scale)
        yield from _growth_terms(e.right, variable, scale if e.op == "+" else -scale)
    else:
        a, k, q = _monomial(e, variable)
        yield (scale*a, k, q)


def dispatch(c: Classification, method: str = "AUTO") -> DispatchResult:
    """Dispatch classified problems; explicit methods never silently change.

    AUTO uses rational roots first, then exact algebraic root sums; Master
    falls back to Akra-Bazzi only when Master is not applicable.
    """
    if c.kind in LINEAR:
        default = ("CHARACTERISTIC_EQUATION" if not c.forcing else "UNDETERMINED_COEFFICIENTS")
        if method not in ("AUTO", default, "GENERATING_FUNCTION"):
            raise ValueError("Phuong phap khong phu hop truy hoi tuyen tinh")
        k = len(c.coefficients)
        given = c.problem.initial_conditions
        if not k or c.problem.order != k or c.valid_from is None or len(given) < k:
            raise ValueError("Can du k dieu kien dau va bac truy hoi nhat quan")
        start = c.valid_from - k
        if start < 0 or sorted(given) != list(range(start, start + len(given))):
            raise ValueError("Dieu kien dau phai lien tiep")
        if method == "GENERATING_FUNCTION":
            # GF expects exactly k initial values; validate additional values separately.
            bare = replace(c, problem=replace(c.problem, initial_conditions={n: given[n] for n in range(start, start+k)}))
            gf = solve_generating_function(bare)
            if gf.status != "success":
                raise ValueError(gf.reason)
            return DispatchResult(method, gf, _check(c, compile_generating_coefficients(gf).value))
        solution = solve_linear(c)
        if solution.status == "success" and solution.start is not None:
            return DispatchResult(default, solution, _check(c, solution.value))
        # Root-sum works both for non-rational roots and for large rational-root searches.
        algebraic = solve_algebraic_linear(c)
        return DispatchResult(default, algebraic, _check(c, algebraic.value))
    if c.kind in DIVIDE:
        if method not in ("AUTO", "MASTER_THEOREM", "AKRA_BAZZI"):
            raise ValueError("Phuong phap khong phu hop chia de tri")
        if any(offset != 0 for _, offset in c.branches):
            raise ValueError("Chua ho tro dich chi so trong nhanh chia de tri")
        branches = [(_frac(a), _frac(b)) for (b, _), a in c.branches.items()]
        terms = [term for scale, e in c.forcing_terms for term in _growth_terms(e, c.problem.variable, _frac(scale))]
        if method == "MASTER_THEOREM" and len(branches) != 1:
            raise ValueError("Master can dung mot nhanh")
        if method == "MASTER_THEOREM" or (method == "AUTO" and c.kind is RecurrenceType.DIVIDE_AND_CONQUER):
            a, b = branches[0]
            try:
                return DispatchResult("MASTER_THEOREM", solve_master(a, 1/b, terms))
            except MasterNotApplicable:
                if method != "AUTO":
                    raise
        return DispatchResult("AKRA_BAZZI", solve_akra_bazzi(branches, terms))
    raise ValueError(c.reason or "Truy hoi chua ho tro")
