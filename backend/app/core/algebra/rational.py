"""M3.1 - Rational Number Engine (tu cai dat, chi dung int va math.gcd).

Bat bien cua lop Rational:
    (I1) den > 0
    (I2) gcd(|num|, den) == 1
    (I3) 0 duoc bieu dien la 0/1
Moi phep toan deu tra ve doi tuong da chuan hoa => bieu dien la DUY NHAT,
nen so sanh bang va bam chi can so (num, den).
"""
from __future__ import annotations

from math import gcd
from typing import Union

IntLike = Union[int, "Rational"]


def _gcd(a: int, b: int) -> int:
    """UCLN khong am (Euclid), giu ten cu de tuong thich test phien truoc."""
    return gcd(a, b)


class Rational:
    __slots__ = ("den", "num")
    num: int
    den: int

    def __init__(self, num: int = 0, den: int = 1) -> None:
        if isinstance(num, bool) or isinstance(den, bool):
            raise TypeError("bool khong phai so hop le")
        if not isinstance(num, int) or not isinstance(den, int):
            raise TypeError("num va den phai la int")
        if den == 0:
            raise ZeroDivisionError("mau so bang 0")
        if den < 0:
            num, den = -num, -den
        g = gcd(num, den)  # gcd(0, d) = d  => 0/d -> 0/1
        object.__setattr__(self, "num", num // g)
        object.__setattr__(self, "den", den // g)

    def __setattr__(self, k: str, v: object) -> None:  # bat bien: doi tuong bat bien
        raise AttributeError("Rational la bat bien")

    def __reduce__(self) -> tuple[type, tuple[int, int]]:
        # copy/deepcopy/pickle dung lai qua __init__, khong goi __setattr__
        return (type(self), (self.num, self.den))

    # ---------- khoi tao tu chuoi ----------
    @classmethod
    def from_str(cls, s: str) -> Rational:
        """Doc '3', '-3/4', '0.125', '1.5e0' khong ho tro (chi so thap phan huu han)."""
        s = s.strip().replace(" ", "")
        if not s:
            raise ValueError("chuoi rong")
        if "/" in s:
            a, b = s.split("/", 1)
            return cls.from_str(a) / cls.from_str(b)
        sign = 1
        if s[0] in "+-":
            sign = -1 if s[0] == "-" else 1
            s = s[1:]
        if "." in s:
            ip, fp = s.split(".", 1)
            if not (ip + fp).isdigit():
                raise ValueError(f"so khong hop le: {s!r}")
            return cls(sign * int((ip or "0") + fp), 10 ** len(fp))
        if not s.isdigit():
            raise ValueError(f"so khong hop le: {s!r}")
        return cls(sign * int(s))

    @staticmethod
    def _coerce(x: object) -> Rational | None:
        if isinstance(x, Rational):
            return x
        if isinstance(x, int) and not isinstance(x, bool):
            return Rational(x)
        return None

    # ---------- so hoc ----------
    def __add__(self, o: IntLike) -> Rational:
        operand = self._coerce(o)
        if operand is None:
            return NotImplemented
        return Rational(self.num * operand.den + operand.num * self.den, self.den * operand.den)

    __radd__ = __add__

    def __neg__(self) -> Rational:
        return Rational(-self.num, self.den)

    def __sub__(self, o: IntLike) -> Rational:
        operand = self._coerce(o)
        if operand is None:
            return NotImplemented
        return self + (-operand)

    def __rsub__(self, o: IntLike) -> Rational:
        operand = self._coerce(o)
        if operand is None:
            return NotImplemented
        return operand - self

    def __mul__(self, o: IntLike) -> Rational:
        operand = self._coerce(o)
        if operand is None:
            return NotImplemented
        return Rational(self.num * operand.num, self.den * operand.den)

    __rmul__ = __mul__

    def inverse(self) -> Rational:
        if self.num == 0:
            raise ZeroDivisionError("khong co nghich dao cua 0")
        return Rational(self.den, self.num)

    def __truediv__(self, o: IntLike) -> Rational:
        operand = self._coerce(o)
        if operand is None:
            return NotImplemented
        return self * operand.inverse()

    def __rtruediv__(self, o: IntLike) -> Rational:
        operand = self._coerce(o)
        if operand is None:
            return NotImplemented
        return operand / self

    def __pow__(self, e: int) -> Rational:
        if not isinstance(e, int) or isinstance(e, bool):
            return NotImplemented
        if e < 0:
            return self.inverse() ** (-e)
        return Rational(self.num ** e, self.den ** e)

    def __abs__(self) -> Rational:
        return Rational(abs(self.num), self.den)

    # ---------- so sanh (den > 0 nen nhan cheo giu chieu bat dang thuc) ----------
    def __eq__(self, o: object) -> bool:
        o = self._coerce(o)
        if o is None:
            return NotImplemented
        return self.num == o.num and self.den == o.den

    def __lt__(self, o: IntLike) -> bool:
        operand = self._coerce(o)
        if operand is None:
            return NotImplemented
        return self.num * operand.den < operand.num * self.den

    def __le__(self, o: IntLike) -> bool:
        operand = self._coerce(o)
        if operand is None:
            return NotImplemented
        return self.num * operand.den <= operand.num * self.den

    def __gt__(self, o: IntLike) -> bool:
        operand = self._coerce(o)
        return NotImplemented if operand is None else operand < self

    def __ge__(self, o: IntLike) -> bool:
        operand = self._coerce(o)
        return NotImplemented if operand is None else operand <= self

    def __hash__(self) -> int:
        # Rational(3) == 3 => hash phai trung hash(3)
        return hash(self.num) if self.den == 1 else hash((self.num, self.den))

    # ---------- tien ich ----------
    def is_zero(self) -> bool:
        return self.num == 0

    def is_integer(self) -> bool:
        return self.den == 1

    def mod(self, q: int) -> int:
        """Quy ve Z_q (q nguyen to hoac gcd(den, q)=1): num * den^{-1} mod q.
        Dung cho Fiduccia modulo (M6)."""
        if q <= 1:
            raise ValueError("q phai > 1")
        return self.num * pow(self.den, -1, q) % q

    def __repr__(self) -> str:
        return f"Rational({self.num}, {self.den})"

    def __str__(self) -> str:
        return str(self.num) if self.den == 1 else f"{self.num}/{self.den}"

    def to_latex(self) -> str:
        if self.den == 1:
            return str(self.num)
        sign = "-" if self.num < 0 else ""
        return f"{sign}\\frac{{{abs(self.num)}}}{{{self.den}}}"
