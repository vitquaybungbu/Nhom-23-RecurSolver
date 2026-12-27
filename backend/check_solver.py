"""Kiểm tra đầu ra bộ giải có khớp hợp đồng không:  python check_solver.py file.json"""
import json
import sys
from fractions import Fraction
from pathlib import Path

from pydantic import ValidationError

from app.core.explanation import ExplanationError, Method, Report
from app.schemas.recurrence import RecurrenceRequest
from app.services.explanation import explain


def terms_match(report: Report, output: dict, request: RecurrenceRequest, count: int = 100) -> bool:
    """Truy hồi thuần nhất: so công thức cuối với số hạng tính trực tiếp."""
    data = {step["kind"]: step["data"] for step in output["steps"]}
    coefficients = [Fraction(c) for c in data["characteristic_equation"]["coefficients"]]
    start = request.index_start
    values = [Fraction(request.initial_conditions[str(start + i)])
              for i in range(len(request.initial_conditions))]
    while len(values) < count:
        values.append(sum(c * values[-i] for i, c in enumerate(coefficients, 1)))
    formula = data["final_formula"]["expression"]
    return all(
        value == sum(Fraction(t["coefficient"]) * n ** t["power"] * Fraction(t["base"]) ** n for t in formula)
        for n, value in enumerate(values, start)
    )


def check(path: str) -> int:
    try:
        content = json.loads(Path(path).read_text(encoding="utf-8-sig"))
        request = RecurrenceRequest.model_validate(content["request"])
        if not request.initial_conditions:
            raise ValueError("request cần có điều kiện đầu")
        report = explain(content["output"], request.index_start)
    except (OSError, ValueError, KeyError, TypeError, ValidationError) as error:
        code = error.code if isinstance(error, ExplanationError) else type(error).__name__
        print(f"[LỖI] {code}: {error}")
        return 1
    print(f"[OK] Đúng cấu trúc: {len(report.steps)} bước")
    if report.method is not Method.LINEAR_HOMOGENEOUS:
        print("[CHÚ Ý] Chưa đối chiếu số học được cho truy hồi không thuần nhất")
        return 0
    if not terms_match(report, content["output"], request):
        print("[LỖI] Công thức cuối không khớp 100 số hạng tính trực tiếp")
        return 1
    print("[OK] Công thức cuối khớp 100 số hạng")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit("Cách dùng: python check_solver.py file.json")
    sys.exit(check(sys.argv[1]))
