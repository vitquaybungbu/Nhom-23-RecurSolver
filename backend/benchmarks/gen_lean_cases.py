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
from app.core.verification import closed_form, generate_lean, run_lean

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


def check_numeric(coeffs, init, count: int = 100) -> bool:
    form = closed_form(coeffs, init)
    return all(sum(q * Fraction(r) ** n for r, q in zip(form.roots, form.constants)) == term
               for n, term in enumerate(first_terms(coeffs, init, count)))


def build() -> str:
    parts = [HEADER]
    for i, (coeffs, init) in enumerate(cases(), 1):
        if not check_numeric(coeffs, init):
            raise AssertionError(f"Ca {i}: công thức không khớp M6")
        parts.append(generate_lean(coeffs, init, namespace=f"Case{i:03d}").split("\n", 1)[1])
    return "\n".join(parts)


def main() -> None:
    text = build()
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"Đã ghi {len(cases())} ca vào {OUTPUT.name}")
    if "--check" in sys.argv:
        result = run_lean(text, timeout=600)
        print("Chưa chạy được Lean." if result is None else result)


if __name__ == "__main__":
    main()
