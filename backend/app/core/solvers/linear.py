"""M4.1-M4.3, M4.7 - Truy hoi tuyen tinh he so hang, nghiem huu ti va nghiem bac hai.

a(n) = sum_i c_i a(n-i) + sum_s P_s(n) s^n.
Nghiem = thuan nhat  sum_r (sum_{j<m_r} b_rj n^j) r^n
       + rieng       sum_s n^{m_s} Q_s(n) s^n   (deg Q_s = deg P_s, m_s = boi cua s).
Cong thuc dung voi n >= start; start = valid_from - k.
He dieu kien dau co ma tran Vandermonde suy rong (r != 0 vi c_k != 0) => nghiem duy nhat.
"""
from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from typing import TypeVar, cast, overload

from ..algebra.polynomial import Polynomial
from ..algebra.quadratic import Quadratic, RadicandTooLarge
from ..algebra.rational import Rational
from ..classifier.classifier import Classification, RecurrenceType
from ..classifier.exppoly import ExpPoly, add
from .quadratic_roots import exact_roots
from .roots import RootSearchTooLarge, rational_roots
from .sturm import RootInterval, SturmLimit, isolate_real_roots

VERIFY_TERMS = 100
Scalar = Rational | Quadratic
FieldScalar = TypeVar("FieldScalar", Rational, Quadratic)


@dataclass(frozen=True)
class QuadraticPolynomial:
    """He so tang dan theo bac, so hoc chinh xac trong mot truong bac hai."""
    coeffs: tuple[Quadratic, ...]

    def __getitem__(self, power: int) -> Quadratic:
        return self.coeffs[power] if 0 <= power < len(self.coeffs) else Quadratic(0)

    def __call__(self, n: int) -> Quadratic:
        result = Quadratic(0)
        for coefficient in reversed(self.coeffs):
            result = result * n + coefficient
        return result


QuadraticTerms = dict[Quadratic, QuadraticPolynomial]


@dataclass(frozen=True)
class Solution:
    status: str  # "success" | "unsupported"
    reason: str = ""
    roots: tuple[tuple[Scalar, int], ...] = ()
    terms: ExpPoly | QuadraticTerms = field(default_factory=dict)  # a(n) = sum P_r(n) r^n
    free_basis: tuple[tuple[int, Scalar], ...] = ()  # (j, r): n^j r^n, hang so tu do
    start: int | None = None  # cong thuc dung voi n >= start
    exceptions: dict[int, Rational] = field(default_factory=dict)
    verified: bool | None = None  # doi chieu VERIFY_TERMS so hang tinh truc tiep
    steps: tuple[tuple[str, str], ...] = ()  # (tieu de, cong thuc) cho M8
    real_root_intervals: tuple[RootInterval, ...] = ()  # chẩn đoán khi chưa có dạng tường minh

    @property
    def uses_quadratic(self) -> bool:
        return any(isinstance(root, Quadratic) for root, _ in self.roots)

    def value(self, n: int) -> Scalar:
        if n in self.exceptions:
            return self.exceptions[n]
        if self.status != "success" or self.start is None or n < self.start:
            raise ValueError("khong co cong thuc cho chi so nay")
        return evaluate(self.terms, n)


def sum_exact(values: Iterable[Scalar]) -> Scalar:
    """Gom theo d truoc khi cong; cac phan can cua cap lien hop triet tieu.

    Neu van con hai can doc lap, kieu Scalar khong bieu dien duoc:
    bao loi thay vi bo qua phan vo ti.
    """
    total = Rational(0)
    radicals: dict[int, Rational] = {}
    for value in values:
        if isinstance(value, Quadratic):
            total += value.a
            if not value.is_rational():
                radicals[value.d] = radicals.get(value.d, Rational(0)) + value.b
        else:
            total += value
    remaining = [(d, b) for d, b in radicals.items() if not b.is_zero()]
    if not remaining:
        return total
    if len(remaining) != 1:
        raise ValueError("tong chua nhieu can khong triet tieu")
    d, b = remaining[0]
    return Quadratic(total, b, d)


@overload
def evaluate(terms: ExpPoly, n: int) -> Rational: ...


@overload
def evaluate(terms: QuadraticTerms, n: int) -> Scalar: ...


def evaluate(terms: ExpPoly | QuadraticTerms, n: int) -> Scalar:
    return sum_exact(p(n) * r ** n for r, p in terms.items())


def solve_system(matrix: list[list[FieldScalar]], rhs: list[FieldScalar]) -> list[FieldScalar]:
    """Gauss-Jordan tren Q hoac mot truong Q(sqrt(d))."""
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


