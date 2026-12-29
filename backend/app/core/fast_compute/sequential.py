"""M6.1 + M6.6: Tính số hạng bằng vòng lặp, có hỗ trợ số học modulo.

Độ phức tạp: thời gian O(n*k), bộ nhớ O(k) (cửa sổ trượt).
Đây là phương pháp đối chứng gốc cho M6.2 (ma trận) và M6.5 (Fiduccia).
Không dùng float: nhận int hoặc fractions.Fraction.
"""
from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction

from .validation import validate_input


def first_terms(
    coeffs: Sequence[int | Fraction],
    init: Sequence[int | Fraction],
    count: int,
    mod: int | None = None,
) -> list[int | Fraction]:
    """Trả về [a_0, ..., a_{count-1}]."""
    validate_input(coeffs, init, max(count, 0), mod)
    if count <= 0:
        return []
    k = len(coeffs)
    seq = [(x % mod if mod else x) for x in init]
    for n in range(k, count):
        # a_n = sum_{i=1..k} c_i * a_{n-i}
        total: int | Fraction = 0
        for i in range(k):
            total += coeffs[i] * seq[n - 1 - i]
        seq.append(total % mod if mod else total)
    return seq[:count]


def nth_term_sequential(
    coeffs: Sequence[int | Fraction],
    init: Sequence[int | Fraction],
    n: int,
    mod: int | None = None,
) -> int | Fraction:
    """Tính a_n bằng vòng lặp với cửa sổ trượt O(k) bộ nhớ."""
    validate_input(coeffs, init, n, mod)
    k = len(coeffs)
    window = [(x % mod if mod else x) for x in init]  # a_0..a_{k-1}
    if n < k:
        return window[n]
    for _ in range(k, n + 1):
        total: int | Fraction = 0
        for i in range(k):
            total += coeffs[i] * window[k - 1 - i]
        if mod:
            total %= mod
        window.pop(0)
        window.append(total)
    return window[-1]
