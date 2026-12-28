import random

import pytest

from app.core.algebra.polynomial import Polynomial as P
from app.core.algebra.rational import Rational as R
from app.core.classifier.classifier import classify_source as cs
from app.core.solvers.linear import solve_linear
from app.core.solvers.roots import rational_roots


def solve(src):
    return solve_linear(cs(src))


def test_project_example():
    s = solve("a(n)=5a(n-1)-6a(n-2)+2^n, a(0)=1, a(1)=4")
    seq = [1, 4]
    for n in range(2, 30):
        seq.append(5 * seq[-1] - 6 * seq[-2] + 2 ** n)
    assert s.status == "success" and s.verified
    assert [s.value(n) for n in range(30)] == seq


def test_general_exception_unsupported():
    g = solve("a(n)=4a(n-1)-4a(n-2)")
    assert g.free_basis == ((0, 2), (1, 2))
    e = solve("a(n)=2a(n-1)+0*a(n-2), a(0)=1, a(1)=7")
    assert e.verified and [e.value(n) for n in range(4)] == [1, 7, 14, 28]
    assert solve("a(n)=a(n-1)+a(n-2), a(0)=0, a(1)=1").status == "unsupported"
    assert solve("T(n)=2T(n/2)+n").status == "unsupported"


def test_roots():
    p = P([R(-1, 2), 1]) ** 3 * P([3, 1]) * P([1, 0, 1])
    assert rational_roots(p) == [(-3, 1), (R(1, 2), 3)]


def test_random_solver_matches_direct_iteration():
    rng = random.Random(5)
    pool = [-3, -2, -1, 1, 2, 3]
    for _ in range(400):
        chi = P([1])
        for _ in range(rng.randint(1, 4)):
            chi = chi * P([-rng.choice(pool), 1])
        k = chi.degree
        cs_ = [-chi[k - i].num for i in range(1, k + 1)]
        base, u, v = rng.choice(pool), rng.randint(-3, 3), rng.randint(-3, 3)
        start = rng.randint(0, 2)
        init = [rng.randint(-5, 5) for _ in range(k)]
        src = "a(n)=" + "+".join(f"({c})a(n-{i})" for i, c in enumerate(cs_, 1))
        src += f"+(({u})n+({v}))*({base})^n"
        src += "".join(f", a({start + i})={x}" for i, x in enumerate(init))
        s = solve(src)
        assert s.status == "success" and s.verified, src
        seq = {start + i: R(x) for i, x in enumerate(init)}
        for n in range(start + k, start + k + 25):
            forced = R(u * n + v) * R(base) ** n
            seq[n] = sum((seq[n - i] * c for i, c in enumerate(cs_, 1)), R(0)) + forced
        assert all(s.value(n) == x for n, x in seq.items()), src
