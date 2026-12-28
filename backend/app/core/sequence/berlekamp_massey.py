"""M5 - Berlekamp-Massey tren Q: truy hoi tuyen tinh cap nho nhat sinh ra day."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from ..algebra.rational import Rational


@dataclass(frozen=True)
class Inferred:
    coefficients: tuple[Rational, ...]  # a(n) = sum c_i a(n-i), n >= L
    order: int
    unique: bool  # du 2L so hang thi truy hoi cap L la duy nhat


def berlekamp_massey(seq: Sequence[int | Rational]) -> Inferred:
    """O(N^2) phep toan Rational."""
    if not seq:
        raise ValueError("day rong")
    s = [x if isinstance(x, Rational) else Rational(x) for x in seq]
    zero, one = Rational(0), Rational(1)
    cur, prev = [one], [one]  # da thuc noi ket 1 - c1 x - ...
    L, shift, b = 0, 1, one
    for n in range(len(s)):
        d = sum((cur[i] * s[n - i] for i in range(len(cur))), zero)
        if d.is_zero():
            shift += 1
            continue
        factor = d / b
        new = cur + [zero] * max(0, len(prev) + shift - len(cur))
        for i, v in enumerate(prev):
            new[i + shift] = new[i + shift] - factor * v
        if 2 * L <= n:
            L, prev, b, shift = n + 1 - L, cur, d, 1
        else:
            shift += 1
        cur = new
    cur = cur + [zero] * (L + 1 - len(cur))
    return Inferred(tuple(-cur[i] for i in range(1, L + 1)), L, 2 * L <= len(s))
