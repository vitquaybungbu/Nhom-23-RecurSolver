"""M4 - Nghiem huu ti va bac hai (ke ca nhieu nhan tu bac hai).

Yun tach boi; dinh ly nghiem huu ti tach nhan tu bac mot. Voi phan
con lai bac >= 4, dung Kronecker gioi han: noi suy nhan tu nguyen
bac hai tu ba gia tri uoc, kiem tra chia het chinh xac tren Q[x].
Nhan tu bac >= 3 bat kha quy hoac vuot ngan sach van la unresolved.
"""
from __future__ import annotations

from itertools import product
from math import gcd, lcm

from ..algebra.polynomial import Polynomial
from ..algebra.quadratic import Quadratic, sqrt_rational
from ..algebra.rational import Rational
from ..algebra.square_free import square_free
from .roots import _divisors, _roots_of_square_free

Roots = list[tuple[Quadratic, int]]
MAX_FACTOR_DEGREE = 30
MAX_FACTOR_VALUE = 10**8
MAX_FACTOR_CANDIDATES = 50_000


def _quadratic_factor(f: Polynomial) -> Polynomial | None:
    """Tim nhan tu bac hai donic; khong tra ket qua gan dung.

    Neu f primitive nguyen thi moi nhan tu huu ti co dai dien primitive
    nguyen g chia f (Gauss). g(t) chia f(t) tai ba diem nguyen phan biet.
    Co the chon g(t0)>0 do dau tuy y. Duyet toi da MAX_FACTOR_CANDIDATES.
    """
    if not 4 <= f.degree <= MAX_FACTOR_DEGREE:
        return None
    scale = lcm(*(c.den for c in f.coeffs))
    integers = [c.num * (scale // c.den) for c in f.coeffs]
    content = gcd(*integers)
    primitive = Polynomial(a // content for a in integers)
    samples = []
    for t in range(-4, 5):
        value = abs(primitive(t).num)
        if 0 < value <= MAX_FACTOR_VALUE:
            divisors = sorted(set(_divisors(value)))
            samples.append((t, divisors))
    if len(samples) < 3:
        return None
    # Chon ba diem co it uoc nhat de giam so ung vien.
    (x0, d0), (x1, d1), (x2, d2) = sorted(samples, key=lambda s: (len(s[1]), abs(s[0]), s[0]))[:3]
    # Noi suy Newton: a2=(slope12-slope01)/(x2-x0), ...
    # Tinh tren so nguyen voi mau chung de loai nhanh he so khong nguyen.
    denom = (x1-x0)*(x2-x1)*(x2-x0)
    signed1 = d1 + [-d for d in d1]
    signed2 = d2 + [-d for d in d2]
    seen: set[Polynomial] = set()
    for count, (y0, y1, y2) in enumerate(product(d0, signed1, signed2)):
        if count >= MAX_FACTOR_CANDIDATES:
            break
        numer = (y2-y1)*(x1-x0) - (y1-y0)*(x2-x1)
        if not numer or numer % denom:
            continue
        a = numer // denom
        b_num = y1-y0
        if b_num % (x1-x0):
            continue
        b = b_num // (x1-x0) - a*(x0+x1)
        c = y0-a*x0*x0-b*x0
        if gcd(a,b,c) != 1:
            continue
        candidate = Polynomial([c,b,a]).monic()
        if candidate in seen:
            continue
        seen.add(candidate)
        if (f % candidate).is_zero():
            return candidate
    return None


def _append_quadratic(roots: Roots, f: Polynomial, multiplicity: int) -> None:
    linear, constant = f.monic()[1], f.monic()[0]
    root = sqrt_rational(linear * linear - constant * 4)
    half = Rational(1, 2)
    for sign in (1, -1):
        roots.append(((root * sign - linear) * half, multiplicity))


def exact_roots(p: Polynomial) -> tuple[Roots, list[tuple[Polynomial, int]]]:
    """([(nghiem, boi)], [(nhan tu chua giai duoc, boi)])."""
    _, factors = square_free(p)
    roots: Roots = []
    unresolved: list[tuple[Polynomial, int]] = []
    for f, multiplicity in factors:
        rest = f
        for r in _roots_of_square_free(f):
            roots.append((Quadratic(r), multiplicity))
            rest = rest.exact_div(Polynomial([-r, 1]))
        while rest.degree >= 4:
            factor = _quadratic_factor(rest)
            if factor is None:
                break
            _append_quadratic(roots, factor, multiplicity)
            rest = rest.exact_div(factor)
        if rest.degree == 2:
            _append_quadratic(roots, rest, multiplicity)
        elif rest.degree > 0:
            unresolved.append((rest, multiplicity))
    return roots, unresolved
