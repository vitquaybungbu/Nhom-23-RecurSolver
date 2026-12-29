"""M4.7: exact particular solution and root-free homogeneous remainder.

Uses M3 Rational/Polynomial and M6 Fiduccia; no symbolic solver dependency.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import comb

from ..algebra.polynomial import Polynomial
from ..algebra.rational import Rational
from ..classifier.classifier import Classification, RecurrenceType
from ..fast_compute.fiduccia import nth_term_fiduccia


@dataclass(frozen=True)
class ParticularTerm:
    base: Rational
    multiplicity: int
    polynomial: Polynomial  # includes the resonance factor n**multiplicity

    def value(self, n: int) -> Rational:
        return self.polynomial(n) * self.base ** n


def _operator_image(weights: tuple[Rational, ...], degree: int) -> Polynomial:
    """L_s(n^degree) = n^degree - sum c_i*s^(-i)*(n-i)^degree."""
    result = [Rational(0)] * (degree + 1)
    result[degree] = Rational(1)
    for i, weight in enumerate(weights, 1):
        if weight.is_zero():
            continue
        for j in range(degree + 1):
            result[j] -= weight * (comb(degree, j) * (-i) ** (degree - j))
    return Polynomial(result)


def _multiplicity(characteristic: Polynomial, base: Rational) -> int:
    factor = Polynomial([-base, 1])
    count = 0
    while characteristic.degree > 0:
        quotient, remainder = divmod(characteristic, factor)
        if not remainder.is_zero():
            break
        count += 1
        characteristic = quotient
    return count


def particular_solution(c: Classification) -> tuple[ParticularTerm, ...]:
    """Solve each forcing component by triangular coefficient matching.

    No full characteristic factorization and no initial conditions required.
    Every computed particular term is checked as a polynomial identity.
    """
    if (c.kind != RecurrenceType.LINEAR_NON_HOMOGENEOUS or not c.coefficients
            or c.coefficients[-1].is_zero() or not c.forcing):
        raise ValueError("Can truy hoi tuyen tinh khong thuan nhat he so hang")
    characteristic = c.characteristic_polynomial()
    terms = []
    for base, target in sorted(c.forcing.items()):
        if base.is_zero():
            raise ValueError("Co so forcing phai khac 0")
        if target.is_zero():
            continue
        m = _multiplicity(characteristic, base)
        weights = tuple(coef * base ** (-i) for i, coef in enumerate(c.coefficients, 1))
        remainder = target
        q = [Rational(0)] * (m + target.degree + 1)
        for j in range(target.degree, -1, -1):
            image = _operator_image(weights, m + j)
            if image.degree != j:
                raise ArithmeticError("Bac cua toan tu khong khop boi nghiem")
            q[m + j] = remainder[j] / image[j]
            remainder -= image * q[m + j]
        if not remainder.is_zero():
            raise ArithmeticError("Nghiem rieng khong thoa dong nhat thuc")
        terms.append(ParticularTerm(base, m, Polynomial(q)))
    return tuple(terms)


def _particular_value(terms: tuple[ParticularTerm, ...], n: int) -> Rational:
    return sum((term.value(n) for term in terms), Rational(0))


def _fraction(value: Rational) -> Fraction:
    return Fraction(value.num, value.den)


@dataclass(frozen=True)
class NonhomogeneousSolution:
    start: int
    coefficients: tuple[Rational, ...]
    particular: tuple[ParticularTerm, ...]
    homogeneous_initial: tuple[Rational, ...]

    def value(self, n: int) -> Rational:
        """Exact a_n = particular(n) + homogeneous(n), for n >= start."""
        if isinstance(n, bool) or not isinstance(n, int) or n < self.start:
            raise ValueError("Chi so phai la so nguyen >= start")
        h = Fraction(nth_term_fiduccia(
            tuple(map(_fraction, self.coefficients)),
            tuple(map(_fraction, self.homogeneous_initial)), n - self.start,
        ))
        return _particular_value(self.particular, n) + Rational(h.numerator, h.denominator)

    def to_dict(self) -> dict[str, object]:
        return {
            "start": self.start,
            "particular": [{"base": str(t.base), "multiplicity": t.multiplicity,
                            "polynomial": [str(x) for x in t.polynomial.coeffs]}
                           for t in self.particular],
            "homogeneous_coefficients": [str(x) for x in self.coefficients],
            "homogeneous_initial": [str(x) for x in self.homogeneous_initial],
            "representation": "particular_plus_homogeneous_recurrence",
        }


def solve_nonhomogeneous(c: Classification) -> NonhomogeneousSolution:
    """Return exact evaluable decomposition, not a root-based closed form."""
    terms = particular_solution(c)
    k = len(c.coefficients)
    given = c.problem.initial_conditions
    if not given or c.valid_from is None or c.problem.order != k:
        raise ValueError("Can bac truy hoi va dieu kien dau nhat quan")
    start = c.valid_from - k
    if start < 0 or min(given) != start or any(n not in given for n in range(start, start + k)):
        raise ValueError("Can k dieu kien dau lien tiep")
    initial = tuple(given[n] - _particular_value(terms, n) for n in range(start, start + k))
    result = NonhomogeneousSolution(start, c.coefficients, terms, initial)
    for n, value in given.items():
        if n >= start + k and result.value(n) != value:
            raise ValueError(f"Dieu kien dau tai {n} mau thuan voi truy hoi")
    return result
