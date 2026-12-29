"""M4.3: exact algebraic root-sum solutions over Q, without SymPy.

A square-free factor f with multiplicity m contributes
sum_{j=0}^{m-1} t^j sum_{f(r)=0} q_j(r)*r^t, t=n-start.
The weights q_j have rational coefficients and degree < deg(f).
"""
from __future__ import annotations

from dataclasses import dataclass

from ..algebra.polynomial import Polynomial
from ..algebra.rational import Rational
from ..algebra.square_free import square_free
from ..classifier.classifier import Classification, RecurrenceType
from .linear import solve_system
from .nonhomogeneous import ParticularTerm, particular_solution


def _power_sums(f: Polynomial, limit: int) -> list[Rational]:
    """Newton identities for a monic factor: p_j = sum of roots^j."""
    d = f.degree
    p = [Rational(d)]
    for j in range(1, limit + 1):
        if j <= d:
            value = -j * f[d - j]
            for i in range(1, j):
                value -= f[d - i] * p[j - i]
        else:
            value = -sum((f[d - i] * p[j - i] for i in range(1, d + 1)), Rational(0))
        p.append(value)
    return p


def _power_mod(f: Polynomial, n: int) -> Polynomial:
    result = Polynomial([1])
    base = Polynomial.x() % f
    while n:
        if n & 1:
            result = (result * base) % f
        n >>= 1
        if n:
            base = (base * base) % f
    return result


@dataclass(frozen=True)
class AlgebraicRootGroup:
    factor: Polynomial
    multiplicity: int
    weights: tuple[Polynomial, ...]

    def value(self, t: int) -> Rational:
        if isinstance(t, bool) or not isinstance(t, int) or t < 0:
            raise ValueError("Chi so tuong doi phai la so nguyen >= 0")
        # Evaluation in Q[x]/(f): all roots can be summed exactly.
        f = self.factor
        p = _power_sums(f, f.degree - 1)
        combined = Polynomial()
        for j, q in enumerate(self.weights):
            combined += q * t**j
        remainder = (combined * _power_mod(f, t)) % f
        return sum((a * p[i] for i, a in enumerate(remainder.coeffs)), Rational(0))


@dataclass(frozen=True)
class AlgebraicLinearSolution:
    start: int
    groups: tuple[AlgebraicRootGroup, ...]
    particular: tuple[ParticularTerm, ...]

    def value(self, n: int) -> Rational:
        if isinstance(n, bool) or not isinstance(n, int) or n < self.start:
            raise ValueError("Chi so phai la so nguyen >= start")
        return (sum((g.value(n - self.start) for g in self.groups), Rational(0))
                + sum((p.value(n) for p in self.particular), Rational(0)))

    def to_dict(self) -> dict[str, object]:
        return {
            "representation": "algebraic_root_sum",
            "start": self.start,
            "groups": [{"factor": [str(a) for a in g.factor.coeffs],
                        "multiplicity": g.multiplicity,
                        "weights": [[str(a) for a in q.coeffs] for q in g.weights]}
                       for g in self.groups],
            "particular": [{"base": str(p.base), "multiplicity": p.multiplicity,
                            "polynomial": [str(a) for a in p.polynomial.coeffs]}
                           for p in self.particular],
        }

    @property
    def formula(self) -> str:
        parts = []
        for g in self.groups:
            terms = [f"({q})*t^{j}" for j, q in enumerate(g.weights) if not q.is_zero()]
            if terms:
                parts.append(f"sum over roots r of ({g.factor})=0: [({' + '.join(terms)})*r^t]")
        parts += [f"({str(p.polynomial).replace('x', 'n')})*({p.base})^n" for p in self.particular]
        return (" + ".join(parts) or "0") + f"; t=n-{self.start}; x in weights denotes r"


def solve_algebraic_linear(c: Classification) -> AlgebraicLinearSolution:
    """Find a closed root-sum formula, including arbitrary degree and repeated roots.

    Only rational arithmetic, M3 square-free factorization, and M4 Gauss-Jordan
    and particular_solution are used. Roots are specified by their defining
    polynomial rather than numerically isolated or individually ordered.
    """
    k = len(c.coefficients)
    if (c.kind not in (RecurrenceType.LINEAR_HOMOGENEOUS, RecurrenceType.LINEAR_NON_HOMOGENEOUS)
            or not k or c.coefficients[-1].is_zero() or c.problem.order != k
            or c.valid_from is None or not c.problem.initial_conditions):
        raise ValueError("Can truy hoi tuyen tinh va k dieu kien dau lien tiep")
    start = c.valid_from - k
    given = c.problem.initial_conditions
    if start < 0 or min(given) != start or any(n not in given for n in range(start, start + k)):
        raise ValueError("Can k dieu kien dau lien tiep")
    particular = particular_solution(c) if c.forcing else ()
    _, factors = square_free(c.characteristic_polynomial())
    matrix: list[list[Rational]] = [[] for _ in range(k)]
    rhs = [given[n] - sum((p.value(n) for p in particular), Rational(0))
           for n in range(start, start + k)]
    for f, m in factors:
        d = f.degree
        sums = _power_sums(f, k + d - 2)
        for t in range(k):
            matrix[t].extend(t**j * sums[t + i] for j in range(m) for i in range(d))
    weights = solve_system(matrix, rhs)
    groups = []
    offset = 0
    for f, m in factors:
        d = f.degree
        polys = tuple(Polynomial(weights[offset + j*d:offset + (j+1)*d]) for j in range(m))
        groups.append(AlgebraicRootGroup(f, m, polys))
        offset += d*m
    result = AlgebraicLinearSolution(start, tuple(groups), particular)
    for n, value in given.items():
        if result.value(n) != value:
            raise ValueError(f"Dieu kien dau tai {n} mau thuan voi truy hoi")
    return result
