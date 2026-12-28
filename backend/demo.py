"""Chạy thử Module 8:  python demo.py
Kết quả đầy đủ được ghi vào ketqua.md."""
import sys
from fractions import Fraction
from pathlib import Path

from app.core.explanation import ExplanationError, build_report, to_markdown

sys.stdout.reconfigure(encoding="utf-8")


def step(kind, **data):
    return {"kind": kind, "data": data}


def term(coefficient, power, base):
    return {"coefficient": coefficient, "power": power, "base": base}


def numeric_check(coefficients, initial, forcing, formula, count=100):
    """So công thức với cách tính trực tiếp từ truy hồi."""
    values = [Fraction(v) for v in initial]
    for n in range(len(values), count):
        values.append(sum(c * values[n - i] for i, c in enumerate(coefficients, 1)) + forcing)
    passed = all(
        v == sum(Fraction(t["coefficient"]) * n ** t["power"] * Fraction(t["base"]) ** n for t in formula)
        for n, v in enumerate(values)
    )
    return {"numeric": {"passed": passed, "terms_checked": count}}


def case(order, coefficients, roots, hom, system, constants, formula, particular=None):
    steps = [
        step("classification", order=order),
        step("characteristic_equation", coefficients=coefficients),
        step("roots", roots=roots),
        step("homogeneous_solution", terms=hom),
        step("initial_system", equations=[{"coefficients": c, "rhs": r} for c, r in system]),
        step("constants", values=constants),
        step("final_formula", expression=formula),
    ]
    if particular is not None:
        steps.append(step("particular_solution", expression=particular))
    return steps


F1 = [term("2", 0, "3"), term("-1", 0, "2")]
F2 = [term("1", 0, "2"), term("2", 1, "2")]
F3 = [term("1", 0, "2"), term("-1", 0, "1")]

CASES = [
    ("a(n)=5a(n-1)-6a(n-2), a0=1, a1=4", "LINEAR_HOMOGENEOUS",
     case(2, ["5", "-6"],
          [{"value": "2", "multiplicity": 1}, {"value": "3", "multiplicity": 1}],
          [{"root": "2", "constants": ["A"]}, {"root": "3", "constants": ["B"]}],
          [({"A": "1", "B": "1"}, "1"), ({"A": "2", "B": "3"}, "4")],
          {"A": "-1", "B": "2"}, F1),
     numeric_check([5, -6], [1, 4], 0, F1)),
    ("a(n)=4a(n-1)-4a(n-2), a0=1, a1=6 (nghiệm bội)", "LINEAR_HOMOGENEOUS",
     case(2, ["4", "-4"], [{"value": "2", "multiplicity": 2}],
          [{"root": "2", "constants": ["A", "B"]}],
          [({"A": "1"}, "1"), ({"A": "2", "B": "2"}, "6")],
          {"A": "1", "B": "2"}, F2),
     numeric_check([4, -4], [1, 6], 0, F2)),
    ("a(n)=2a(n-1)+1, a0=0 (không thuần nhất)", "LINEAR_NON_HOMOGENEOUS",
     case(1, ["2"], [{"value": "2", "multiplicity": 1}],
          [{"root": "2", "constants": ["A"]}],
          [({"A": "1"}, "1")], {"A": "1"}, F3, particular=[term("-1", 0, "1")]),
     numeric_check([2], [0], 1, F3)),
]

output = []
for name, method, steps, verification in CASES:
    report = build_report(method, steps, verification=verification)
    print(f"[OK] {name}: {len(report.steps)} bước, {report.verification.headline}")
    output.append(f"<!-- {name} -->\n**Đề bài:** {name}\n\n{to_markdown(report)}")

# Cố ý đưa dữ liệu sai: M8 phải từ chối.
try:
    build_report("LINEAR_HOMOGENEOUS", CASES[0][2][:-1])
    print("[LỖI] Thiếu bước mà không bị phát hiện")
except ExplanationError as error:
    print(f"[OK] Dữ liệu thiếu bước bị từ chối: {error.code} - {error.message}")

Path("ketqua.md").write_text("\n---\n\n".join(output), encoding="utf-8")
print("Đã ghi ketqua.md")
