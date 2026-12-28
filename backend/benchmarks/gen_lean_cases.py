"""M7 phần 3a: sinh bộ ca chứng minh Lean (tiêu chí N4: >= 100 ca).

Chạy trong backend/:  python -m benchmarks.gen_lean_cases [--check]
Kết quả: benchmarks/lean_cases.lean (mỗi ca một namespace). --check chạy Lean nếu đã cài.
Mỗi ca được đối chiếu 100 số hạng với M6 trước khi ghi ra (yêu cầu F6).
"""
from __future__ import annotations

import random
from dataclasses import replace
import sys
from fractions import Fraction
from pathlib import Path

from app.core.fast_compute import first_terms
from app.core.verification import generate_lean, run_lean
from app.core.verification.lean_generator import ClosedForm
from app.core.verification.request_proof import proof_problem
from app.core.algebra.rational import Rational
from app.core.classifier.classifier import classify
from app.core.parser.validator import process
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver
from app.services.solver import SolverOutput

SEED = 2026
PER_ORDER = {1: 10, 2: 45, 3: 35, 4: 20, 5: 7, 6: 3}   # tổng 120
ROOTS = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
OUTPUT = Path(__file__).with_name("lean_cases.lean")
HEADER = "-- Sinh tự động bởi RecurSolver (M7). Chỉ dùng Lean 4 lõi."


def coeffs_from_roots(roots):
    poly = [1]
    for r in roots:
        poly = [x - r * y for x, y in zip(poly + [0], [0] + poly)]
    return [-v for v in poly[1:]]


def cases(seed: int = SEED):
    """Danh sách (coeffs, init), không trùng nhau, tái lập được theo seed."""
    rng = random.Random(seed)
    result, seen = [], set()
    for order, count in PER_ORDER.items():
        made = 0
        while made < count:
            coeffs = coeffs_from_roots(rng.sample(ROOTS, order))
            init = [rng.randint(-9, 9) for _ in range(order)]
            key = (tuple(coeffs), tuple(init))
            if key in seen or not any(init):
                continue
            seen.add(key)
            result.append((coeffs, init))
            made += 1
    return result


def solve_case(coeffs, init):
    """Lay dung cong thuc M4 tu request, khong giai lai bang closed_form cua M7."""
    rhs = ''.join(f'{c:+d}*a(n-{i})' for i, c in enumerate(coeffs, 1) if c)
    recurrence = 'a(n)=' + rhs.lstrip('+')
    req = RecurrenceRequest(recurrence=recurrence,
                            initial_conditions={str(i): str(v) for i, v in enumerate(init)})
    result = SolverOutput.model_validate(DispatchSolver().solve(req))
    c = classify(replace(process(recurrence), initial_conditions={
        i: Rational(v) for i, v in enumerate(init)}))
    problem = proof_problem(c, result.method, result.steps)
    if problem.coefficients != tuple(map(Fraction, coeffs)) or problem.initial != tuple(map(Fraction, init)):
        raise AssertionError('Request changed during normalization')
    if problem.forcing or problem.start or any(t.base.denominator != 1 or t.power for t in problem.candidate):
        raise AssertionError('Benchmark requires distinct integer roots and zero start')
    terms = sorted(problem.candidate, key=lambda t: t.base)
    return ClosedForm(tuple(int(t.base) for t in terms),
                      tuple(t.coefficient for t in terms), tuple(t.power for t in terms))


def check_numeric(coeffs, init, count: int = 100, *, form=None) -> bool:
    if form is None:
        form = solve_case(coeffs, init)
    return all(sum(q * Fraction(r) ** n for r, q in zip(form.roots, form.constants)) == term
               for n, term in enumerate(first_terms(coeffs, init, count)))


def build() -> str:
    parts = [HEADER]
    for i, (coeffs, init) in enumerate(cases(), 1):
        form = solve_case(coeffs, init)
        if not check_numeric(coeffs, init, form=form):
            raise AssertionError(f"Ca {i}: công thức không khớp M6")
        parts.append(generate_lean(coeffs, init, form=form, namespace=f"Case{i:03d}").split("\n", 1)[1])
    return "\n".join(parts)


def main() -> None:
    text = build()
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"Đã ghi {len(cases())} ca vào {OUTPUT.name}")
    if "--check" in sys.argv:
        result = run_lean(text, timeout=600)
        print("Chưa chạy được Lean." if result is None else result)
        if result is None or not result['compiled'] or result['has_sorry']:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
