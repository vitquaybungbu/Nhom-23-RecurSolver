"""M4.6 - Giải truy hồi tuyến tính bằng hàm sinh (F3), giáo trình mục 3.5.3.

A(x) = sum_{m>=0} b_m x^m với b_m = a(start+m). Đặt Q(x) = 1 - c1 x - ... - ck x^k,
f_m = vế phải tại n = start+m (chỉ dùng khi m >= k). Nhân truy hồi với x^m rồi cộng:

    Q(x) A(x) = I(x) - T(x) + F(x)
    I = sum_{m<k} (b_m - sum_{i<=m} c_i b_{m-i}) x^m      (phần điều kiện đầu)
    F = sum_{m>=0} f_m x^m = N(x)/D(x),   T = sum_{m<k} f_m x^m

Với f = R(m) s^m, deg R = d: D = (1-sx)^{d+1}, N = D*F cắt tới bậc d (vì sai phân
cấp d+1 của đa thức bậc d bằng 0). Suy ra A = ((I-T)D + N) / (Q D), là phân thức thực sự.

Nếu mẫu (đã rút gọn) = prod (1-rx)^{m_r} với r hữu tỷ hoặc bậc hai thì
    A = sum_r sum_{j=1..m_r} A_rj / (1-rx)^j,      [x^m] 1/(1-rx)^j = C(m+j-1, j-1) r^m.
Phân tích này tồn tại và duy nhất nên hệ tìm A_rj có đúng một nghiệm.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from math import comb
from typing import Protocol

from ..algebra.polynomial import Polynomial
from ..algebra.polynomial_gcd import poly_gcd
from ..algebra.quadratic import Quadratic, RadicandTooLarge
from ..algebra.rational import Rational
from ..classifier.classifier import Classification, RecurrenceType
from ..classifier.exppoly import ExpPoly, add
from .linear import (
    VERIFY_TERMS,
    QuadraticPolynomial,
    QuadraticTerms,
    Scalar,
    evaluate,
    solve_conjugate_system,
    solve_system,
)
from .quadratic_roots import exact_roots
from .roots import RootSearchTooLarge, rational_roots

MAX_DEN_DEGREE = 150  # hệ phương trình phân thức đơn giản không quá cỡ này


@dataclass(frozen=True)
class GeneratingSolution:
    status: str  # "success" | "unsupported"
    reason: str = ""
    numerator: Polynomial = field(default_factory=Polynomial)
    denominator: Polynomial = field(default_factory=lambda: Polynomial([1]))  # hệ số tự do bằng 1
    start: int = 0  # A(x) = sum a(start+m) x^m
    partial: tuple[tuple[Scalar, int, Scalar], ...] = ()  # (r, j, A_rj)
    terms: ExpPoly | QuadraticTerms = field(default_factory=dict)  # a(n) = sum P_r(n) r^n
    values: tuple[Rational, ...] = ()  # a(start), a(start+1), ... tính trực tiếp
    verified: bool | None = None


def series(numerator: Polynomial, denominator: Polynomial, count: int) -> list[Rational]:
    """`count` hệ số đầu của numerator/denominator (yêu cầu denominator[0] = 1)."""
    out: list[Rational] = []
    for m in range(count):
        value = numerator[m]
        for i in range(1, min(m, denominator.degree) + 1):
            value = value - denominator[i] * out[m - i]
        out.append(value)
    return out


def _linear_factor(r: Rational) -> Polynomial:
    return Polynomial([Rational(1), -r])  # 1 - r x


def _forcing_fraction(forcing: ExpPoly, start: int) -> tuple[Polynomial, Polynomial]:
    """F(x) = sum_{m>=0} f(start+m) x^m = N/D."""
    num, den = Polynomial(), Polynomial([1])
    for s, p in forcing.items():
        d = p.degree
        head = Polynomial([p(start + m) * s ** (start + m) for m in range(d + 1)])
        factor = _linear_factor(s) ** (d + 1)
        part = Polynomial([(head * factor)[i] for i in range(d + 1)])
        num, den = num * factor + part * den, den * factor
    return num, den


def _binomial_in_m(j: int) -> Polynomial:
    """C(m+j-1, j-1) viết thành đa thức theo m."""
    result = Polynomial([1])
    for t in range(1, j):
        result = result * Polynomial([1, Rational(1, t)])  # (m + t) / t
    return result


def solve_generating(c: Classification) -> GeneratingSolution:
    if c.kind not in (RecurrenceType.LINEAR_HOMOGENEOUS, RecurrenceType.LINEAR_NON_HOMOGENEOUS):
        return GeneratingSolution("unsupported", "không phải truy hồi tuyến tính hệ số hằng")
    if c.valid_from is None:
        return GeneratingSolution("unsupported", "cần điều kiện đầu để lập hàm sinh")
    coeffs = c.coefficients
    k = len(coeffs)
    forcing_degree = sum(p.degree + 1 for p in c.forcing.values())
    if k + forcing_degree > MAX_DEN_DEGREE:
        return GeneratingSolution("unsupported", f"mẫu số vượt bậc {MAX_DEN_DEGREE}")

    start = c.valid_from - k
    head = [c.problem.initial_conditions[start + m] for m in range(k)]
    values = list(head)
    for n in range(c.valid_from, c.valid_from + VERIFY_TERMS):
        nxt = sum((h * values[-i] for i, h in enumerate(coeffs, 1)), Rational(0))
        values.append(nxt + evaluate(c.forcing, n))

    q = Polynomial([Rational(1)] + [-h for h in coeffs])
    initial = Polynomial([
        head[m] - sum((coeffs[i - 1] * head[m - i] for i in range(1, m + 1)), Rational(0))
        for m in range(k)
    ])
    f_num, f_den = _forcing_fraction(c.forcing, start)
    skipped = Polynomial([evaluate(c.forcing, start + m) for m in range(k)])
    num = (initial - skipped) * f_den + f_num
    den = q * f_den
    common = poly_gcd(num, den)
    num, den = num.exact_div(common), den.exact_div(common)
    scale = den[0].inverse()
    num, den = num * scale, den * scale

    # F6: khai triển chuỗi của phân thức phải trùng các số hạng tính trực tiếp
    series_ok = series(num, den, len(values)) == values

    def result(status: str, reason: str = "", **extra: object) -> GeneratingSolution:
        return GeneratingSolution(status, reason, num, den, start, values=tuple(values),
                                  **extra)  # type: ignore[arg-type]

    # Phan tich mau da rut gon; cuc bi triet tieu khong can tim nghiem.
    # Tach cac co so ve phai da biet truoc (tranh tich he so qua lon).
    known: list[tuple[Rational, int]] = []
    rest = den
    for r in sorted(c.forcing):
        multiplicity = 0
        while rest.degree >= 1:
            quotient, remainder = divmod(rest, _linear_factor(r))
            if not remainder.is_zero():
                break
            rest, multiplicity = quotient, multiplicity + 1
        if multiplicity:
            known.append((r, multiplicity))
    try:
        remaining = rational_roots(Polynomial(reversed(rest.coeffs)))
    except RootSearchTooLarge as error:
        return result("unsupported", str(error), verified=series_ok)
    if sum(m for _, m in remaining) != rest.degree:
        return _quadratic_partial(num, den, start, values, series_ok, result, rest, known)
    factors = sorted(known + remaining)

    basis = [(r, j) for r, m in factors for j in range(1, m + 1)]
    images = [den.exact_div(_linear_factor(r) ** j) for r, j in basis]
    size = len(basis)
    amounts = solve_system([[img[row] for img in images] for row in range(size)],
                           [num[row] for row in range(size)])
    partial = tuple((r, j, a) for (r, j), a in zip(basis, amounts))

    # A_rj C(m+j-1, j-1) r^m với m = n - start
    terms: ExpPoly = {}
    shift = Polynomial([-start, 1])  # n - start
    for r, j, amount in partial:
        in_m = _binomial_in_m(j)
        in_n = sum((shift ** t * coef for t, coef in enumerate(in_m.coeffs)), Polynomial())
        terms = add(terms, {r: in_n * (amount * r ** -start)})

    verified = series_ok and all(evaluate(terms, start + m) == v for m, v in enumerate(values))
    return result("success", partial=partial, terms=terms, verified=verified)


class GeneratingResultFactory(Protocol):
    def __call__(self, status: str, reason: str = "", **extra: object) -> GeneratingSolution: ...


def _quadratic_partial(num: Polynomial, den: Polynomial, start: int, values: list[Rational], series_ok: bool, result: GeneratingResultFactory, rest: Polynomial, known: list[tuple[Rational, int]]) -> GeneratingSolution:
    """Tách A(x) với nhiều trường bậc hai: hệ hệ số chuỗi thay hệ đa thức Q[x].

    Cột (r,j) có hệ số x^m = C(m+j-1,j-1)*r^m. Khi các cực
    đều phân tích được và phân thức thực sự, khớp deg(den) hệ số
    đầu xác định duy nhất phân thức đơn giản.
    """
    try:
        roots, unresolved = exact_roots(Polynomial(reversed(rest.coeffs)))
        roots = [(Quadratic(r), m) for r, m in known] + roots
    except (RootSearchTooLarge, RadicandTooLarge) as error:
        return result("unsupported", str(error), verified=series_ok)
    size = den.degree
    if unresolved or sum(m for _, m in roots) != size:
        return result("unsupported", "mẫu số còn nhân tử chưa giải được", verified=series_ok)
    if num.degree >= den.degree:
        return result("unsupported", "hàm sinh có phần đa thức hữu hạn chưa hỗ trợ", verified=series_ok)
    basis = [(r, j) for r, multiplicity in roots for j in range(1, multiplicity + 1)]
    matrix = [[r ** m * comb(m + j - 1, j - 1) for r, j in basis] for m in range(size)]
    amounts = solve_conjugate_system(basis, matrix, series(num, den, size))
    partial = tuple((r, j, a) for (r, j), a in zip(basis, amounts))
    shift = Polynomial([-start, 1])
    by_root: dict[Quadratic, list[Quadratic]] = {}
    for r, j, amount in partial:
        in_m = _binomial_in_m(j)
        in_n = sum((shift ** t * coef for t, coef in enumerate(in_m.coeffs)), Polynomial())
        coefficients = by_root.setdefault(r, [])
        coefficients.extend([Quadratic(0)] * max(0, j - len(coefficients)))
        scale = amount * r ** -start
        for t, coef in enumerate(in_n.coeffs):
            coefficients[t] += scale * coef
    terms: QuadraticTerms = {}
    for r, coefficients in by_root.items():
        while coefficients and coefficients[-1].is_zero():
            coefficients.pop()
        if coefficients:
            terms[r] = QuadraticPolynomial(tuple(coefficients))
    verified = series_ok and all(evaluate(terms, start + m) == v for m, v in enumerate(values))
    return result("success", partial=partial, terms=terms, verified=verified)
