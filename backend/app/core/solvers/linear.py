"""M4.1-M4.3, M4.7 - Truy hoi tuyen tinh he so hang, nghiem dac trung HUU TI.

a(n) = sum_i c_i a(n-i) + sum_s P_s(n) s^n.
Nghiem = thuan nhat  sum_r (sum_{j<m_r} b_rj n^j) r^n
       + rieng       sum_s n^{m_s} Q_s(n) s^n   (deg Q_s = deg P_s, m_s = boi cua s).
Cong thuc dung voi n >= start; start = valid_from - k.
He dieu kien dau co ma tran Vandermonde suy rong (r != 0 vi c_k != 0) => nghiem duy nhat.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from ..algebra.polynomial import Polynomial
from ..algebra.rational import Rational
from ..classifier.classifier import Classification, RecurrenceType
from ..classifier.exppoly import ExpPoly, add
from .roots import RootSearchTooLarge, rational_roots

VERIFY_TERMS = 100


@dataclass(frozen=True)
class Solution:
    status: str  # "success" | "unsupported"
    reason: str = ""
    roots: tuple[tuple[Rational, int], ...] = ()
    terms: ExpPoly = field(default_factory=dict)  # a(n) = sum P_r(n) r^n
    free_basis: tuple[tuple[int, Rational], ...] = ()  # (j, r): n^j r^n, hang so tu do
    start: int | None = None  # cong thuc dung voi n >= start
    exceptions: dict[int, Rational] = field(default_factory=dict)
    verified: bool | None = None  # doi chieu VERIFY_TERMS so hang tinh truc tiep
    steps: tuple[tuple[str, str], ...] = ()  # (tieu de, cong thuc) cho M8

    def value(self, n: int) -> Rational:
        if n in self.exceptions:
            return self.exceptions[n]
        if self.status != "success" or self.start is None or n < self.start:
            raise ValueError("khong co cong thuc cho chi so nay")
        return evaluate(self.terms, n)


def evaluate(terms: ExpPoly, n: int) -> Rational:
    total = Rational(0)
    for r, p in terms.items():
        total = total + p(n) * r ** n
    return total


def solve_system(matrix: list[list[Rational]], rhs: list[Rational]) -> list[Rational]:
    """Gauss-Jordan tren Q cho he vuong co nghiem duy nhat."""
    size = len(rhs)
    rows = [row + [b] for row, b in zip(matrix, rhs)]
    for col in range(size):
        pivot = next((i for i in range(col, size) if not rows[i][col].is_zero()), None)
        if pivot is None:
            raise ValueError("ma tran suy bien")
        rows[col], rows[pivot] = rows[pivot], rows[col]
        inv = rows[col][col].inverse()
        rows[col] = [x * inv for x in rows[col]]
        for i in range(size):
            factor = rows[i][col]
            if i != col and not factor.is_zero():
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[col])]
    return [row[-1] for row in rows]


def _particular(coeffs: tuple[Rational, ...], s: Rational, p: Polynomial, m: int) -> Polynomial:
    """n^m Q(n) sao cho y = n^m Q(n) s^n thoa y(n) - sum c_i y(n-i) = p(n) s^n."""
    images = []
    for t in range(m, m + p.degree + 1):
        image = Polynomial.x() ** t
        for i, c in enumerate(coeffs, 1):
            image = image - Polynomial([-i, 1]) ** t * (c * s ** -i)
        images.append(image)
    size = p.degree + 1
    q = solve_system([[img[row] for img in images] for row in range(size)], [p[row] for row in range(size)])
    return Polynomial([Rational(0)] * m + q)


def format_terms(terms: ExpPoly) -> str:
    parts = []
    for r, p in sorted(terms.items(), key=lambda t: t[0]):
        poly = str(p).replace("x", "n")
        if r == 1:
            parts.append(f"({poly})")
        else:
            base = str(r) if r.is_integer() and r > 0 else f"({r})"
            parts.append(f"({poly})*{base}^n")
    return " + ".join(parts) or "0"


def solve_linear(c: Classification) -> Solution:
    if c.kind not in (RecurrenceType.LINEAR_HOMOGENEOUS, RecurrenceType.LINEAR_NON_HOMOGENEOUS):
        return Solution("unsupported", "khong phai truy hoi tuyen tinh he so hang")
    chi = c.characteristic_polynomial()
    k = chi.degree
    try:
        roots = tuple(rational_roots(chi))
    except RootSearchTooLarge as error:
        return Solution("unsupported", str(error))
    steps = [("Phuong trinh dac trung", str(chi).replace("x", "r") + " = 0")]
    if sum(m for _, m in roots) < k:
        return Solution("unsupported", "co nghiem vo ti hoac phuc (chua ho tro)",
                        roots=roots, steps=tuple(steps))
    steps.append(("Nghiem va boi", ", ".join(f"r = {r} (boi {m})" for r, m in roots)))
    basis = [(j, r) for r, m in roots for j in range(m)]

    mults = dict(roots)
    particular: ExpPoly = {}
    for s, p in c.forcing.items():
        particular = add(particular, {s: _particular(c.coefficients, s, p, mults.get(s, 0))})
    if particular:
        steps.append(("Nghiem rieng", format_terms(particular)))

    problem = c.problem
    if not problem.initial_conditions:
        return Solution("success", roots=roots, terms=particular, free_basis=tuple(basis),
                        steps=tuple(steps))

    assert c.valid_from is not None
    start = c.valid_from - k
    given = problem.initial_conditions
    indices = range(start, c.valid_from)
    matrix = [[Rational(n) ** j * r ** n for j, r in basis] for n in indices]
    target = [given[n] - evaluate(particular, n) for n in indices]
    betas = solve_system(matrix, target)
    steps.append(("He dieu kien dau", "; ".join(f"a({n}) = {given[n]}" for n in indices)))

    terms = particular
    for (j, r), beta in zip(basis, betas):
        terms = add(terms, {r: Polynomial.monomial(beta, j)})
    steps.append(("Cong thuc", f"a(n) = {format_terms(terms)}, n >= {start}"))

    # F6: tinh truc tiep tu truy hoi roi so voi cong thuc
    window = [given[n] for n in indices]
    verified = all(evaluate(terms, n) == given[n] for n in indices)
    for n in range(c.valid_from, c.valid_from + VERIFY_TERMS):
        nxt = sum((h * window[-i] for i, h in enumerate(c.coefficients, 1)), Rational(0))
        nxt = nxt + evaluate(c.forcing, n)
        verified = verified and evaluate(terms, n) == nxt
        window = window[1:] + [nxt]

    return Solution("success", roots=roots, terms=terms, start=start,
                    exceptions={n: v for n, v in given.items() if n < start},
                    verified=verified, steps=tuple(steps))
