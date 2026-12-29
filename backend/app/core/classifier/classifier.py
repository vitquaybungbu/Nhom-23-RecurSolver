"""M2 - Nhan dang loai truy hoi.

Tach rhs = sum_ref h_ref * seq(ref) + sum (he_so * bieu_thuc_khong_chua_day),
h_ref hang; sau do:
    moi ref lui chi so     -> LINEAR_HOMOGENEOUS / LINEAR_NON_HOMOGENEOUS
    moi ref chia nho       -> DIVIDE_AND_CONQUER (1 ref a*n, he so >= 1)
                              AKRA_BAZZI (con lai, he so > 0)
    khac                   -> UNSUPPORTED (kem ly do)
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from ..algebra.polynomial import Polynomial
from ..algebra.rational import Rational
from ..parser.ast import BinOp, Call, Expr, Neg
from ..parser.validator import Linear, ValidatedRecurrence, process
from .exppoly import ExpPoly, add, constant_value, to_exppoly


class RecurrenceType(Enum):
    LINEAR_HOMOGENEOUS = "LINEAR_HOMOGENEOUS"
    LINEAR_NON_HOMOGENEOUS = "LINEAR_NON_HOMOGENEOUS"
    DIVIDE_AND_CONQUER = "DIVIDE_AND_CONQUER"
    AKRA_BAZZI = "AKRA_BAZZI"
    UNSUPPORTED = "UNSUPPORTED"


@dataclass(frozen=True)
class Classification:
    kind: RecurrenceType
    problem: ValidatedRecurrence
    reason: str = ""  # chi co khi UNSUPPORTED
    # Tuyen tinh: (c1, ..., ck), ck != 0
    coefficients: tuple[Rational, ...] = ()
    forcing: ExpPoly = field(default_factory=dict)  # {s: P_s}; {} = thuan nhat
    # Truy hoi dung voi n >= valid_from; None neu khong co dieu kien dau
    valid_from: int | None = None
    # Chia de tri: {(a, c): he so} va phan ngoai g(n) = sum he_so * bieu_thuc
    branches: dict[Linear, Rational] = field(default_factory=dict)
    forcing_terms: tuple[tuple[Rational, Expr], ...] = ()

    def characteristic_polynomial(self) -> Polynomial:
        """chi(r) = r^k - c1 r^(k-1) - ... - ck (monic)."""
        if not self.coefficients:
            raise ValueError("chi co voi truy hoi tuyen tinh")
        return Polynomial([-c for c in reversed(self.coefficients)] + [Rational(1)])


class _Unsupported(Exception):
    pass


Terms = list[tuple[Rational, Expr]]


def _has_ref(e: Expr, name: str) -> bool:
    if isinstance(e, Call):
        return e.name == name or _has_ref(e.arg, name)
    if isinstance(e, Neg):
        return _has_ref(e.operand, name)
    if isinstance(e, BinOp):
        return _has_ref(e.left, name) or _has_ref(e.right, name)
    return False


class _Decomposer:
    def __init__(self, problem: ValidatedRecurrence) -> None:
        self.name = problem.sequence
        self.variable = problem.variable
        self.branches: dict[Linear, Rational] = {}
        self.terms: Terms = []

    def walk(self, e: Expr, scale: Rational) -> None:
        """Cong scale*e vao branches/terms."""
        if not _has_ref(e, self.name):
            self.terms.append((scale, e))
        elif isinstance(e, Call) and e.name == self.name:
            form = self.form(e.arg)
            self.branches[form] = self.branches.get(form, Rational(0)) + scale
        elif isinstance(e, Neg):
            self.walk(e.operand, -scale)
        elif isinstance(e, BinOp) and e.op in "+-":
            self.walk(e.left, scale)
            self.walk(e.right, scale if e.op == "+" else -scale)
        elif isinstance(e, BinOp) and e.op in "*/":
            inner, factor = e.left, e.right
            if e.op == "*" and not _has_ref(inner, self.name):
                inner, factor = factor, inner
            if _has_ref(factor, self.name):
                raise _Unsupported("khong tuyen tinh (nhan/chia giua cac so hang cua day)")
            u = to_exppoly(factor, self.variable)
            c = None if u is None else constant_value(u)
            if c is None:
                raise _Unsupported("he so cua day khong phai hang so")
            if e.op == "/":
                if c.is_zero():
                    raise _Unsupported("chia cho bieu thuc bang 0")
                c = c.inverse()
            self.walk(inner, scale * c)
        else:
            raise _Unsupported("khong tuyen tinh (day nam trong luy thua hoac ham)")

    def form(self, arg: Expr) -> Linear:
        """(a, c) cua doi so; M1 da bao dam doi so co dang a*n + c."""
        u = to_exppoly(arg, self.variable)
        if u is None or any(s != 1 or p.degree > 1 for s, p in u.items()):
            raise _Unsupported("doi so cua day qua phuc tap")
        p = u.get(Rational(1), Polynomial())
        return p[1], p[0]


def classify(problem: ValidatedRecurrence) -> Classification:
    d = _Decomposer(problem)
    try:
        d.walk(problem.rhs, Rational(1))
        branches = {f: c for f, c in d.branches.items() if not c.is_zero()}
        if not branches:
            raise _Unsupported("cac so hang cua day triet tieu het")
        if problem.order is not None:
            return _linear_case(problem, branches, d.terms)
        return _divide_case(problem, branches, tuple(d.terms))
    except _Unsupported as error:
        return Classification(RecurrenceType.UNSUPPORTED, problem, reason=str(error))


def _linear_case(problem: ValidatedRecurrence, branches: dict[Linear, Rational],
                 terms: Terms) -> Classification:
    lags = {-c.num: h for (_, c), h in branches.items()}
    coefficients = tuple(lags.get(i, Rational(0)) for i in range(1, max(lags) + 1))

    forcing: ExpPoly = {}
    for scale, e in terms:
        u = to_exppoly(e, problem.variable)
        if u is None:
            raise _Unsupported("ve phai khong co dang tong cac P(n)*s^n")
        forcing = add(forcing, u, scale)

    # Cap co the giam (0*a(n-2)) nhung moc bat dau van theo cap da nhap.
    valid_from = None
    if problem.initial_conditions:
        assert problem.order is not None
        valid_from = min(problem.initial_conditions) + problem.order
    kind = (RecurrenceType.LINEAR_NON_HOMOGENEOUS if forcing
            else RecurrenceType.LINEAR_HOMOGENEOUS)
    return Classification(kind, problem, coefficients=coefficients, forcing=forcing,
                          valid_from=valid_from)


def _divide_case(problem: ValidatedRecurrence, branches: dict[Linear, Rational],
                 terms: tuple[tuple[Rational, Expr], ...]) -> Classification:
    if any(a == 1 for a, _ in branches):
        raise _Unsupported("tron truy hoi lui chi so va chia de tri")
    if any(h < 0 for h in branches.values()):
        raise _Unsupported("chia de tri can he so duong")
    kind = RecurrenceType.AKRA_BAZZI
    if len(branches) == 1:
        ((_, c), h), = branches.items()
        if c.is_zero() and h >= 1:
            kind = RecurrenceType.DIVIDE_AND_CONQUER
    return Classification(kind, problem, branches=branches, forcing_terms=terms)


def classify_source(source: str, variable: str = "n") -> Classification:
    """M1 + M2. Loi nhap -> ParseError."""
    return classify(process(source, variable))
