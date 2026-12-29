"""CP05 - Đếm và cô lập nghiệm thực phân biệt bằng dãy Sturm, trên Q[x].

Quy ước count(a,b) đếm (a,b]; nghiệm bội được trả kèm số bội qua Yun.
Không xấp xỉ bằng float, không tuyên bố nghiệm đại số bậc cao là căn thức.
"""
from dataclasses import dataclass
from itertools import pairwise

from ..algebra.polynomial import Polynomial
from ..algebra.polynomial_gcd import poly_gcd
from ..algebra.rational import Rational
from ..algebra.square_free import square_free

MAX_DEGREE = 30
MAX_COEFFICIENT_BITS = 256
MAX_SPLITS = 20_000
DEFAULT_WIDTH = Rational(1, 10**6)


class SturmLimit(ValueError):
    pass


def _validate(p: Polynomial) -> None:
    if p.is_zero():
        raise ValueError("da thuc 0 co vo so nghiem")
    if p.degree > MAX_DEGREE or any(max(q.num.bit_length(), q.den.bit_length()) > MAX_COEFFICIENT_BITS
                                    for q in p.coeffs):
        raise SturmLimit("da thuc vuot gioi han Sturm")


def sturm_sequence(p: Polynomial) -> tuple[Polynomial, ...]:
    _validate(p)
    p = p.exact_div(poly_gcd(p, p.derivative())).monic()
    if p.degree == 0:
        return (p,)
    chain = [p, p.derivative()]
    while True:
        remainder = -(chain[-2] % chain[-1])
        if remainder.is_zero():
            return tuple(chain)
        # Chỉ chia cho số DƯƠNG để giữ biến thiên dấu.
        chain.append(remainder * abs(remainder.leading()).inverse())


def variations(chain: tuple[Polynomial, ...], x: Rational) -> int:
    signs = []
    for p in chain:
        value = p(x)
        if not value.is_zero():
            signs.append(1 if value > 0 else -1)
    return sum(a != b for a, b in pairwise(signs))


def _bound(p: Polynomial) -> Rational:
    lead = p.leading()
    largest = max((abs(q / lead) for q in p.coeffs[:-1]), default=Rational(0))
    return Rational(2 + (largest.num + largest.den - 1) // largest.den)


def count_real_roots(p: Polynomial, low: Rational | None = None,
                     high: Rational | None = None) -> int:
    chain = sturm_sequence(p)
    bound = _bound(p)
    a = (-bound if high is None else min(-bound, high-1)) if low is None else low
    b = (bound if low is None else max(bound, low+1)) if high is None else high
    if a >= b:
        raise ValueError("can duoi phai nho hon can tren")
    return variations(chain, a) - variations(chain, b)


@dataclass(frozen=True)
class RootInterval:
    low: Rational
    high: Rational
    multiplicity: int  # chính xác; mỗi khoảng (low, high] chứa đúng một nghiệm


def isolate_real_roots(p: Polynomial, width: Rational = DEFAULT_WIDTH) -> tuple[RootInterval, ...]:
    if width <= 0:
        raise ValueError("do rong phai duong")
    chain = sturm_sequence(p)
    if p.degree == 0:
        return ()
    _, factors = square_free(p)
    factor_chains = [(sturm_sequence(f), m) for f, m in factors]
    bound = _bound(p)
    todo = [(-bound, bound, variations(chain, -bound), variations(chain, bound))]
    intervals = []
    splits = 0
    while todo:
        low, high, vlow, vhigh = todo.pop()
        count = vlow - vhigh
        if count == 0:
            continue
        if count == 1 and high - low <= width:
            mults = [m for fc, m in factor_chains if variations(fc, low) - variations(fc, high) == 1]
            if len(mults) != 1:
                raise ArithmeticError("khong xac dinh duoc boi")
            intervals.append(RootInterval(low, high, mults[0]))
            continue
        splits += 1
        if splits > MAX_SPLITS:
            raise SturmLimit("vuot gioi han chia doi Sturm")
        mid = (low + high) / 2
        vmid = variations(chain, mid)
        todo.append((mid, high, vmid, vhigh))
        todo.append((low, mid, vlow, vmid))
    return tuple(intervals)
