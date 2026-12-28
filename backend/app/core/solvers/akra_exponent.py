"""M4.5, phần 1: nhập dữ liệu và tìm p của Akra-Bazzi.

T(x) = tổng a_i*T(b_i*x + h_i(x)) + g(x),  a_i > 0, 0 < b_i < 1,
p là nghiệm duy nhất của  S(p) = tổng a_i * b_i^p = 1.
h_i không phải dữ liệu vào: được GIẢ THIẾT là O(x / log^2 x) (gồm cả phần nguyên).

Tính đúng: S giảm ngặt (vì b_i < 1) nên dấu của k - p bằng dấu của S(k) - 1.
S(k) = 1 đúng được khi và chỉ khi mọi b_i^k hữu tỷ và tổng đúng bằng 1
(các căn thức dương với hệ số dương không thể cộng ra số hữu tỷ), nên
trường hợp bằng được quyết định bằng Fraction; trường hợp khác dùng Decimal
và tăng độ chính xác đến khi dấu vượt hẳn sai số.
"""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction

from .master import MasterInputError, _rational

WIDTH = Fraction(1, 10**12)   # độ rộng khoảng chứa p (yêu cầu đề bài)
MAX_TERMS = 20
MAX_P = 1000
_MAX_DENOMINATOR = 64         # tìm p hữu tỷ với mẫu tối đa
_PRECISIONS = (50, 100, 200, 400, 800)

Term = tuple[Fraction, Fraction]  # (a_i, b_i)


class AkraBazziInputError(ValueError):
    """Dữ liệu vào sai dạng (ánh xạ sang INVALID_INPUT)."""
    code = "INVALID_INPUT"


class AkraBazziNotApplicable(ValueError):
    """Ngoài giả thiết định lý (ánh xạ sang UNSUPPORTED_RECURRENCE).

    reason: "a_not_positive" | "b_out_of_range" | "g_negative"
    """
    code = "UNSUPPORTED_RECURRENCE"

    def __init__(self, reason: str, message: str):
        super().__init__(message)
        self.reason = reason
        self.message = message


def parse_branches(branches: Sequence[Sequence[int | Fraction | str]]) -> tuple[Term, ...]:
    """[(a_i, b_i), ...] -> bộ Fraction đã gộp các nhánh cùng b_i."""
    if not isinstance(branches, (list, tuple)) or not branches:
        raise AkraBazziInputError("Cần danh sách khác rỗng các bộ (a_i, b_i).")
    if len(branches) > MAX_TERMS:
        raise AkraBazziInputError(f"Quá nhiều số hạng đệ quy (tối đa {MAX_TERMS}).")
    total: dict[Fraction, Fraction] = {}
    for branch in branches:
        if not isinstance(branch, (list, tuple)) or len(branch) != 2:
            raise AkraBazziInputError("Mỗi nhánh phải là bộ (a_i, b_i).")
        try:
            a, b = _rational(branch[0], "a_i"), _rational(branch[1], "b_i")
        except MasterInputError as error:
            raise AkraBazziInputError(str(error)) from error
        if a <= 0:
            raise AkraBazziNotApplicable("a_not_positive", f"Cần a_i > 0, nhận a_i = {a}.")
        if not 0 < b < 1:
            raise AkraBazziNotApplicable("b_out_of_range", f"Cần 0 < b_i < 1, nhận b_i = {b}.")
        total[b] = total.get(b, 0) + a
    return tuple((a, b) for b, a in sorted(total.items(), reverse=True))


def _integer_root(n: int, v: int) -> int | None:
    """Số nguyên r với r^v = n (n >= 1), hoặc None."""
    if n == 1 or v == 1:
        return n
    if v >= n.bit_length():  # khi đó 1 < căn bậc v < 2
        return None
    r = 1 << -(-n.bit_length() // v)  # chặn trên, Newton đi xuống
    while True:
        s = ((v - 1) * r + n // r ** (v - 1)) // v
        if s >= r:
            break
        r = s
    return r if r ** v == n else None


def _exact_sum(k: Fraction, terms: tuple[Term, ...]) -> Fraction | None:
    """S(k) dạng Fraction nếu mọi b_i^k hữu tỷ, ngược lại None."""
    total = Fraction(0)
    for a, b in terms:
        top = _integer_root(b.numerator, k.denominator)
        bottom = _integer_root(b.denominator, k.denominator)
        if top is None or bottom is None:
            return None
        total += a * Fraction(top, bottom) ** k.numerator
    return total


def compare_with_p(k: Fraction, terms: tuple[Term, ...]) -> int:
    """Dấu của k - p: -1, 0, 1. `terms` là kết quả của parse_branches."""
    exact = _exact_sum(k, terms)
    if exact is not None:
        return (exact < 1) - (exact > 1)
    for precision in _PRECISIONS:
        with localcontext() as context:
            context.prec = precision
            def dec(x: Fraction) -> Decimal:
                return Decimal(x.numerator) / Decimal(x.denominator)
            power = dec(k)
            total = sum((dec(a) * (dec(b).ln() * power).exp() for a, b in terms), Decimal(0))
            error = (total + 1) * Decimal(10) ** (12 - precision)
            if abs(total - 1) > error:
                return -1 if total > 1 else 1
    raise AkraBazziInputError("Không phân biệt được k với p ở độ chính xác tối đa.")


@dataclass(frozen=True)
class Exponent:
    terms: tuple[Term, ...]
    low: Fraction                # low <= p <= high, high - low <= 10^-12
    high: Fraction
    exact: Fraction | None    # p nếu hữu tỷ (mẫu <= 64), ngược lại None

    @property
    def value(self) -> float:
        """Chỉ để hiển thị; so sánh thì dùng compare_with_p."""
        return float(self.exact if self.exact is not None else (self.low + self.high) / 2)


def find_exponent(branches: Sequence[Sequence[int | Fraction | str]]) -> Exponent:
    """Điểm vào phần 1: chia đôi trên khoảng nhị phân, không dùng float."""
    terms = parse_branches(branches)
    low, high = Fraction(-1), Fraction(1)
    while compare_with_p(high, terms) < 0:
        high *= 2
        if high > 2 * MAX_P:
            raise AkraBazziInputError(f"p vượt giới hạn |p| <= {MAX_P}.")
    while compare_with_p(low, terms) > 0:
        low *= 2
        if low < -2 * MAX_P:
            raise AkraBazziInputError(f"p vượt giới hạn |p| <= {MAX_P}.")
    while high - low > WIDTH:
        middle = (low + high) / 2
        sign = compare_with_p(middle, terms)
        if sign == 0:
            low = high = middle
        elif sign < 0:
            low = middle
        else:
            high = middle
    middle = (low + high) / 2
    exact = None
    for q in range(1, _MAX_DENOMINATOR + 1):
        candidate = Fraction(round(middle * q), q)
        if low <= candidate <= high and compare_with_p(candidate, terms) == 0:
            exact = candidate
            low = high = candidate
            break
    if abs(middle) > MAX_P:
        raise AkraBazziInputError(f"p vượt giới hạn |p| <= {MAX_P}.")
    return Exponent(terms, low, high, exact)
