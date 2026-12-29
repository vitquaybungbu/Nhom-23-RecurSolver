"""M4.6: extract coefficients of a rational generating function via M6.

All coefficients are exact; no symbolic solver or floating-point arithmetic.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from ..algebra.polynomial import Polynomial
from ..algebra.rational import Rational
from ..fast_compute.fiduccia import nth_term_fiduccia
from .generating_function import GeneratingFunctionResult


def _fraction(value: Rational) -> Fraction:
    return Fraction(value.num, value.den)


@dataclass(frozen=True)
class GeneratingCoefficients:
    """Compiled representation A(x) = Q(x) + R(x)/D(x), deg R < deg D."""

    start: int
    polynomial: Polynomial
    coefficients: tuple[Fraction, ...]
    initial: tuple[Fraction, ...]

    def value(self, n: int) -> Rational:
        """Return a_n at the original (not shifted) index n."""
        if isinstance(n, bool) or not isinstance(n, int):
            raise ValueError("Chi so phai la so nguyen.")
        if n < self.start:
            raise ValueError("Chi so nam truoc moc bat dau cua ham sinh.")
        m = n - self.start
        value = self.polynomial[m]
        if not self.coefficients:
            return value
        tail = Fraction(nth_term_fiduccia(self.coefficients, self.initial, m))
        return value + Rational(tail.numerator, tail.denominator)


def compile_generating_coefficients(result: GeneratingFunctionResult) -> GeneratingCoefficients:
    """Prepare an exact coefficient evaluator; reuse it for multiple queries."""
    if result.status != "success" or result.start is None:
        raise ValueError("Can ket qua ham sinh thanh cong va moc bat dau.")
    numerator, denominator = result.numerator, result.denominator
    if numerator is None or denominator is None or denominator[0].is_zero():
        raise ValueError("Ham sinh can tu so va mau so co he so hang khac 0.")
    # Chia da thuc de xu ly ca phan thuc khong thuc su (deg N >= deg D).
    polynomial, remainder = divmod(numerator, denominator)
    k = denominator.degree
    if remainder.is_zero():
        return GeneratingCoefficients(result.start, polynomial, (), ())
    d0 = denominator[0]
    coeffs = tuple(_fraction(-denominator[j] / d0) for j in range(1, k + 1))
    initial: list[Fraction] = []
    for m in range(k):
        value = _fraction(remainder[m] / d0)
        for j in range(1, m + 1):
            value += coeffs[j - 1] * initial[m - j]
        initial.append(value)
    return GeneratingCoefficients(result.start, polynomial, coeffs, tuple(initial))
