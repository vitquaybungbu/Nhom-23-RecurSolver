"""M6.2: Lũy thừa ma trận đồng hành (phương pháp đối chứng cho Fiduccia).

Trạng thái v_n = [a_{n+k-1}, ..., a_n]^T, v_{n+1} = M v_n với
    M = [[c_1 c_2 ... c_k],
         [ 1   0  ...  0 ],
         [ 0   1  ...  0 ], ...]
=> v_n = M^n v_0, a_n là thành phần cuối của v_n.
Độ phức tạp: O(k^3 log n) phép toán số học.
"""
from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction

from .validation import validate_input

Matrix = list[list[int | Fraction]]

def identity(k: int) -> Matrix:
    return [[1 if i == j else 0 for j in range(k)] for i in range(k)]


def companion_matrix(coeffs: Sequence[int | Fraction]) -> Matrix:
    """Ma trận đồng hành k x k của truy hồi."""
    k = len(coeffs)
    if k < 1:
        raise ValueError("Cần ít nhất một hệ số.")
    M: Matrix = [[0] * k for _ in range(k)]
    M[0] = list(coeffs)
    for i in range(1, k):
        M[i][i - 1] = 1
    return M


def mat_mul(A: Matrix, B: Matrix, mod: int | None = None) -> Matrix:
    """Nhân hai ma trận vuông cùng cấp, O(k^3)."""
    k = len(A)
    if k != len(B) or any(len(r) != k for r in A) or any(len(r) != k for r in B):
        raise ValueError("Hai ma trận phải vuông và cùng cấp.")
    C: Matrix = [[0] * k for _ in range(k)]
    for i in range(k):
        Ai, Ci = A[i], C[i]
        for t in range(k):
            a = Ai[t]
            if a:
                Bt = B[t]
                for j in range(k):
                    Ci[j] += a * Bt[j]
        if mod:
            for j in range(k):
                Ci[j] %= mod
    return C


def mat_pow(M: Matrix, e: int, mod: int | None = None) -> Matrix:
    """M^e bằng bình phương liên tiếp, O(k^3 log e)."""
    if e < 0:
        raise ValueError("Số mũ phải không âm.")
    result = identity(len(M))
    if mod:
        result = [[x % mod for x in r] for r in result]
    base = [[x % mod for x in r] for r in M] if mod else [r[:] for r in M]
    while e:
        if e & 1:
            result = mat_mul(result, base, mod)
        e >>= 1
        if e:
            base = mat_mul(base, base, mod)
    return result


def nth_term_matrix(
    coeffs: Sequence[int | Fraction],
    init: Sequence[int | Fraction],
    n: int,
    mod: int | None = None,
) -> int | Fraction:
    """Tính a_n bằng lũy thừa ma trận đồng hành."""
    validate_input(coeffs, init, n, mod)
    k = len(coeffs)
    if n < k:
        return init[n] % mod if mod else init[n]
    P = mat_pow(companion_matrix(coeffs), n, mod)
    v0 = [init[k - 1 - i] for i in range(k)]  # [a_{k-1}, ..., a_0]
    total = sum(P[k - 1][j] * v0[j] for j in range(k))
    return total % mod if mod else total