def solve_conjugate_system(basis: list[tuple[Quadratic, int]],
                           matrix: list[list[Quadratic]],
                           rhs: list[Rational]) -> list[Quadratic]:
    """Giai he co cot huu ti hoac cap cot lien hop, ve phai huu ti.

    Neu z = a+b*sqrt(d), he so beta = u+v*sqrt(d) thi
    beta*z + conjugate(beta*z) = 2*a*u + 2*d*b*v.
    Thay moi cap cot lien hop bang hai cot huu ti, giai tren Q.
    Tra he so theo dung thu tu basis, khong mo rong kieu Quadratic.
    """
    positions = {key: i for i, key in enumerate(basis)}
    pairs: list[tuple[int, int | None]] = []
    handled: set[int] = set()
    for i, (root, power) in enumerate(basis):
        if i in handled:
            continue
        j = None if root.is_rational() else positions[(root.conjugate(), power)]
        pairs.append((i, j))
        if j is not None:
            handled.add(j)
    rational_matrix: list[list[Rational]] = []
    for row in matrix:
        converted = []
        for i, j in pairs:
            z = row[i]
            if j is None:
                if not z.is_rational():
                    raise ValueError("cot cua nghiem huu ti khong huu ti")
                converted.append(z.a)
            else:
                if row[j] != z.conjugate():
                    raise ValueError("cot khong lien hop")
                converted.extend((2*z.a, 2*basis[i][0].d*z.b))
        rational_matrix.append(converted)
    solved = iter(solve_system(rational_matrix, rhs))
    amounts = [Quadratic(0)] * len(basis)
    for i, j in pairs:
        a = next(solved)
        if j is None:
            amounts[i] = Quadratic(a)
        else:
            amounts[i] = Quadratic(a, next(solved), basis[i][0].d)
            amounts[j] = amounts[i].conjugate()
    return amounts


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


def _particular_terms(c: Classification, mults: dict[Rational, int]) -> ExpPoly:
    """Nghiem rieng huu ti, ke ca khi phan thuan nhat co nghiem vo ti/phuc."""
    return {s: _particular(c.coefficients, s, p, mults.get(s, 0))
            for s, p in c.forcing.items()}


def format_terms(terms: ExpPoly | QuadraticTerms) -> str:
    if any(isinstance(r, Quadratic) for r in terms):
        parts = []
        for r, p in cast(QuadraticTerms, terms).items():
            for j, coefficient in enumerate(p.coeffs):
                if not coefficient.is_zero():
                    power = f"*n^{j}" if j else ""
                    parts.append(f"({coefficient}){power}*({r})^n")
        return " + ".join(parts) or "0"
    parts = []
    for root, polynomial in sorted(cast(ExpPoly, terms).items(), key=lambda t: t[0]):
        poly = str(polynomial).replace("x", "n")
        if root == 1:
            parts.append(f"({poly})")
        else:
            base = str(root) if root.is_integer() and root > 0 else f"({root})"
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
        return _solve_quadratic(c, chi, roots, steps)
    steps.append(("Nghiem va boi", ", ".join(f"r = {r} (boi {m})" for r, m in roots)))
    basis = [(j, r) for r, m in roots for j in range(m)]

    particular = _particular_terms(c, dict(roots))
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


def _solve_quadratic(c: Classification, chi: Polynomial,
                     rational: tuple[tuple[Rational, int], ...],
                     steps: list[tuple[str, str]]) -> Solution:
    """Nhanh nghiem bac hai, ve phai exp-poly huu ti."""
    try:
        found, unresolved = exact_roots(chi)
    except (RootSearchTooLarge, RadicandTooLarge) as error:
        return Solution("unsupported", str(error), roots=rational, steps=tuple(steps))
    if unresolved or sum(m for _, m in found) != chi.degree:
        try:
            intervals = isolate_real_roots(chi)
            reason = f"con nhan tu da thuc chua giai duoc; Sturm: {len(intervals)} nghiem thuc phan biet"
            return Solution("unsupported", reason, roots=rational, steps=tuple(steps),
                            real_root_intervals=intervals)
        except SturmLimit:
            return Solution("unsupported", "con nhan tu chua giai duoc; vuot gioi han Sturm",
                            roots=rational, steps=tuple(steps))
    roots = tuple(found)
    steps.append(("Nghiem va boi", ", ".join(f"r = {r} (boi {m})" for r, m in roots)))
    basis = [(j, r) for r, m in roots for j in range(m)]
    # Co so cua ve phai huu ti: chi cac nghiem huu ti co the gay cong huong.
    particular = _particular_terms(c, dict(rational))
    if particular:
        steps.append(("Nghiem rieng", format_terms(particular)))
    given = c.problem.initial_conditions
    if not given:
        return Solution("success", roots=roots, terms=particular,
                        free_basis=tuple(basis), steps=tuple(steps))

    assert c.valid_from is not None
    start = c.valid_from - chi.degree
    indices = range(start, c.valid_from)
    if any(n not in given for n in indices):
        return Solution("unsupported", "thieu dieu kien dau lien tiep",
                        roots=roots, steps=tuple(steps))
    matrix = [[r ** n * Rational(n) ** j
               for j, r in basis] for n in indices]
    target = [given[n] - evaluate(particular, n) for n in indices]
    betas = solve_conjugate_system([(r, j) for j, r in basis], matrix, target)
    steps.append(("He dieu kien dau", "; ".join(f"a({n}) = {given[n]}" for n in indices)))

    terms: QuadraticTerms = {
        Quadratic(s): QuadraticPolynomial(tuple(Quadratic(a) for a in p.coeffs))
        for s, p in particular.items()
    }
    offset = 0
    for r, m in roots:
        p = terms.get(r, QuadraticPolynomial(()))
        # Cong phan thuan nhat vao nghiem rieng; giu cac bac cong huong >= m.
        coefficients = tuple(p[j] + (betas[offset + j] if j < m else Quadratic(0))
                             for j in range(max(m, len(p.coeffs))))
        offset += m
        if any(not q.is_zero() for q in coefficients):
            terms[r] = QuadraticPolynomial(coefficients)
        else:
            terms.pop(r, None)
    steps.append(("Cong thuc", f"a(n) = {format_terms(terms)}, n >= {start}"))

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
