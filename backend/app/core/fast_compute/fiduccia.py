"""M6.5: Thuật toán Fiduccia.

Ý tưởng: nếu x^n mod chi(x) = r_0 + r_1 x + ... + r_{k-1} x^{k-1}
thì a_n = r_0 a_0 + r_1 a_1 + ... + r_{k-1} a_{k-1}.

x^n được tính bằng bình phương liên tiếp, duyệt bit của n từ cao xuống thấp.
Độ phức tạp: O(k^2 log n) phép toán số học (ma trận: O(k^3 log n)).
"""
from __future__ import annotations

from typing import List, Optional, Sequence

from .polymod import poly_mulmod, poly_reduce
from .validation import (
    RecurrenceInputError, validate_input, validate_modulus,
)


def x_pow_mod(n: int, coeffs: Sequence, mod: Optional[int] = None) -> List:
    """x^n mod chi(x): đúng k hệ số, từ bậc thấp đến cao."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise RecurrenceInputError("Chỉ số n phải là số nguyên không âm.")
    validate_modulus(mod)
    result = poly_reduce([1], coeffs, mod)  # x^0; kiểm tra luôn coeffs
    for bit in bin(n)[2:]:
        result = poly_mulmod(result, result, coeffs, mod)
        if bit == "1":  # nhân thêm x = dịch lên một bậc rồi rút gọn
            result = poly_reduce([0] + result, coeffs, mod)
    return result


def nth_term_fiduccia(
    coeffs: Sequence,
    init: Sequence,
    n: int,
    mod: Optional[int] = None,
) -> object:
    """Tính a_n bằng Fiduccia. Cùng chữ ký với bản tuần tự và ma trận."""
    validate_input(coeffs, init, n, mod)
    if n < len(coeffs):
        return init[n] if mod is None else init[n] % mod
    total = sum(r * a for r, a in zip(x_pow_mod(n, coeffs, mod), init))
    return total if mod is None else total % mod
