"""M4 - Nghiem huu ti kem boi: Yun (M3.5) + dinh ly nghiem huu ti."""
from __future__ import annotations

from math import gcd, isqrt

from ..algebra.polynomial import Polynomial
from ..algebra.rational import Rational
from ..algebra.square_free import square_free

MAX_ROOT_SEARCH = 10**12  # gioi han he so de chia thu tim uoc


class RootSearchTooLarge(Exception):
    pass


def _divisors(n: int) -> list[int]:
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return small + [n // d for d in small]


def _roots_of_square_free(f: Polynomial) -> list[Rational]:
    roots: list[Rational] = []
    if f[0].is_zero():
        roots.append(Rational(0))
        f = f.exact_div(Polynomial.x())
    if f.degree < 1:
        return roots
    lcm = 1
    for c in f.coeffs:
        lcm = lcm * c.den // gcd(lcm, c.den)
    a0, an = abs(f[0].num * (lcm // f[0].den)), lcm  # f monic
    if a0 > MAX_ROOT_SEARCH or an > MAX_ROOT_SEARCH:
        raise RootSearchTooLarge("he so qua lon de tim nghiem huu ti")
    candidates = {Rational(s * p, q) for p in _divisors(a0) for q in _divisors(an) for s in (1, -1)}
    return roots + [r for r in sorted(candidates) if f(r) == 0]


def rational_roots(p: Polynomial) -> list[tuple[Rational, int]]:
    """[(nghiem, boi)] tang dan theo nghiem. Tong boi < deg p => con nghiem vo ti/phuc."""
    _, factors = square_free(p)
    return sorted(((r, m) for f, m in factors for r in _roots_of_square_free(f)), key=lambda t: t[0])
