"""M1.5 - Tinh hang so va tach dieu kien dau.

Phuong trinh  Ten(k) = v  voi k, v khong chua bien/ham la DIEU KIEN DAU.
Phuong trinh  Ten(<bieu thuc chua bien>) = ...  la CONG THUC TRUY HOI (dung 1).
"""
from __future__ import annotations

from dataclasses import dataclass

from ..algebra.rational import Rational
from .ast import BinOp, Call, Equation, Expr, Neg, Num, Var
from .errors import ParseError

MAX_EXPONENT = 1000
MAX_BITS = 10_000  # chan so khong lo kieu (2^1000)^1000


def is_constant(e: Expr) -> bool:
    if isinstance(e, Num):
        return True
    if isinstance(e, Neg):
        return is_constant(e.operand)
    if isinstance(e, BinOp):
        return is_constant(e.left) and is_constant(e.right)
    return False  # Var, Call


def _bits(q: Rational) -> int:
    return max(q.num.bit_length(), q.den.bit_length())


def eval_constant(e: Expr) -> Rational:
    """Gia tri chinh xac cua bieu thuc hang. Loi -> ParseError."""
    if isinstance(e, Num):
        result = e.value
    elif isinstance(e, Neg):
        result = -eval_constant(e.operand)
    elif isinstance(e, BinOp):
        x, y = eval_constant(e.left), eval_constant(e.right)
        if e.op == "+":
            result = x + y
        elif e.op == "-":
            result = x - y
        elif e.op == "*":
            result = x * y
        elif e.op == "/":
            if y.is_zero():
                raise ParseError("chia cho 0", e.pos)
            result = x / y
        else:
            if not y.is_integer():
                raise ParseError("so mu hang phai la so nguyen", e.pos)
            if abs(y.num) > MAX_EXPONENT or _bits(x) * abs(y.num) > MAX_BITS:
                raise ParseError("so mu qua lon", e.pos)
            if x.is_zero() and y.num < 0:
                raise ParseError("chia cho 0 (0 mu am)", e.pos)
            result = x ** y.num
    else:
        raise ParseError("cho nay phai la mot hang so", e.pos)
    if _bits(result) > MAX_BITS:
        raise ParseError("hang so qua lon", e.pos)
    return result


@dataclass(frozen=True)
class SplitResult:
    sequence: str
    recurrence: Equation
    initial_conditions: dict[int, Rational]  # chi so tang dan
    condition_pos: dict[int, int]  # vi tri de bao loi


def split_equations(equations: list[Equation]) -> SplitResult:
    recurrences: list[Equation] = []
    conditions: list[tuple[Call, Equation]] = []
    for eq in equations:
        lhs = eq.lhs
        if not isinstance(lhs, Call):
            raise ParseError("ve trai phai co dang a(n) hoac a(0)", lhs.pos)
        if is_constant(lhs.arg):
            conditions.append((lhs, eq))
        else:
            recurrences.append(eq)

    if not recurrences:
        raise ParseError("thieu cong thuc truy hoi", 0)
    if len(recurrences) > 1:
        raise ParseError("chi nhap mot cong thuc truy hoi", recurrences[1].lhs.pos)
    head = recurrences[0].lhs
    assert isinstance(head, Call)

    values: dict[int, Rational] = {}
    positions: dict[int, int] = {}
    for lhs, eq in conditions:
        if lhs.name != head.name:
            raise ParseError(f"dieu kien dau phai dung ten day {head.name!r}", lhs.pos)
        index = eval_constant(lhs.arg)
        if not index.is_integer() or index.num < 0:
            raise ParseError("chi so dieu kien dau phai la so nguyen >= 0", lhs.pos)
        value = eval_constant(eq.rhs)
        if index.num in values and values[index.num] != value:
            raise ParseError(f"hai gia tri khac nhau cho {head.name}({index})", lhs.pos)
        values[index.num] = value
        positions[index.num] = lhs.pos
    return SplitResult(head.name, recurrences[0], dict(sorted(values.items())), positions)
