"""M2.6 - Dua ve phai khong chua day ve dang  sum_s P_s(n) * s^n.

Bieu dien: {s: P_s} voi s huu ti khac 0, P_s da thuc khac 0 (M3). {} la ham 0.
Cac ham s^n * P(n) voi s khac nhau doc lap tuyen tinh nen bieu dien la duy nhat.
Tra ve None khi bieu thuc khong thuoc dang nay (hoac qua lon de xu ly).
"""
from __future__ import annotations

from ..algebra.polynomial import Polynomial
from ..algebra.rational import Rational
from ..parser.ast import BinOp, Expr, Neg, Num, Var
from ..parser.conditions import MAX_BITS, MAX_EXPONENT
from ..parser.errors import ParseError

MAX_DEGREE = 50
MAX_BASES = 50

ExpPoly = dict[Rational, Polynomial]
ONE = Rational(1)


def add(u: ExpPoly, v: ExpPoly, scale: Rational = ONE) -> ExpPoly:
    """u + scale*v."""
    out = dict(u)
    for s, p in v.items():
        out[s] = out.get(s, Polynomial()) + p * scale
    return {s: p for s, p in out.items() if not p.is_zero()}


def _mul(u: ExpPoly, v: ExpPoly) -> ExpPoly | None:
    out: ExpPoly = {}
    for s, p in u.items():
        for t, q in v.items():
            if p.degree + q.degree > MAX_DEGREE:
                return None
            out = add(out, {s * t: p * q})
            if len(out) > MAX_BASES or not all(map(_small, out)):
                return None
    if not all(_small(c) for p in out.values() for c in p.coeffs):
        return None
    return out


def _small(q: Rational) -> bool:
    return max(q.num.bit_length(), q.den.bit_length()) <= MAX_BITS


def constant_value(u: ExpPoly) -> Rational | None:
    if not u:
        return Rational(0)
    if list(u) == [ONE] and u[ONE].degree == 0:
        return u[ONE][0]
    return None


def _invert(u: ExpPoly) -> ExpPoly | None:
    """Chi nghich dao duoc c*s^n."""
    if len(u) != 1:
        return None
    (s, p), = u.items()
    if p.degree != 0:
        return None
    return {s.inverse(): Polynomial([p[0].inverse()])}


def to_exppoly(e: Expr, variable: str) -> ExpPoly | None:
    if isinstance(e, Num):
        return add({}, {ONE: Polynomial([e.value])})
    if isinstance(e, Var):
        return {ONE: Polynomial.x()} if e.name == variable else None
    if isinstance(e, Neg):
        u = to_exppoly(e.operand, variable)
        return None if u is None else add({}, u, -ONE)
    if not isinstance(e, BinOp):
        return None  # log(...)
    u, v = to_exppoly(e.left, variable), to_exppoly(e.right, variable)
    if u is None or v is None:
        return None
    if e.op == "+":
        return add(u, v)
    if e.op == "-":
        return add(u, v, -ONE)
    if e.op == "*":
        return _mul(u, v)
    if e.op == "/":
        if not v:
            raise ParseError("chia cho bieu thuc bang 0", e.pos)
        inv = _invert(v)
        return None if inv is None else _mul(u, inv)
    return _power(u, v)


def _power(base: ExpPoly, exponent: ExpPoly) -> ExpPoly | None:
    k = constant_value(exponent)
    if k is not None:  # base ^ so nguyen
        if not k.is_integer() or abs(k.num) > MAX_EXPONENT:
            return None
        factor = base if k.num >= 0 else _invert(base)
        if factor is None:
            return None
        result: ExpPoly = {ONE: Polynomial([1])}
        for _ in range(abs(k.num)):
            product = _mul(result, factor)
            if product is None:
                return None
            result = product
        return result
    # hang b ^ (d*n + c) = b^c * (b^d)^n
    b = constant_value(base)
    if b is None or b.is_zero() or list(exponent) != [ONE] or exponent[ONE].degree != 1:
        return None
    c, d = exponent[ONE][0], exponent[ONE][1]
    bits = max(b.num.bit_length(), b.den.bit_length())
    for x in (c, d):
        if not x.is_integer() or abs(x.num) > MAX_EXPONENT or abs(x.num) * bits > MAX_BITS:
            return None
    return {b ** d.num: Polynomial([b ** c.num])}
