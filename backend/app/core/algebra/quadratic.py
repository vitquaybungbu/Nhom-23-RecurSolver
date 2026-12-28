"""M4 (T2) - Số chính xác a + b*sqrt(d) trong trường Q(sqrt d). d < 0 cho nghiệm phức.

Quy ước: d là số nguyên không có ước chính phương, d != 0, 1; nếu b = 0 thì d = 1.
Nhờ vậy mỗi số có đúng một cách biểu diễn (vì sqrt d vô tỷ), so sánh bằng là so bộ (a, b, d).
Nghịch đảo: 1/(a + b√d) = (a - b√d) / (a^2 - d b^2); mẫu khác 0 khi số khác 0.
"""
from __future__ import annotations

from functools import lru_cache

from .rational import Rational

MAX_RADICAND = 10**12  # giới hạn để tách thừa số chính phương bằng chia thử

Scalar = int | Rational


class RadicandTooLarge(Exception):
    pass


@lru_cache(maxsize=4096)
def _square_free_radical(d: int) -> tuple[int, int]:
    """Trả (k, r) sao cho d = k²*r, r không có thừa số chính phương."""
    if abs(d) > MAX_RADICAND:
        raise RadicandTooLarge("so duoi can qua lon")
    if d == 0:
        return 0, 1
    outside, rest, f = 1, abs(d), 2
    while f * f <= rest:
        while rest % (f * f) == 0:
            rest //= f * f
            outside *= f
        f += 1
    return outside, rest if d > 0 else -rest


class Quadratic:
    __slots__ = ("a", "b", "d")

    a: Rational
    b: Rational
    d: int

    def __init__(self, a: Scalar = 0, b: Scalar = 0, d: int = 1) -> None:
        ra = a if isinstance(a, Rational) else Rational(a)
        rb = b if isinstance(b, Rational) else Rational(b)
        if not isinstance(d, int):
            raise TypeError("so duoi can phai la so nguyen")
        if rb.is_zero():
            d = 1
        else:
            outside, d = _square_free_radical(d)
            rb = rb * outside
            if d == 1:
                ra = ra + rb
                rb = Rational(0)
        object.__setattr__(self, "a", ra)
        object.__setattr__(self, "b", rb)
        object.__setattr__(self, "d", d)

    def __setattr__(self, k: str, v: object) -> None:
        raise AttributeError("Quadratic bat bien")

    def __reduce__(self) -> tuple[type, tuple[Rational, Rational, int]]:
        return Quadratic, (self.a, self.b, self.d)

    def _coerce(self, other: object) -> Quadratic | None:
        if isinstance(other, Quadratic):
            if not self.b.is_zero() and not other.b.is_zero() and self.d != other.d:
                raise ValueError("khong tron duoc hai can khac nhau")
            return other
        if isinstance(other, (int, Rational)):
            return Quadratic(other)
        return None

    def _field(self, other: Quadratic) -> int:
        return self.d if not self.b.is_zero() else other.d

    def is_zero(self) -> bool:
        return self.a.is_zero() and self.b.is_zero()

    def is_rational(self) -> bool:
        return self.b.is_zero()

    def conjugate(self) -> Quadratic:
        return Quadratic(self.a, -self.b, self.d)

    def __add__(self, other: object) -> Quadratic:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return Quadratic(self.a + o.a, self.b + o.b, self._field(o))

    __radd__ = __add__

    def __neg__(self) -> Quadratic:
        return Quadratic(-self.a, -self.b, self.d)

    def __sub__(self, other: object) -> Quadratic:
        o = self._coerce(other)
        return NotImplemented if o is None else self + (-o)

    def __rsub__(self, other: object) -> Quadratic:
        o = self._coerce(other)
        return NotImplemented if o is None else o + (-self)

    def __mul__(self, other: object) -> Quadratic:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        d = self._field(o)
        return Quadratic(self.a * o.a + self.b * o.b * d, self.a * o.b + self.b * o.a, d)

    __rmul__ = __mul__

    def inverse(self) -> Quadratic:
        if self.is_zero():
            raise ZeroDivisionError("nghich dao cua 0")
        norm = self.a * self.a - self.b * self.b * self.d
        inv = norm.inverse()
        return Quadratic(self.a * inv, -self.b * inv, self.d)

    def __truediv__(self, other: object) -> Quadratic:
        o = self._coerce(other)
        return NotImplemented if o is None else self * o.inverse()

    def __rtruediv__(self, other: object) -> Quadratic:
        o = self._coerce(other)
        return NotImplemented if o is None else o * self.inverse()

    def __pow__(self, e: int) -> Quadratic:
        if not isinstance(e, int):
            return NotImplemented
        base = self if e >= 0 else self.inverse()
        e = abs(e)
        result = Quadratic(1)
        while e:  # bình phương liên tiếp: O(log e) phép nhân
            if e & 1:
                result = result * base
            e >>= 1
            if e:
                base = base * base
        return result

    def __eq__(self, other: object) -> bool:
        if isinstance(other, (int, Rational)):
            other = Quadratic(other)
        if not isinstance(other, Quadratic):
            return NotImplemented
        return (self.a, self.b, self.d) == (other.a, other.b, other.d)

    def __hash__(self) -> int:
        return hash(self.a) if self.b.is_zero() else hash((self.a, self.b, self.d))

    def __repr__(self) -> str:
        return f"Quadratic({self.a}, {self.b}, {self.d})"

    def __str__(self) -> str:
        if self.b.is_zero():
            return str(self.a)
        size = -self.b if self.b.num < 0 else self.b
        root = f"sqrt({self.d})" if size == 1 else f"{size}*sqrt({self.d})"
        if self.a.is_zero():
            return ("-" if self.b.num < 0 else "") + root
        return f"{self.a} {'-' if self.b.num < 0 else '+'} {root}"

    def to_latex(self) -> str:
        if self.b.is_zero():
            return self.a.to_latex()
        size = -self.b if self.b.num < 0 else self.b
        root = rf"\sqrt{{{self.d}}}"
        if size != 1:
            root = f"{size.to_latex()} {root}"
        if self.a.is_zero():
            return ("-" if self.b.num < 0 else "") + root
        return f"{self.a.to_latex()} {'-' if self.b.num < 0 else '+'} {root}"


def sqrt_rational(q: Rational) -> Quadratic:
    """Căn bậc hai chính xác (nhánh chính): sqrt(p/q) = sqrt(p*q)/q."""
    # Dùng chung quy tắc chuẩn hóa của constructor (kể cả q = 0).
    return Quadratic(0, Rational(1, q.den), q.num * q.den)
