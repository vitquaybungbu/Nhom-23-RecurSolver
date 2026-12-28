"""M4.6 - Ham sinh thuong cho truy hoi tuyen tinh he so hang.

Voi moc bat dau s va dieu kien dau a_s,...,a_{s+k-1}, module tra ve
A_s(x) = sum_{m>=0} a_{s+m} x^m = N(x)/D(x).

Khong dung SymPy: moi phep toan da thuc su dung Algebra Engine M3 (Polynomial,
Rational). Voi ve phai f(n)=sum P_r(n) r^n, ham sinh cua phan f(n) bat dau tu
n=s+k duoc tinh bang toan tu Euler theta=x*d/dx tren 1/(1-r*x).
"""
from __future__ import annotations

from dataclasses import dataclass
from math import comb

from ..algebra.polynomial import Polynomial
from ..algebra.rational import Rational
from ..classifier.classifier import Classification, RecurrenceType
from ..classifier.exppoly import ExpPoly


@dataclass(frozen=True)
class _RF:
    """Phan thuc chua rut gon N/D, voi N,D la da thuc he so Rational."""
    numerator: Polynomial
    denominator: Polynomial

    def __post_init__(self) -> None:
        if self.denominator.is_zero():
            raise ZeroDivisionError("mau ham sinh bang da thuc 0")

    def __add__(self, other: _RF) -> _RF:
        return _RF(
            self.numerator * other.denominator + other.numerator * self.denominator,
            self.denominator * other.denominator,
        )

    def __mul__(self, other: _RF) -> _RF:
        return _RF(self.numerator * other.numerator,
                   self.denominator * other.denominator)

    def scale(self, value: Rational) -> _RF:
        return _RF(self.numerator * value, self.denominator)


@dataclass(frozen=True)
class GeneratingFunctionResult:
    status: str  # success | unsupported
    reason: str = ""
    start: int | None = None
    numerator: Polynomial | None = None
    denominator: Polynomial | None = None
    steps: tuple[tuple[str, str], ...] = ()

    @property
    def expression(self) -> str | None:
        if self.status != "success" or self.numerator is None or self.denominator is None:
            return None
        return f"({self.numerator})/({self.denominator})"

    def to_dict(self) -> dict[str, object]:
        if self.status != "success":
            return {"status": self.status, "reason": self.reason}
        assert self.numerator is not None and self.denominator is not None
        return {
            "status": self.status,
            "start": self.start,
            "numerator": [str(c) for c in self.numerator.coeffs],
            "denominator": [str(c) for c in self.denominator.coeffs],
            "expression": self.expression,
            "steps": [{"title": title, "formula": formula} for title, formula in self.steps],
        }


def _x_times(p: Polynomial) -> Polynomial:
    return Polynomial([Rational(0), *p.coeffs])


def _poly_power_linear(base: Rational, exponent: int) -> Polynomial:
    """(1-base*x)^exponent."""
    result = Polynomial([1])
    factor = Polynomial([1, -base])
    for _ in range(exponent):
        result = result * factor
    return result


def _theta_numerator(base: Rational, degree: int) -> Polynomial:
    """N_j trong theta^j(1/(1-rx)) = N_j/(1-rx)^(j+1)."""
    numerator = Polynomial([1])
    for j in range(degree):
        # N_(j+1) = x * ((1-rx) N'_j + (j+1) r N_j)
        numerator = _x_times(
            Polynomial([1, -base]) * numerator.derivative()
            + numerator * (Rational(j + 1) * base)
        )
    return numerator


def _shift_polynomial(poly: Polynomial, shift: int) -> Polynomial:
    """Tra P(x+shift), dung khai trien nhi thuc va he so Rational."""
    out = [Rational(0)] * (poly.degree + 1)
    for degree, coefficient in enumerate(poly.coeffs):
        for power in range(degree + 1):
            # coefficient * binom(degree,power) * shift^(degree-power)
            out[power] = out[power] + coefficient * Rational(comb(degree, power)) * Rational(shift) ** (degree - power)
    return Polynomial(out)


