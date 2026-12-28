"""M5.5 + M5.6: Kiểm tra truy hồi và chuyển kết quả cho module khác.

Phạm vi kết luận: truy hồi chỉ được kiểm trên các số hạng đã cho.
Đây là kết quả thực nghiệm, KHÔNG chứng minh cho toàn bộ dãy vô hạn.
"""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

from .berlekamp_massey import berlekamp_massey
from .validation import SequenceInputError, parse_terms

MAX_ORDER = 100  # khớp k <= 100 của đề bài và ComputeRequest


def first_mismatch(terms: Sequence[int | Fraction | str], coeffs: Sequence[int | Fraction]) -> int | None:
    """M5.5: chỉ số n đầu tiên mà truy hồi sai; None nếu khớp hết."""
    seq = parse_terms(terms)
    order = len(coeffs)
    for n in range(order, len(seq)):
        if seq[n] != sum(c * seq[n - 1 - i] for i, c in enumerate(coeffs)):
            return n
    return None


@dataclass(frozen=True)
class SequenceAnalysis:
    coefficients: list[Fraction]     # [c_1..c_L]
    initial_values: list[Fraction]   # [a_0..a_{L-1}]
    terms_given: int
    training_terms: int | None = None
    first_holdout_mismatch: int | None = None

    @property
    def order(self) -> int:
        return len(self.coefficients)

    @property
    def uniquely_determined(self) -> bool:
        """Exact for a minimum-order fit; see the Hankel rank proof in CP03."""
        return self.fit_terms >= 2 * self.order

    @property
    def fit_terms(self) -> int:
        return self.terms_given if self.training_terms is None else self.training_terms

    @property
    def holdout_passed(self) -> bool | None:
        if self.training_terms is None:
            return None
        return self.first_holdout_mismatch is None

    @property
    def terms_held_out_checked(self) -> int:
        """Explicit holdout checks, or retrospective suffix checks in legacy mode."""
        if self.training_terms is not None:
            end = (self.terms_given if self.first_holdout_mismatch is None
                   else self.first_holdout_mismatch + 1)
            return end - self.training_terms
        return max(0, self.terms_given - max(1, 2 * self.order))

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

    def to_m6(self) -> tuple[list[int | Fraction], list[int | Fraction]]:
        """(coeffs, init) cho M6. Dãy toàn 0 (L=0) đổi thành cấp 1 hệ số 0.

        Phân số có mẫu 1 được đổi về int để dùng được với modulo.
        Nếu còn phân số thật thì M6 chỉ chạy được khi không có modulo.
        """
        def plain(x: Fraction) -> int | Fraction:
            return x.numerator if x.denominator == 1 else x

        if self.holdout_passed is False:
            raise SequenceInputError("Truy hồi không khớp dữ liệu giữ lại.")
        if self.order == 0:
            return [0], [0]
        return ([plain(c) for c in self.coefficients],
                [plain(a) for a in self.initial_values])

    def to_dict(self) -> dict[str, Any]:
        """Đúng các trường của SequenceInferResult (schema của Người 3)."""
        try:
            result: dict[str, Any] = {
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
            if self.training_terms is not None:
                result.update(training_terms=self.training_terms,
                              holdout_passed=self.holdout_passed,
                              first_holdout_mismatch=self.first_holdout_mismatch)
            return result
        except ValueError as error:  # giới hạn chữ số khi đổi int sang chuỗi
            raise SequenceInputError("Kết quả có số quá lớn để hiển thị.") from error


def analyze_sequence(
    terms: Sequence[int | Fraction | str],
    max_order: int = MAX_ORDER,
    *,
    training_terms: int | None = None,
) -> SequenceAnalysis:
    """Infer from the selected prefix, never refit using explicit holdout data.

    Without an explicit split, fit all terms (legacy behaviour). The suffix
    after 2L is a retrospective check, not independent validation. Uniqueness
    refers only to minimum-order constant-coefficient recurrences on the fit data.
    """
    seq = parse_terms(terms)
    if training_terms is not None and (
        isinstance(training_terms, bool)
        or not isinstance(training_terms, int)
        or not 1 <= training_terms < len(seq)
    ):
        raise SequenceInputError("Số hạng huấn luyện phải từ 1 đến N-1.")
    fit = seq if training_terms is None else seq[:training_terms]
    coeffs = berlekamp_massey(fit, max_order)
    bad = first_mismatch(fit, coeffs)
    if bad is not None:
        raise RuntimeError(f"Truy hồi tìm được sai tại a_{bad}.")
    if training_terms is None:
        return SequenceAnalysis(coeffs, fit[:len(coeffs)], len(seq))
    # Predict sequentially from the fit prefix; stop at the first disagreement.
    predicted = fit.copy()
    mismatch: int | None = None
    for n in range(training_terms, len(seq)):
        value = sum((c * predicted[n - 1 - i] for i, c in enumerate(coeffs)), Fraction(0))
        if value != seq[n]:
            mismatch = n
            break
        predicted.append(value)
    return SequenceAnalysis(coeffs, fit[:len(coeffs)], len(seq), training_terms, mismatch)
