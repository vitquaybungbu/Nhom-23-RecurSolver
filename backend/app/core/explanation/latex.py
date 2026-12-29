"""M8.3 - Sinh công thức LaTeX từ dữ liệu bước. Chỉ hỗ trợ số hữu tỷ.

Dạng dữ liệu:
  term     = {"coefficient": "2", "power": 0, "base": "3"}   # 2 * n^0 * 3^n
  equation = {"coefficients": {"A": "2", "B": "3"}, "rhs": "4"}
"""
import re
from fractions import Fraction
from typing import Any

from .models import ExplanationError, Solution, SolutionStep, StepKind

_NUMBER = re.compile(r"-?[0-9]+(/0*[1-9][0-9]*)?")
_CONSTANT = re.compile(r"([A-Z])([0-9]*)")


def _number(value: Any) -> Fraction:
    if type(value) is int:
        return Fraction(value)
    if isinstance(value, str) and _NUMBER.fullmatch(value):
        return Fraction(value)
    raise ExplanationError("INVALID_VALUE", f"Không phải số hữu tỷ: {value!r}")


def _list(value: Any) -> list:
    """Bắt buộc là mảng: chuỗi "56" không được đọc thành ["5", "6"]."""
    if isinstance(value, (list, tuple)):
        return list(value)
    raise ExplanationError("INVALID_VALUE", f"Cần một mảng: {value!r}")


def _natural(value: Any, minimum: int) -> int:
    if type(value) is int and value >= minimum:
        return value
    raise ExplanationError("INVALID_VALUE", f"Cần số nguyên >= {minimum}: {value!r}")


def _constant(name: Any) -> str:
    match = _CONSTANT.fullmatch(name) if isinstance(name, str) else None
    if not match:  # chặn chuỗi lạ chèn vào LaTeX
        raise ExplanationError("INVALID_VALUE", f"Tên hằng số không hợp lệ: {name!r}")
    letter, index = match.groups()
    return f"{letter}_{{{index}}}" if index else letter


def _rational(q: Fraction) -> str:
    if q.denominator == 1:
        return str(q.numerator)
    sign = "-" if q < 0 else ""
    return rf"{sign}\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _power_of_n(power: int) -> str:
    return "" if power == 0 else "n" if power == 1 else f"n^{{{power}}}"


def _exponential(base: Fraction) -> str:
    """base^n; bỏ qua khi base = 1."""
    if base == 0:
        raise ExplanationError("INVALID_VALUE", "Cơ số của lũy thừa phải khác 0")
    if base == 1:
        return ""
    text = _rational(base)
    if base < 0 or base.denominator != 1:
        text = rf"\left({text}\right)"
    return f"{text}^{{n}}"


def _sum(parts: list[tuple[Fraction, str]]) -> str:
    """Ghép các (hệ số, phần chữ) thành tổng: bỏ số 0, bỏ hệ số 1, xử lý dấu."""
    result = ""
    for coefficient, body in parts:
        if coefficient == 0:
            continue
        magnitude = abs(coefficient)
        if not body:
            piece = _rational(magnitude)
        elif magnitude == 1:
            piece = body
        else:
            dot = r" \cdot " if body[0].isdigit() or body.startswith(r"\left") else " "
            piece = _rational(magnitude) + dot + body
        if not result:
            result = f"-{piece}" if coefficient < 0 else piece
        else:
            result += (" - " if coefficient < 0 else " + ") + piece
    return result or "0"


def _expression(terms: list[dict[str, Any]]) -> str:
    parts = []
    for term in _list(terms):
        factors = [_power_of_n(_natural(term["power"], 0)), _exponential(_number(term["base"]))]
        parts.append((_number(term["coefficient"]), r" \cdot ".join(f for f in factors if f)))
    return _sum(parts)


def _characteristic(data: dict[str, Any]) -> list[str]:
    coefficients = [_number(c) for c in _list(data["coefficients"])]  # c1..ck
    order = len(coefficients)
    parts = []
    for i, coefficient in enumerate([Fraction(-1), *coefficients]):
        degree = order - i
        body = "" if degree == 0 else "r" if degree == 1 else f"r^{{{degree}}}"
        parts.append((-coefficient, body))
    return [_sum(parts) + " = 0"]


def _roots(data: dict[str, Any]) -> list[str]:
    return [
        rf"r_{{{i}}} = {root['latex'] if 'latex' in root else _rational(_number(root['value']))}"
        rf" \quad (m_{{{i}}} = {_natural(root['multiplicity'], 1)})"
        for i, root in enumerate(_list(data["roots"]), start=1)
    ]


def _homogeneous(data: dict[str, Any]) -> list[str]:
    """terms = [{"root": "2", "constants": ["A", "B"]}] => (A + B n) 2^n"""
    pieces = []
    for term in _list(data["terms"]):
        names = [_constant(name) for name in _list(term["constants"])]
        polynomial = " + ".join(f"{name} {_power_of_n(p)}".strip() for p, name in enumerate(names))
        if len(names) > 1:
            polynomial = rf"\left({polynomial}\right)"
        power = term.get("root_latex") or _exponential(_number(term["root"]))
        pieces.append(rf"{polynomial} \cdot {power}" if power else polynomial)
    return ["a_n^{(h)} = " + " + ".join(pieces)]


def _system(data: dict[str, Any]) -> list[str]:
    return [
        equation["latex"] if "latex" in equation else (
            _sum([(_number(c), _constant(name)) for name, c in equation["coefficients"].items()])
            + " = " + _rational(_number(equation["rhs"]))
        )
        for equation in _list(data["equations"])
    ]


_RENDERERS = {
    StepKind.CLASSIFICATION: lambda d: [f"k = {_natural(d['order'], 1)}"],
    StepKind.CHARACTERISTIC_EQUATION: _characteristic,
    StepKind.ROOTS: _roots,
    StepKind.HOMOGENEOUS_SOLUTION: _homogeneous,
    StepKind.PARTICULAR_SOLUTION: lambda d: ["a_n^{(p)} = " + d["symbolic_latex"]
        if "symbolic_latex" in d else "a_n^{(p)} = " + _expression(d["expression"])],
    StepKind.INITIAL_SYSTEM: _system,
    StepKind.CONSTANTS: lambda d: [
        f"{_constant(k)} = {d['latex_values'][k] if k in d.get('latex_values', {}) else _rational(_number(v))}"
        for k, v in d["values"].items()
    ],
    StepKind.FINAL_FORMULA: lambda d: ["a_n = " + d["symbolic_latex"]
        if "symbolic_latex" in d else "a_n = " + _expression(d["expression"])],
}


def render_step(step: SolutionStep) -> tuple[str, ...]:
    """Mỗi phần tử là một dòng công thức (không kèm dấu $)."""
    try:
        return tuple(_RENDERERS[step.kind](step.data))
    except (KeyError, TypeError, AttributeError) as error:
        raise ExplanationError("INVALID_STEP", f"{step.kind.value}: sai cấu trúc ({error})") from error


def render_solution(solution: Solution) -> tuple[tuple[str, ...], ...]:
    return tuple(render_step(step) for step in solution.steps)
