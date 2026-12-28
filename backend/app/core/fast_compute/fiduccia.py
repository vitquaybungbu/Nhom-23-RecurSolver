"""M6 - a(n) mod q cho truy hoi thuan nhat: Fiduccia va luy thua ma tran (doi chung).

a(n) = sum c_i a(n-i), cho truoc a(0..k-1).
Fiduccia: x^n = sum r_i x^i (mod chi)  =>  a(n) = sum r_i a(i). O(k^2 log n).
Ma tran dong hanh: O(k^3 log n).
"""
from __future__ import annotations

from collections.abc import Sequence

from ..algebra.rational import Rational

Number = int | Rational


def _reduce(coeffs: Sequence[Number], initial: Sequence[Number], n: int, q: int) -> tuple[list[int], list[int]]:
    if not coeffs or len(coeffs) != len(initial):
        raise ValueError("can k >= 1 he so va dung k gia tri dau")
    if n < 0 or q <= 1:
        raise ValueError("can n >= 0 va q > 1")

    def mod(x: Number) -> int:  # ValueError neu mau khong nghich dao duoc mod q
        return x.mod(q) if isinstance(x, Rational) else x % q

    return [mod(c) for c in coeffs], [mod(a) for a in initial]


def fiduccia(coeffs: Sequence[Number], initial: Sequence[Number], n: int, q: int) -> int:
    c, a = _reduce(coeffs, initial, n, q)
    k = len(c)

    def reduce_poly(p: list[int]) -> list[int]:
        # x^d = sum c_i x^(d-i)
        for d in range(len(p) - 1, k - 1, -1):
            top = p[d] % q
            if top:
                for i in range(1, k + 1):
                    p[d - i] += top * c[i - 1]
        return [v % q for v in p[:k]] + [0] * (k - len(p))

    result = reduce_poly([1])
    for bit in bin(n)[2:]:
        square = [0] * (2 * k - 1)
        for i, u in enumerate(result):
            if u:
                for j, v in enumerate(result):
                    square[i + j] += u * v
        if bit == "1":
            square = [0] + square  # nhan them x
        result = reduce_poly(square)
    return sum(r * v for r, v in zip(result, a)) % q


def matrix_power(coeffs: Sequence[Number], initial: Sequence[Number], n: int, q: int) -> int:
    c, a = _reduce(coeffs, initial, n, q)
    k = len(c)

    def mul(x: list[list[int]], y: list[list[int]]) -> list[list[int]]:
        columns = list(zip(*y))
        return [[sum(u * v for u, v in zip(row, col)) % q for col in columns] for row in x]

    base = [c] + [[int(j == i) for j in range(k)] for i in range(k - 1)]
    result = [[int(i == j) for j in range(k)] for i in range(k)]
    e = n
    while e:
        if e & 1:
            result = mul(result, base)
        e >>= 1
        if e:
            base = mul(base, base)
    state = a[::-1]  # (a(k-1), ..., a(0))
    return sum(u * v for u, v in zip(result[-1], state)) % q
