"""M1.4 - Cay bieu thuc (AST). Nut bat bien.

pos (vi tri trong chuoi nhap) va height khong tham gia so sanh bang.
height dung de Parser chan cay qua sau, nho do cac ham duyet cay de quy o
module sau (Validator, Classifier) khong bi RecursionError.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Union

from ..algebra.rational import Rational


@dataclass(frozen=True)
class Num:
    value: Rational
    pos: int = field(default=0, compare=False)
    height: int = field(default=1, init=False, compare=False)


@dataclass(frozen=True)
class Var:
    name: str
    pos: int = field(default=0, compare=False)
    height: int = field(default=1, init=False, compare=False)


@dataclass(frozen=True)
class Neg:
    operand: Expr
    pos: int = field(default=0, compare=False)
    height: int = field(init=False, compare=False)

    def __post_init__(self) -> None:
        object.__setattr__(self, "height", self.operand.height + 1)


@dataclass(frozen=True)
class BinOp:
    op: str  # '+', '-', '*', '/', '^'
    left: Expr
    right: Expr
    pos: int = field(default=0, compare=False)
    height: int = field(init=False, compare=False)

    def __post_init__(self) -> None:
        object.__setattr__(self, "height", max(self.left.height, self.right.height) + 1)


@dataclass(frozen=True)
class Call:
    """Ten(doi so): a(n-1), T(n/2), log(n). Parser KHONG phan biet day voi ham."""

    name: str
    arg: Expr
    pos: int = field(default=0, compare=False)
    height: int = field(init=False, compare=False)

    def __post_init__(self) -> None:
        object.__setattr__(self, "height", self.arg.height + 1)


Expr = Union[Num, Var, Neg, BinOp, Call]


@dataclass(frozen=True)
class Equation:
    lhs: Expr
    rhs: Expr
    pos: int = field(default=0, compare=False)
