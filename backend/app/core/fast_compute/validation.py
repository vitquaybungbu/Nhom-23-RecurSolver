"""Kiểm tra đầu vào chung cho truy hồi tuyến tính hệ số hằng (M6).

Quy ước dùng xuyên suốt toàn bộ module:
    a_n = c[0]*a_{n-1} + c[1]*a_{n-2} + ... + c[k-1]*a_{n-k}
    coeffs = [c_1, ..., c_k]          (k >= 1)
    init   = [a_0, ..., a_{k-1}]      (đúng k phần tử)
"""
from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction


class RecurrenceInputError(ValueError):
    """Đầu vào truy hồi không hợp lệ."""


def validate_input(
    coeffs: Sequence[int | Fraction],
    init: Sequence[int | Fraction],
    n: int,
    mod: int | None = None,
) -> None:
    """Ném RecurrenceInputError nếu dữ liệu vào sai. Không sửa dữ liệu."""
    if len(coeffs) < 1:
        raise RecurrenceInputError("Cần ít nhất một hệ số (k >= 1).")
    if len(init) != len(coeffs):
        raise RecurrenceInputError(
            f"Cần đúng k={len(coeffs)} điều kiện đầu, nhận {len(init)}."
        )
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise RecurrenceInputError("Chỉ số n phải là số nguyên không âm.")
    validate_modulus(mod)
    validate_numbers("hệ số", coeffs, mod)
    validate_numbers("điều kiện đầu", init, mod)


def validate_modulus(mod: int | None) -> None:
    """mod là None hoặc số nguyên dương."""
    if mod is not None and (isinstance(mod, bool) or not isinstance(mod, int) or mod < 1):
        raise RecurrenceInputError("Modulo phải là số nguyên dương.")


def validate_numbers(name: str, values: Sequence[int | Fraction], mod: int | None = None) -> None:
    """Có mod: chỉ nhận int. Không mod: nhận int hoặc Fraction (không float)."""
    allowed = int if mod is not None else (int, Fraction)
    for v in values:
        if isinstance(v, bool) or not isinstance(v, allowed):
            if mod is not None:
                raise RecurrenceInputError(
                    f"Khi dùng modulo, mọi {name} phải là số nguyên."
                )
            raise RecurrenceInputError(
                f"Mọi {name} phải là số nguyên hoặc Fraction."
            )
