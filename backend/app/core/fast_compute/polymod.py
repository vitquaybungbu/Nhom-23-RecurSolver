"""M6.3 + M6.4: Nhân và rút gọn đa thức modulo đa thức đặc trưng.

Đa thức là danh sách hệ số từ bậc THẤP đến CAO: p[i] là hệ số của x^i.

Truy hồi a_n = c_1 a_{n-1} + ... + c_k a_{n-k} có đa thức đặc trưng
    chi(x) = x^k - c_1 x^{k-1} - ... - c_k
nên modulo chi(x):
    x^d = c_1 x^{d-1} + c_2 x^{d-2} + ... + c_k x^{d-k}      (d >= k)

chi(x) có hệ số đầu bằng 1 nên không cần phép chia; đúng cả khi q là hợp số.
Độ phức tạp: nhân O(len(a)*len(b)), rút gọn O((len(p)-k)*k).
"""
from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction

from .validation import (
    RecurrenceInputError,
    validate_modulus,
    validate_numbers,
)


def poly_mul(a: Sequence[int | Fraction], b: Sequence[int | Fraction], mod: int | None = None) -> list[int | Fraction]:
    """M6.3: tích a(x)*b(x). Đa thức rỗng [] là đa thức 0."""
    validate_modulus(mod)
    validate_numbers("hệ số đa thức", a, mod)
    validate_numbers("hệ số đa thức", b, mod)
    if not a or not b:
        return []
    result: list[int | Fraction] = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                result[i + j] += x * y
    if mod is not None:
        result = [v % mod for v in result]
    return result


def poly_reduce(
    p: Sequence[int | Fraction], coeffs: Sequence[int | Fraction], mod: int | None = None
) -> list[int | Fraction]:
    """M6.4: p(x) mod chi(x). Luôn trả về đúng k hệ số (đệm 0 nếu thiếu).

    coeffs = [c_1, ..., c_k] giống mọi hàm khác của M6. Không sửa p.
    """
    k = len(coeffs)
    if k < 1:
        raise RecurrenceInputError("Cần ít nhất một hệ số (k >= 1).")
    validate_modulus(mod)
    validate_numbers("hệ số", coeffs, mod)
    validate_numbers("hệ số đa thức", p, mod)

    work = list(p) + [0] * max(k - len(p), 0)
    # Khử từ bậc cao nhất xuống bậc k.
    for d in range(len(work) - 1, k - 1, -1):
        top = work[d] if mod is None else work[d] % mod
        if top:
            for i in range(k):  # c_{i+1} đi với x^{d-1-i}
                work[d - 1 - i] += top * coeffs[i]
    if mod is None:
        return work[:k]
    return [v % mod for v in work[:k]]


def poly_mulmod(
    a: Sequence[int | Fraction], b: Sequence[int | Fraction], coeffs: Sequence[int | Fraction], mod: int | None = None
) -> list[int | Fraction]:
    """a(x)*b(x) mod chi(x): ghép M6.3 và M6.4 (Fiduccia sẽ dùng hàm này)."""
    return poly_reduce(poly_mul(a, b, mod), coeffs, mod)


def poly_squaremod(
    a: Sequence[int | Fraction], coeffs: Sequence[int | Fraction], mod: int | None = None
) -> list[int | Fraction]:
    """Square using symmetry: diagonal terms once, off-diagonal terms twice."""
    validate_modulus(mod)
    validate_numbers("hệ số đa thức", a, mod)
    result: list[int | Fraction] = [0] * max(0, 2 * len(a) - 1)
    for i, x in enumerate(a):
        if x:
            result[2 * i] += x * x
            twice = 2 * x
            for j in range(i + 1, len(a)):
                result[i + j] += twice * a[j]
    if mod is not None:
        result = [v % mod for v in result]
    return poly_reduce(result, coeffs, mod)
