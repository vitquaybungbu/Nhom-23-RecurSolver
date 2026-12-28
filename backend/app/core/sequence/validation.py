"""M5.1: Nhập và kiểm tra dãy số.

Chấp nhận: int, fractions.Fraction, chuỗi "p" hoặc "p/q" (đúng dạng của API).
Từ chối: float, bool, mọi kiểu khác. Không làm tròn, không đoán.
"""
from __future__ import annotations

import re
from collections.abc import Sequence
from fractions import Fraction

MAX_TERMS = 5000  # khớp SequenceInferRequest
_RATIONAL = re.compile(r"-?[0-9]+(/0*[1-9][0-9]*)?")


class SequenceInputError(ValueError):
    """Dãy đầu vào không hợp lệ."""


def parse_terms(terms: Sequence[int | Fraction | str]) -> list[Fraction]:
    """Đổi dãy đầu vào thành list[Fraction] mới. Không sửa dữ liệu gốc."""
    if not isinstance(terms, (list, tuple)):
        raise SequenceInputError("Dãy phải là list hoặc tuple.")
    if not terms:
        raise SequenceInputError("Dãy không được rỗng.")
    if len(terms) > MAX_TERMS:
        raise SequenceInputError(f"Dãy quá dài (tối đa {MAX_TERMS} số hạng).")

    result = []
    for index, value in enumerate(terms):
        is_number = isinstance(value, (int, Fraction)) and not isinstance(value, bool)
        is_text = isinstance(value, str) and _RATIONAL.fullmatch(value) is not None
        if not (is_number or is_text):
            raise SequenceInputError(
                f"Số hạng a_{index} không hợp lệ: {value!r} "
                '(cần số nguyên, Fraction hoặc chuỗi "p/q").'
            )
        try:
            result.append(Fraction(value))
        except ValueError as error:  # chuỗi quá nhiều chữ số
            raise SequenceInputError(f"Số hạng a_{index} quá lớn.") from error
    return result
