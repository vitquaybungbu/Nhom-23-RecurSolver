"""M7 phần 3a: sinh bộ ca chứng minh Lean (tiêu chí N4: >= 100 ca).

Chạy trong backend/:  python -m benchmarks.gen_lean_cases [--check]
Kết quả: benchmarks/lean_cases.lean (mỗi ca một namespace). --check chạy Lean nếu đã cài.
Mỗi ca được đối chiếu 100 số hạng với M6 trước khi ghi ra (yêu cầu F6).
"""
from __future__ import annotations

import random
import sys
from fractions import Fraction
from pathlib import Path

from app.core.fast_compute import first_terms
from app.core.verification.request_proof import generate_request_lean
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver
from app.services.request_verification import request_problem, mathlib_project, shared_library_built
from app.services.solver import SolverOutput
from app.core.verification import run_lean

SEED = 2026
PER_ORDER = {1: 10, 2: 45, 3: 35, 4: 20, 5: 7, 6: 3}   # tổng 120
ROOTS = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
OUTPUT = Path(__file__).with_name("lean_cases.lean")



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
    rhs = ''.join(f'{c:+d}*a(n-{i})' for i, c in enumerate(coeffs, 1) if c)
    req = RecurrenceRequest(recurrence='a(n)=' + rhs.lstrip('+'),
                            initial_conditions={str(i): str(v) for i, v in enumerate(init)})
    output = SolverOutput.model_validate(DispatchSolver().solve(req))
    problem = request_problem(req, output)
    if (problem.coefficients != tuple(map(Fraction, coeffs)) or
            problem.initial != tuple(map(Fraction, init)) or problem.start or problem.forcing):
        raise AssertionError('Unexpected normalized request')
    return problem


def check_numeric(coeffs, init, count=100, *, problem=None):
    p = problem if problem is not None else solve_case(coeffs, init)
    return all(sum(t.coefficient * n ** t.power * t.base ** n for t in p.candidate) == value
               for n, value in enumerate(first_terms(coeffs, init, count)))


def build_cases():
    for i, (coeffs, init) in enumerate(cases(), 1):
        p = solve_case(coeffs, init)
        if not check_numeric(coeffs, init, problem=p):
            raise AssertionError(f'Case {i}: numeric mismatch')
        source = generate_request_lean(p, use_shared_library=True)
        yield f'Case{i:03d}', source.replace('RecurSolverRequest', f'Case{i:03d}')


def build() -> str:
    parts = ['import Mathlib', 'import Recursolver.LinearUniqueness']
    for _, source in build_cases():
        parts.append('\n'.join(line for line in source.splitlines() if not line.startswith('import ')))
    return '\n'.join(parts) + '\n'


def main() -> None:
    text = build()
    OUTPUT.write_text(text, encoding='utf-8')
    print(f'Generated {len(cases())} cases in {OUTPUT.name}')
    if '--check' in sys.argv:
        project, command = mathlib_project()
        if not command or not shared_library_built(project):
            raise SystemExit(2)
        result = run_lean(text, command, timeout=1800, cwd=project)
        if result != {'compiled': True, 'has_sorry': False}:
            raise SystemExit(1)


if __name__ == '__main__':
    main()