def _polynomial_sequence_gf(poly: Polynomial, base: Rational) -> _RF:
    """Ham sinh cua poly(m)*base^m, m>=0, dung mau chung toi thieu."""
    if poly.is_zero():
        return _RF(Polynomial(), Polynomial([1]))
    degree_max = poly.degree
    denominator = _poly_power_linear(base, degree_max + 1)
    numerator = Polynomial()
    for degree, coefficient in enumerate(poly.coeffs):
        if coefficient.is_zero():
            continue
        term = _theta_numerator(base, degree)
        term = term * _poly_power_linear(base, degree_max - degree)
        numerator = numerator + term * coefficient
    return _RF(numerator, denominator)


def _forcing_tail_gf(forcing: ExpPoly, first_index: int) -> _RF:
    """Ham sinh sum_{m>=0} f(first_index+m)*x^m."""
    result = _RF(Polynomial(), Polynomial([1]))
    for base, polynomial in forcing.items():
        shifted = _shift_polynomial(polynomial, first_index)
        component = _polynomial_sequence_gf(shifted, base)
        component = component.scale(base ** first_index)
        result = result + component
    return result


def solve_generating_function(classification: Classification) -> GeneratingFunctionResult:
    """Tinh ham sinh thuong tuan tu cua truy hoi tuyen tinh.

    Quy uoc chi so: neu dieu kien dau bat dau tai s, ket qua la
    A_s(x)=a_s+a_(s+1)x+... . Phai co du k dieu kien dau lien tiep.
    """
    if classification.kind not in (
        RecurrenceType.LINEAR_HOMOGENEOUS,
        RecurrenceType.LINEAR_NON_HOMOGENEOUS,
    ):
        return GeneratingFunctionResult("unsupported", "M4.6 chi ap dung cho truy hoi tuyen tinh he so hang.")

    coeffs = classification.coefficients
    order = len(coeffs)
    if order == 0:
        return GeneratingFunctionResult("unsupported", "Khong xac dinh duoc bac truy hoi.")

    initial = classification.problem.initial_conditions
    if len(initial) != order:
        return GeneratingFunctionResult("unsupported", f"Can dung {order} dieu kien dau lien tiep de lap ham sinh.")
    start = min(initial)
    expected = list(range(start, start + order))
    if sorted(initial) != expected:
        return GeneratingFunctionResult("unsupported", "Dieu kien dau phai lien tiep va bat dau tai moc nho nhat.")

    # D(x)=1-c1*x-...-ck*x^k.
    denominator = Polynomial([1] + [-c for c in coeffs])

    # He so bien cua A(x)D(x) voi 0 <= m < k.
    boundary = []
    for m in range(order):
        value = initial[start + m]
        for lag in range(1, min(order, m) + 1):
            value = value - coeffs[lag - 1] * initial[start + m - lag]
        boundary.append(value)
    numerator_boundary = Polynomial(boundary)

    steps: list[tuple[str, str]] = [
        ("Chuan hoa chi so", f"A(x) = sum_{{m>=0}} a_{{{start}+m}} x^m"),
        ("Mau so truy hoi", f"D(x) = {denominator}"),
        ("Dieu kien dau", f"B(x) = {numerator_boundary}"),
    ]

    # f(n) chi tac dong tu n=start+order tro di.
    forcing = classification.forcing
    if forcing:
        tail = _forcing_tail_gf(forcing, start + order)
        # Nhan x^k de dua phan duoi ve dung bac trong A(x)D(x).
        xk = Polynomial([Rational(0)] * order + [Rational(1)])
        forcing_term = _RF(tail.numerator * xk, tail.denominator)
        rhs = _RF(numerator_boundary, Polynomial([1])) + forcing_term
        steps.append(("Ham sinh ve phai", f"x^{order} * F_{{tail}}(x), voi F_{{tail}}(x) = {tail.numerator}/{tail.denominator}"))
    else:
        rhs = _RF(numerator_boundary, Polynomial([1]))

    result = _RF(rhs.numerator, rhs.denominator * denominator)
    steps.append(("Ham sinh ket qua", f"A(x) = ({result.numerator})/({result.denominator})"))
    return GeneratingFunctionResult(
        "success", start=start, numerator=result.numerator,
        denominator=result.denominator, steps=tuple(steps),
    )
