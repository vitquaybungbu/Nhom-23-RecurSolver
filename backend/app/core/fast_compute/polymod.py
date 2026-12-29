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

from typing import List, Optional, Sequence

from .validation import (
    RecurrenceInputError, validate_modulus, validate_numbers,
)


def poly_mul(a: Sequence, b: Sequence, mod: Optional[int] = None) -> List:
    """M6.3: tích a(x)*b(x). Đa thức rỗng [] là đa thức 0."""
    validate_modulus(mod)
    validate_numbers("hệ số đa thức", a, mod)
    validate_numbers("hệ số đa thức", b, mod)
    if not a or not b:
        return []
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                result[i + j] += x * y
    if mod is not None:
        result = [v % mod for v in result]
    return result


def poly_reduce(
    p: Sequence, coeffs: Sequence, mod: Optional[int] = None
) -> List:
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
    a: Sequence, b: Sequence, coeffs: Sequence, mod: Optional[int] = None
) -> List:
    """a(x)*b(x) mod chi(x): ghép M6.3 và M6.4 (Fiduccia sẽ dùng hàm này)."""
    return poly_reduce(poly_mul(a, b, mod), coeffs, mod)
