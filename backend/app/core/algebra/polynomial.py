"""M3.2 - Polynomial Engine: da thuc mot bien he so Rational (tu cai dat).

P(x) = c0 + c1*x + ... + cn*x^n, coeffs = (c0, ..., cn) (bac tang dan).

Bat bien:
    (P1) moi he so la Rational
    (P2) he so cuoi khac 0; da thuc khong co coeffs == ()
Quy uoc: deg(0) = -1. Doi tuong bat bien.
"""
from __future__ import annotations

from collections.abc import Iterable
from typing import cast

from .rational import Rational

Scalar = int | Rational


def _to_rational(x: object) -> Rational:
    if isinstance(x, Rational):
        return x
    if isinstance(x, int) and not isinstance(x, bool):
        return Rational(x)
    raise TypeError(f"he so phai la int hoac Rational, nhan {type(x).__name__}")


class Polynomial:
    __slots__ = ("coeffs",)
    coeffs: tuple[Rational, ...]

    def __init__(self, coeffs: Iterable[Scalar] = ()) -> None:
        c = [_to_rational(a) for a in coeffs]
        while c and c[-1].is_zero():
            c.pop()
        object.__setattr__(self, "coeffs", tuple(c))

    def __setattr__(self, k: str, v: object) -> None:
        raise AttributeError("Polynomial la bat bien")

    def __reduce__(self) -> tuple[type, tuple[tuple[Rational, ...]]]:
        return (type(self), (self.coeffs,))

    # ---------- khoi tao ----------
    @classmethod
    def monomial(cls, coef: Scalar, degree: int) -> Polynomial:
        """coef * x^degree."""
        if degree < 0:
            raise ValueError("bac phai >= 0")
        return cls([0] * degree + [coef])

    @classmethod
    def x(cls) -> Polynomial:
        return cls.monomial(1, 1)

    # ---------- truy van ----------
    @property
    def degree(self) -> int:
        return len(self.coeffs) - 1

    def is_zero(self) -> bool:
        return not self.coeffs

    def leading(self) -> Rational:
        """He so bac cao nhat (da thuc 0 tra ve 0)."""
        return self.coeffs[-1] if self.coeffs else Rational(0)

    def __getitem__(self, i: int) -> Rational:
        """He so cua x^i; ngoai bac thi bang 0."""
        if i < 0:
            raise IndexError("chi so bac phai >= 0")
        return self.coeffs[i] if i < len(self.coeffs) else Rational(0)

    # Co __getitem__ ma khong chan thi 'for c in p' se lap vo han.
    __iter__ = None

    # ---------- so hoc ----------
    @staticmethod
    def _coerce(o: object) -> Polynomial | None:
        if isinstance(o, Polynomial):
            return o
        if isinstance(o, Rational) or (isinstance(o, int) and not isinstance(o, bool)):
            return Polynomial([o])
        return None

    def __add__(self, o: object) -> Polynomial:
        q = self._coerce(o)
        if q is None:
            return NotImplemented
        n = max(len(self.coeffs), len(q.coeffs))
        return Polynomial(self[i] + q[i] for i in range(n))

    __radd__ = __add__

    def __neg__(self) -> Polynomial:
        return Polynomial(-a for a in self.coeffs)

    def __sub__(self, o: object) -> Polynomial:
        q = self._coerce(o)
        if q is None:
            return NotImplemented
        return self + (-q)

    def __rsub__(self, o: object) -> Polynomial:
        q = self._coerce(o)
        if q is None:
            return NotImplemented
        return q + (-self)

    def __mul__(self, o: object) -> Polynomial:
        q = self._coerce(o)
        if q is None:
            return NotImplemented
        if self.is_zero() or q.is_zero():
            return Polynomial()
        out = [Rational(0)] * (self.degree + q.degree + 1)
        for i, a in enumerate(self.coeffs):
            for j, b in enumerate(q.coeffs):
                out[i + j] = out[i + j] + a * b
        return Polynomial(out)

    __rmul__ = __mul__

    def __pow__(self, e: int) -> Polynomial:
        if not isinstance(e, int) or isinstance(e, bool):
            return NotImplemented
        if e < 0:
            raise ValueError("so mu phai >= 0")
        result, base = Polynomial([1]), self
        while e:
            if e & 1:
                result = result * base
            e >>= 1
            if e:
                base = base * base
        return result

    # ---------- M3.3: phep chia ----------
    def __divmod__(self, o: object) -> tuple[Polynomial, Polynomial]:
        """(Q, R) voi self = Q*B + R va deg R < deg B (deg 0 = -1).

        Bat bien vong lap: self = Q*B + R. Moi buoc khu hang tu bac cao nhat
        cua R nen deg R giam ngat => thuat toan dung.
        Duy nhat: Q*B + R = Q'*B + R' => (Q-Q')*B = R'-R; neu Q != Q' thi ve trai
        co bac >= deg B, ve phai co bac < deg B: mau thuan.
        Chi phi: O((n-m+1)*(m+1)) phep toan Rational, n = deg A, m = deg B.
        """
        b = self._coerce(o)
        if b is None:
            return NotImplemented
        if b.is_zero():
            raise ZeroDivisionError("chia cho da thuc 0")
        m = b.degree
        if self.degree < m:
            return Polynomial(), self
        rem = list(self.coeffs)
        quot = [Rational(0)] * (self.degree - m + 1)
        inv = b.leading().inverse()
        for k in range(self.degree - m, -1, -1):
            c = rem[k + m] * inv
            quot[k] = c
            if not c.is_zero():
                for j in range(m + 1):
                    rem[k + j] = rem[k + j] - c * b.coeffs[j]
        return Polynomial(quot), Polynomial(rem[:m])

    def __rdivmod__(self, o: object) -> tuple[Polynomial, Polynomial]:
        a = self._coerce(o)
        if a is None:
            return cast(tuple[Polynomial, Polynomial], NotImplemented)
        return a.__divmod__(self)

    def __floordiv__(self, o: object) -> Polynomial:
        q = self._coerce(o)
        if q is None:
            return NotImplemented
        return divmod(self, q)[0]

    def __rfloordiv__(self, o: object) -> Polynomial:
        a = self._coerce(o)
        if a is None:
            return NotImplemented
        return divmod(a, self)[0]

    def __mod__(self, o: object) -> Polynomial:
        q = self._coerce(o)
        if q is None:
            return NotImplemented
        return divmod(self, q)[1]

    def __rmod__(self, o: object) -> Polynomial:
        a = self._coerce(o)
        if a is None:
            return NotImplemented
        return divmod(a, self)[1]

    def exact_div(self, o: Polynomial | Scalar) -> Polynomial:
        """Chia het (dung cho Yun, M3.5); con du thi bao ValueError."""
        q, r = divmod(self, o)
        if not r.is_zero():
            raise ValueError(f"khong chia het, du {r}")
        return q

    # ---------- giai tich ----------
    def derivative(self) -> Polynomial:
        return Polynomial(i * a for i, a in enumerate(self.coeffs) if i > 0)

    def evaluate(self, v: Scalar) -> Rational:
        """Luoc do Horner: O(n) phep toan."""
        x = _to_rational(v)
        acc = Rational(0)
        for a in reversed(self.coeffs):
            acc = acc * x + a
        return acc

    __call__ = evaluate

    def monic(self) -> Polynomial:
        """Chia cho he so dau; da thuc 0 giu nguyen."""
        if self.is_zero():
            return self
        inv = self.leading().inverse()
        return Polynomial(a * inv for a in self.coeffs)

    # ---------- so sanh ----------
    def __eq__(self, o: object) -> bool:
        q = self._coerce(o)
        if q is None:
            return NotImplemented
        return self.coeffs == q.coeffs

    def __hash__(self) -> int:
        # hang so bang int/Rational thi hash phai trung
        if len(self.coeffs) <= 1:
            return hash(self[0])
        return hash(self.coeffs)

    # ---------- hien thi ----------
    def __repr__(self) -> str:
        return f"Polynomial([{', '.join(map(str, self.coeffs))}])"

    def __str__(self) -> str:
        """Bac giam dan, vd: x^2 - 5*x + 6."""
        if self.is_zero():
            return "0"
        out = ""
        for i in range(self.degree, -1, -1):
            a = self[i]
            if a.is_zero():
                continue
            m = abs(a)
            var = "" if i == 0 else "x" if i == 1 else f"x^{i}"
            body = str(m) if not var else var if m == 1 else f"{m}*{var}"
            if not out:
                out = ("-" if a < 0 else "") + body
            else:
                out += (" - " if a < 0 else " + ") + body
        return out
