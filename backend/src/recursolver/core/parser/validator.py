"""M1.6 - Validator va diem vao cua M1: process().

Ket qua luon o dang  seq(n) = rhs  (ve trai a(n+h) duoc doi bien n -> n-h).
Moi tham chieu seq(a*n + c) thoa: (a = 1, c nguyen am) hoac (0 < a < 1).
Validator KHONG phan loai (M2) va KHONG rut gon he so (M4-bridge).
"""
from __future__ import annotations

from dataclasses import dataclass

from ..algebra.rational import Rational
from .ast import BinOp, Call, Expr, Neg, Num, Var
from .conditions import MAX_EXPONENT, eval_constant, is_constant, split_equations
from .errors import ParseError
from .parser import parse

MAX_ORDER = 100
FUNCTIONS = frozenset({"log"})

Linear = tuple[Rational, Rational]  # (a, c) cua a*n + c


@dataclass(frozen=True)
class ValidatedRecurrence:
    sequence: str
    variable: str
    rhs: Expr
    references: tuple[Linear, ...]  # cac doi so khac nhau cua seq o ve phai
    order: int | None  # do tre lon nhat; None neu co tham chieu dang chia nho
    initial_conditions: dict[int, Rational]


def process(source: str, variable: str = "n") -> ValidatedRecurrence:
    """Chuoi nguoi dung -> truy hoi da kiem tra. Moi loi nhap la ParseError."""
    parts = split_equations(parse(source, variable))
    head = parts.recurrence.lhs
    assert isinstance(head, Call)
    name = parts.sequence
    if name == variable or name in FUNCTIONS:
        raise ParseError(f"khong dung {name!r} lam ten day", head.pos)

    lhs = _linear(head.arg, variable)
    if lhs is None or lhs[0] != 1 or not lhs[1].is_integer():
        raise ParseError(f"ve trai phai la {name}({variable}) hoac {name}({variable}+h)", head.pos)
    shift = lhs[1].num
    if abs(shift) > MAX_ORDER:
        raise ParseError("do dich o ve trai qua lon", head.pos)
    rhs = parts.recurrence.rhs
    if shift:
        rhs = _substitute(rhs, variable, shift)

    refs: dict[Linear, int] = {}  # (a, c) -> vi tri
    _check(rhs, name, variable, refs)
    if not refs:
        raise ParseError(f"ve phai khong chua {name}(...) nen khong phai truy hoi", parts.recurrence.pos)

    for (a, c), pos in refs.items():
        if a == 1:
            if not (c.is_integer() and c < 0):
                raise ParseError(f"{name}(...) o ve phai phai lui chi so, vd {name}({variable}-1)", pos)
            if -c.num > MAX_ORDER:
                raise ParseError(f"cap truy hoi qua {MAX_ORDER}", pos)
        elif not 0 < a < 1:
            raise ParseError(f"doi so cua {name} phai nho hon {variable}", pos)

    order = None
    conditions = parts.initial_conditions
    if all(a == 1 for a, _ in refs):
        order = max(-c.num for _, c in refs)
        if conditions:  # khong nhap gi -> chi can nghiem tong quat
            keys = list(conditions)
            if len(keys) != order or keys[-1] - keys[0] != order - 1:
                raise ParseError(
                    f"truy hoi cap {order} can dung {order} dieu kien dau o chi so lien tiep",
                    parts.condition_pos[keys[0]],
                )
    return ValidatedRecurrence(name, variable, rhs, tuple(sorted(refs)), order, conditions)


def _linear(e: Expr, variable: str) -> Linear | None:
    """(a, c) neu e = a*n + c, nguoc lai None."""
    zero = Rational(0)
    if is_constant(e):
        return zero, eval_constant(e)
    if isinstance(e, Var):
        return (Rational(1), zero) if e.name == variable else None
    if isinstance(e, Neg):
        u = _linear(e.operand, variable)
        return None if u is None else (-u[0], -u[1])
    if not isinstance(e, BinOp):
        return None
    u, v = _linear(e.left, variable), _linear(e.right, variable)
    if u is None or v is None:
        return None
    if e.op == "+":
        return u[0] + v[0], u[1] + v[1]
    if e.op == "-":
        return u[0] - v[0], u[1] - v[1]
    if e.op == "*":
        if u[0].is_zero():
            return u[1] * v[0], u[1] * v[1]
        if v[0].is_zero():
            return v[1] * u[0], v[1] * u[1]
    if e.op == "/" and v[0].is_zero():
        if v[1].is_zero():
            raise ParseError("chia cho 0", e.pos)
        return u[0] / v[1], u[1] / v[1]
    return None


def _substitute(e: Expr, variable: str, shift: int) -> Expr:
    """Thay n bang n - shift."""
    if isinstance(e, Var) and e.name == variable:
        op = "-" if shift > 0 else "+"
        return BinOp(op, e, Num(Rational(abs(shift)), e.pos), e.pos)
    if isinstance(e, Neg):
        return Neg(_substitute(e.operand, variable, shift), e.pos)
    if isinstance(e, BinOp):
        return BinOp(e.op, _substitute(e.left, variable, shift),
                     _substitute(e.right, variable, shift), e.pos)
    if isinstance(e, Call):
        return Call(e.name, _substitute(e.arg, variable, shift), e.pos)
    return e


def _check(e: Expr, name: str, variable: str, refs: dict[Linear, int]) -> None:
    """Duyet ve phai: chan ten la, chia cho 0, so qua lon; thu thap tham chieu."""
    if is_constant(e):
        eval_constant(e)
    elif isinstance(e, Var):
        if e.name != variable:
            raise ParseError(f"khong hieu ten {e.name!r}", e.pos)
    elif isinstance(e, Neg):
        _check(e.operand, name, variable, refs)
    elif isinstance(e, BinOp):
        _check(e.left, name, variable, refs)
        _check(e.right, name, variable, refs)
        if is_constant(e.right):
            y = eval_constant(e.right)
            if e.op == "/" and y.is_zero():
                raise ParseError("chia cho 0", e.pos)
            if e.op == "^" and abs(y.num) > MAX_EXPONENT * y.den:
                raise ParseError("so mu qua lon", e.pos)
    elif isinstance(e, Call):
        if e.name == name:
            form = _linear(e.arg, variable)
            if form is None:
                raise ParseError(f"doi so cua {name} phai co dang a*{variable}+c", e.pos)
            refs.setdefault(form, e.pos)
        elif e.name in FUNCTIONS:
            _check(e.arg, name, variable, refs)
        else:
            raise ParseError(f"ham hoac day la {e.name!r}", e.pos)
