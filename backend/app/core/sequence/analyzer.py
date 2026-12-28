"""M5.5 + M5.6: Kiểm tra truy hồi và chuyển kết quả cho module khác.

Phạm vi kết luận: truy hồi chỉ được kiểm trên các số hạng đã cho.
Đây là kết quả thực nghiệm, KHÔNG chứng minh cho toàn bộ dãy vô hạn.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import List, Optional, Sequence, Tuple

from .berlekamp_massey import berlekamp_massey
from .validation import SequenceInputError, parse_terms

MAX_ORDER = 100  # khớp k <= 100 của đề bài và ComputeRequest


def first_mismatch(terms: Sequence, coeffs: Sequence) -> Optional[int]:
    """M5.5: chỉ số n đầu tiên mà truy hồi sai; None nếu khớp hết."""
    seq = parse_terms(terms)
    order = len(coeffs)
    for n in range(order, len(seq)):
        if seq[n] != sum(c * seq[n - 1 - i] for i, c in enumerate(coeffs)):
            return n
    return None


@dataclass(frozen=True)
class SequenceAnalysis:
    coefficients: List[Fraction]     # [c_1..c_L]
    initial_values: List[Fraction]   # [a_0..a_{L-1}]
    terms_given: int

    @property
    def order(self) -> int:
        return len(self.coefficients)

    @property
    def uniquely_determined(self) -> bool:
        return self.terms_given >= 2 * self.order

    @property
    def terms_held_out_checked(self) -> int:
        """Số hạng ngoài 2L số đầu (vốn đã đủ xác định truy hồi)."""
        return max(0, self.terms_given - 2 * self.order)

    def recurrence_text(self) -> str:
        """Ví dụ: "a(n) = 3*a(n-1) - 1/2*a(n-2)"."""
        text = ""
        for i, c in enumerate(self.coefficients, start=1):
            if c == 0:
                continue
            size = abs(c)
            term = f"a(n-{i})" if size == 1 else f"{size}*a(n-{i})"
            if not text:
                text = term if c > 0 else f"-{term}"
            else:
                text += f" + {term}" if c > 0 else f" - {term}"
        return f"a(n) = {text or '0'}"

    def to_m6(self) -> Tuple[list, list]:
        """(coeffs, init) cho M6. Dãy toàn 0 (L=0) đổi thành cấp 1 hệ số 0.

        Phân số có mẫu 1 được đổi về int để dùng được với modulo.
        Nếu còn phân số thật thì M6 chỉ chạy được khi không có modulo.
        """
        def plain(x: Fraction):
            return x.numerator if x.denominator == 1 else x

        if self.order == 0:
            return [0], [0]
        return ([plain(c) for c in self.coefficients],
                [plain(a) for a in self.initial_values])

    def to_dict(self) -> dict:
        """Đúng các trường của SequenceInferResult (schema của Người 3)."""
        try:
            return {
                "order": self.order,
                "coefficients": [str(c) for c in self.coefficients],
                "recurrence": self.recurrence_text(),
                "initial_conditions": {
                    str(i): str(a) for i, a in enumerate(self.initial_values)
                },
                "terms_given": self.terms_given,
                "uniquely_determined": self.uniquely_determined,
                "terms_held_out_checked": self.terms_held_out_checked,
            }
        except ValueError as error:  # giới hạn chữ số khi đổi int sang chuỗi
            raise SequenceInputError("Kết quả có số quá lớn để hiển thị.") from error


def analyze_sequence(terms: Sequence, max_order: int = MAX_ORDER) -> SequenceAnalysis:
    """Điểm vào của M5: nhập -> Berlekamp-Massey -> kiểm tra lại."""
    seq = parse_terms(terms)
    coeffs = berlekamp_massey(seq, max_order)
    bad = first_mismatch(seq, coeffs)
    if bad is not None:  # không được xảy ra; chặn nếu thuật toán bị sửa sai
        raise RuntimeError(f"Truy hồi tìm được sai tại a_{bad}.")
    return SequenceAnalysis(coeffs, seq[: len(coeffs)], len(seq))
