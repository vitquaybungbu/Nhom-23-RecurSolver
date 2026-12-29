"""M3.4 - UCLN da thuc tren Q[x] bang thuat toan Euclid.

poly_gcd(a, b) tra ve UCLN monic; quy uoc gcd(0, 0) = 0.

Tinh dung:
    a = q*b + r  =>  moi uoc chung cua (a, b) la uoc chung cua (b, r) va nguoc lai,
    nen gcd(a, b) = gcd(b, r). Nhan r voi hang so khac 0 khong doi tap uoc.
    Bat bien vong lap: tap uoc chung cua (a, b) khong doi.
Tinh dung han: deg b giam ngat sau moi buoc (deg r < deg b).
Chi phi: O((n+1)*(m+1)) phep toan Rational (n = deg a, m = deg b).
    Do phuc tap bit cua he so khong duoc tinh o day.
"""
from __future__ import annotations

from .polynomial import Polynomial


def poly_gcd(a: Polynomial, b: Polynomial) -> Polynomial:
    if not isinstance(a, Polynomial) or not isinstance(b, Polynomial):
        raise TypeError("poly_gcd chi nhan Polynomial")
    while not b.is_zero():
        # monic() sau moi buoc de han che he so phinh to
        a, b = b, (a % b).monic()
    return a.monic()
