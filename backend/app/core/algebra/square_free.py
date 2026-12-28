"""M3.5 - Phan tich khong chinh phuong (square-free) tren Q[x], thuat toan Yun.

square_free(p) tra ve (c, [(f_i, i), ...]) sao cho
    p = c * prod f_i^i
voi c la he so dau cua p; f_i monic, deg f_i > 0, square-free, doi mot nguyen to
cung nhau; danh sach xep theo boi i tang dan. p = 0 -> ValueError.

Tinh dung (dac so 0): viet f = p/c = prod a_j^j. Truoc vong lap thu i, dat
    b = prod_{j>=i} a_j,   d = sum_{j>=i} (j-i) * a_j' * (b / a_j).
Moi a_k chia het moi hang tu cua d tru hang tu j = k, ma hang tu do bang 0 khi
k = i va nguyen to cung nhau voi a_k khi k > i. Vay gcd(b, d) = a_i.
Chia b va d cho a_i roi tru b' thi bat bien dung cho i + 1.
Tinh dung han: i vuot boi lon nhat thi b = 1; boi lon nhat <= deg p.
"""
from __future__ import annotations

from .polynomial import Polynomial
from .polynomial_gcd import poly_gcd
from .rational import Rational


def square_free(p: Polynomial) -> tuple[Rational, list[tuple[Polynomial, int]]]:
    if not isinstance(p, Polynomial):
        raise TypeError("square_free chi nhan Polynomial")
    if p.is_zero():
        raise ValueError("khong phan tich duoc da thuc 0")

    lead = p.leading()
    factors: list[tuple[Polynomial, int]] = []
    if p.degree == 0:
        return lead, factors

    f = p.monic()
    df = f.derivative()
    g = poly_gcd(f, df)
    b = f.exact_div(g)
    d = df.exact_div(g) - b.derivative()

    i = 1
    while b.degree > 0:
        a = poly_gcd(b, d)  # monic; neu d = 0 thi a = b
        if a.degree > 0:
            factors.append((a, i))
        b = b.exact_div(a)
        d = d.exact_div(a) - b.derivative()
        i += 1
    return lead, factors
