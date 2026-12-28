"""M5.2-M5.4: Berlekamp-Massey trên Q.

Tìm truy hồi tuyến tính hệ số hằng có cấp L NHỎ NHẤT sinh ra toàn bộ dãy:
    a_n = c_1 a_{n-1} + ... + c_L a_{n-L}    với mọi L <= n < N.

Bên trong dùng đa thức liên kết C(x) = 1 - c_1 x - ... - c_L x^L
(hệ số từ bậc thấp đến cao, giống M6).

Lưu ý:
- L = 0 (trả về []) khi và chỉ khi mọi số hạng bằng 0.
- c_L có thể bằng 0 (ví dụ 5,1,1,1 cho [1, 0]); phải giữ đủ L hệ số.
- Truy hồi chỉ được xác định DUY NHẤT khi N >= 2L. Nếu N < 2L, kết quả
  chỉ là một trong nhiều truy hồi cùng cấp.

Độ phức tạp: O(N*L) phép toán trên Q, bộ nhớ O(N). Chi phí mỗi phép toán
tăng theo độ dài của phân số trung gian.
"""
from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction

from .validation import SequenceInputError, parse_terms


def berlekamp_massey(terms: Sequence[int | Fraction | str], max_order: int | None = None) -> list[Fraction]:
    """Trả về [c_1, ..., c_L].

    max_order: dừng sớm với SequenceInputError nếu L vượt giới hạn
    (L chỉ tăng nên dừng sớm là chính xác).
    """
    seq = parse_terms(terms)
    current = [Fraction(1)]     # C(x): ứng viên hiện tại
    previous = [Fraction(1)]    # C(x) trước lần tăng cấp gần nhất
    previous_delta = Fraction(1)
    order = 0                   # L
    shift = 1                   # số bước kể từ lần tăng cấp gần nhất

    for n, value in enumerate(seq):
        # sai lệch giữa số hạng thật và số hạng ứng viên dự đoán
        delta = value
        for i in range(1, min(order, len(current) - 1) + 1):
            delta += current[i] * seq[n - i]
        if delta == 0:
            shift += 1
            continue

        # C(x) <- C(x) - (delta / previous_delta) * x^shift * B(x)
        factor = delta / previous_delta
        updated = current + [Fraction(0)] * max(0, len(previous) + shift - len(current))
        for i, coefficient in enumerate(previous):
            updated[i + shift] -= factor * coefficient

        if 2 * order <= n:      # buộc phải tăng cấp
            previous = current
            previous_delta = delta
            order = n + 1 - order
            if max_order is not None and order > max_order:
                raise SequenceInputError(
                    f"Không có truy hồi cấp <= {max_order} sinh ra dãy này."
                )
            shift = 1
        else:
            shift += 1
        current = updated

    padded = current + [Fraction(0)] * max(0, order + 1 - len(current))
    return [-c for c in padded[1 : order + 1]]
