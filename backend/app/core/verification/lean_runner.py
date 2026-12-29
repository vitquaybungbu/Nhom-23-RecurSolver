"""M7 phần 2: chạy Lean trên tệp sinh ra và nối với M9 (giao thức Verifier).

verify(output) trả {"compiled": bool, "has_sorry": bool}, hoặc None khi KHÔNG
kiểm chứng được (ngoài phạm vi, máy chưa cài Lean, quá giờ). None khác với
compiled=False: compiled=False nghĩa là Lean đã chạy và từ chối chứng minh.

Công thức được chứng minh là công thức của bộ giải (bước final_formula).
Điều kiện đầu lấy từ vế phải của bước initial_system.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import tempfile
from collections.abc import Sequence
from fractions import Fraction
from pathlib import Path
from typing import Any, Protocol

from ..fast_compute import RecurrenceInputError
from .lean_generator import MAX_ORDER, ClosedForm, LeanNotSupported, generate_lean

TIMEOUT_SECONDS = 60
_SORRY_WORD = re.compile(r"\b(?:sorry|admit|sorryAx|axiom|native_decide)\b")
_SORRY_WARNING = re.compile(r"declaration uses .sorry|sorryAx", re.IGNORECASE)
_OUT_OF_RESOURCE = re.compile(r"maximum number of heartbeats|maximum recursion depth")


def find_lean() -> str | None:
    """Biến môi trường RECURSOLVER_LEAN, nếu không có thì `lean` trong PATH."""
    return shutil.which(os.environ.get("RECURSOLVER_LEAN") or "lean")


def run_lean(source: str, command: Sequence[str] | None = None,
             timeout: float = TIMEOUT_SECONDS, *,
             cwd: Path | None = None) -> dict[str, bool] | None:
    """Biên dịch một tệp Lean. None nếu không chạy được hoặc quá giờ."""
    if command is None:
        lean = find_lean()
        if lean is None:
            return None
        command = [lean]
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "Proof.lean"
        path.write_text(source, encoding="utf-8")
        try:
            done = subprocess.run([*command, str(path)], capture_output=True,
                                  encoding="utf-8", errors="replace", timeout=timeout, check=False, cwd=cwd)
        except (OSError, subprocess.TimeoutExpired):
            return None
    log = done.stdout + done.stderr
    if done.returncode != 0 and _OUT_OF_RESOURCE.search(log):
        return None          # Lean hết giờ: chưa kết luận được, không phải bác bỏ
    return {"compiled": done.returncode == 0,
            "has_sorry": bool(_SORRY_WORD.search(source) or _SORRY_WARNING.search(log))}


def _rational(value: object) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise TypeError("cần số nguyên hoặc chuỗi p/q")
    return Fraction(value)


def lean_source(method: str, steps: Sequence[dict[str, Any]]) -> str | None:
    """Đổi đầu ra bộ giải thành tệp Lean; None nếu ngoài phạm vi."""
    if method != "LINEAR_HOMOGENEOUS":
        return None
    try:
        data = {step["kind"]: step["data"] for step in steps}
        coeffs = [_rational(c) for c in data["characteristic_equation"]["coefficients"]]

        # Hàng thứ n của hệ phải là tổng hằng_số * nghiệm^n = a_n, n = 0..k-1.
        # Hằng số thứ j của một nghiệm đi với n^j * nghiệm^n.
        basis = {name: (_rational(term["root"]), j)
                 for term in data["homogeneous_solution"]["terms"]
                 for j, name in enumerate(term["constants"])}
        equations = data["initial_system"]["equations"]
        for n, row in enumerate(equations):
            given = {key: _rational(v) for key, v in row["coefficients"].items()}
            if not set(given) <= set(basis) or any(
                    given.get(key, 0) != n ** j * root ** n
                    for key, (root, j) in basis.items()):
                return None
        init = [_rational(row["rhs"]) for row in equations]

        total: dict[tuple[int, int], Fraction] = {}
        for term in data["final_formula"]["expression"]:
            base, power = _rational(term["base"]), term["power"]
            if (base.denominator != 1 or type(power) is not int
                    or not 0 <= power < MAX_ORDER):
                return None
            key = (int(base), power)
            total[key] = total.get(key, 0) + _rational(term["coefficient"])
        keys = sorted(total)
        form = ClosedForm(tuple(r for r, _ in keys), tuple(total[key] for key in keys),
                          tuple(j for _, j in keys))
        return generate_lean(coeffs, init, form)
    except (LeanNotSupported, RecurrenceInputError, KeyError, TypeError,
            ValueError, AttributeError, ZeroDivisionError):
        return None


class SolverProofInput(Protocol):
    @property
    def method(self) -> str: ...

    @property
    def steps(self) -> list[dict[str, Any]]: ...


class LeanVerifier:
    """Cài đặt giao thức Verifier của M9."""

    def __init__(self, command: Sequence[str] | None = None,
                 timeout: float = TIMEOUT_SECONDS):
        self.command = command
        self.timeout = timeout

    def verify(self, output: SolverProofInput) -> dict[str, bool] | None:
        source = lean_source(output.method, output.steps)
        return None if source is None else run_lean(source, self.command, self.timeout)
