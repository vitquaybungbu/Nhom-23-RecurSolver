"""M8.3 - Sinh công thức LaTeX từ dữ liệu bước. Hỗ trợ số hữu tỷ và số đại số bậc hai dạng chính xác.

Dạng dữ liệu:
  term     = {"coefficient": "2", "power": 0, "base": "3"}   # 2 * n^0 * 3^n
  equation = {"coefficients": {"A": "2", "B": "3"}, "rhs": "4"}
"""

import re
from collections.abc import Callable
from fractions import Fraction
from typing import Any

from .exact import components, exact_text, is_zero
from .models import ExplanationError, Solution, SolutionStep, StepKind

_NUMBER = re.compile(r"-?[0-9]+(/0*[1-9][0-9]*)?")
_CONSTANT = re.compile(r"([A-Z])([0-9]*)")


def _number(value: Any) -> Fraction:
    if type(value) is int:
        return Fraction(value)
    if isinstance(value, str) and _NUMBER.fullmatch(value):
        return Fraction(value)
    raise ExplanationError("INVALID_VALUE", f"Không phải số hữu tỷ: {value!r}")


def _scalar(value: Any) -> Fraction | dict[str, Any]:
    if isinstance(value, dict):
        components(value)
        return value
    return _number(value)


def _list(value: Any) -> list[Any]:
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


def _exponential(base: Any) -> str:
    """base^n; bỏ qua khi base = 1."""
    if is_zero(base):
        raise ExplanationError("INVALID_VALUE", "Cơ số của lũy thừa phải khác 0")
    if not isinstance(base, dict) and _number(base) == 1:
        return ""
    text = exact_text(base, True)
    if isinstance(base, dict) or _number(base) < 0 or _number(base).denominator != 1:
        text = rf"\left({text}\right)"
    return f"{text}^{{n}}"


def _sum(parts: list[tuple[Any, str]]) -> str:
    """Ghép các (hệ số, phần chữ) thành tổng: bỏ số 0, bỏ hệ số 1, xử lý dấu."""
    result = ""
    for coefficient, body in parts:
        if isinstance(coefficient, dict):
            text = exact_text(coefficient, True)
            piece = rf"\left({text}\right)" + (r" \cdot " + body if body else "")
            result += (" + " if result else "") + piece
            continue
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
        factors = [_power_of_n(_natural(term["power"], 0)), _exponential(term["base"])]
        parts.append((_scalar(term["coefficient"]), r" \cdot ".join(f for f in factors if f)))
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
        rf"r_{{{i}}} = {exact_text(root['value'], True)}"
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
        power = _exponential(term["root"])
        pieces.append(rf"{polynomial} \cdot {power}" if power else polynomial)
    return ["a_n^{(h)} = " + " + ".join(pieces)]


def _system(data: dict[str, Any]) -> list[str]:
    return [
        _sum([(_scalar(c), _constant(name)) for name, c in equation["coefficients"].items()])
        + " = " + exact_text(equation["rhs"], True)
        for equation in _list(data["equations"])
    ]


def _poly(values: Any) -> str:
    return _sum([(_number(q), '' if j == 0 else 'x' if j == 1 else f'x^{{{j}}}')
                 for j, q in enumerate(_list(values))])


def _fraction(data: dict[str, Any]) -> str:
    denominator = _list(data['denominator'])
    if not denominator or _number(denominator[0]) != 1:
        raise ExplanationError('INVALID_VALUE', 'Generating denominator must have constant 1')
    return r"\frac{" + _poly(data['numerator']) + '}{' + _poly(denominator) + '}'


def _generating_setup(data: dict[str, Any]) -> list[str]:
    start = _natural(data['start'], 0)
    index = 'm' if not start else f'm+{start}'
    return [rf"A(x)=\sum_{{m=0}}^\infty a_{{{index}}}x^m",
            'Q(x)=' + _poly(['1'] + [str(-_number(q)) for q in _list(data['coefficients'])])]


def _partial(data: dict[str, Any]) -> list[str]:
    pieces = []
    for term in _list(data['terms']):
        base = exact_text(term['base'], True)
        coefficient = exact_text(term['coefficient'], True)
        j = _natural(term['power'], 1)
        pieces.append(rf"\frac{{{coefficient}}}{{(1-\left({base}\right)x)^{{{j}}}}}")
    return ['A(x)=' + ' + '.join(pieces)]


def _generating_result(data: dict[str, Any]) -> list[str]:
    start = _natural(data['start'], 0)
    if type(data['closed_form']) is not bool:
        raise ExplanationError('INVALID_VALUE', 'closed_form must be boolean')
    if data['closed_form']:
        return ['a_n = ' + _expression(data['expression'])]
    exponent = 'n' if not start else f'n-{start}'
    return [rf"a_n = [x^{{{exponent}}}]A(x)", 'A(x)=' + _fraction(data)]


_RENDERERS: dict[StepKind, Callable[[dict[str, Any]], list[str]]] = {
    StepKind.CLASSIFICATION: lambda d: [f"k = {_natural(d['order'], 1)}"],
    StepKind.CHARACTERISTIC_EQUATION: _characteristic,
    StepKind.ROOTS: _roots,
    StepKind.HOMOGENEOUS_SOLUTION: _homogeneous,
    StepKind.PARTICULAR_SOLUTION: lambda d: ["a_n^{(p)} = " + _expression(d["expression"])],
    StepKind.INITIAL_SYSTEM: _system,
    StepKind.CONSTANTS: lambda d: [
        f"{_constant(k)} = {exact_text(v, True)}" for k, v in d["values"].items()
    ],
    StepKind.GENERATING_SETUP: _generating_setup,
    StepKind.GENERATING_FRACTION: lambda d: ['A(x)=' + _fraction(d)],
    StepKind.PARTIAL_FRACTIONS: _partial,
    StepKind.GENERATING_RESULT: _generating_result,
    StepKind.FINAL_FORMULA: lambda d: ["a_n = " + _expression(d["expression"])],
}


def render_step(step: SolutionStep) -> tuple[str, ...]:
    """Mỗi phần tử là một dòng công thức (không kèm dấu $)."""
    try:
        return tuple(_RENDERERS[step.kind](step.data))
    except (KeyError, TypeError, AttributeError) as error:
        raise ExplanationError("INVALID_STEP", f"{step.kind.value}: sai cấu trúc ({error})") from error


def render_named_step(step: SolutionStep, sequence: str, variable: str) -> tuple[str, ...]:
    """Rename placeholders in generated LaTeX without touching command names or r-indexes."""
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", sequence) or not re.fullmatch(r"[a-z]", variable):
        raise ExplanationError("INVALID_VALUE", "Tên dãy hoặc biến không hợp lệ")
    name = sequence if len(sequence) == 1 else r"\mathrm{" + sequence.replace("_", r"\_") + "}"
    result: list[str] = []
    for line in render_step(step):
        if variable == 'x' and step.kind in (StepKind.GENERATING_SETUP, StepKind.GENERATING_FRACTION, StepKind.PARTIAL_FRACTIONS, StepKind.GENERATING_RESULT):
            # Distinguish the formal series indeterminate from the recurrence index.
            line = re.sub(r"(?<![A-Za-z\\])x(?![A-Za-z])", 'z', line)
        line = re.sub(r"(?<![A-Za-z\\])n(?![A-Za-z])", lambda _: variable, line)
        line = re.sub(r"(?<![A-Za-z\\])a_" + variable + r"(?![A-Za-z])", lambda _: name + "_{" + variable + "}", line) if (sequence, variable) != ("a", "n") else line
        if step.kind is StepKind.GENERATING_SETUP:
            line = line.replace('a_{', name + '_{')
        if step.kind in (StepKind.FINAL_FORMULA, StepKind.GENERATING_RESULT) and step.data.get("start", 0) != 0 and not result:
            line += rf",\quad {variable} \ge {step.data['start']}"
        result.append(line)
    if step.kind in (StepKind.FINAL_FORMULA, StepKind.GENERATING_RESULT):
        for index, value in step.data.get("exceptions", {}).items():
            if not re.fullmatch(r"[0-9]+", index):
                raise ExplanationError("INVALID_VALUE", "Chỉ số ngoại lệ không hợp lệ")
            result.append(name + "_{" + index + "} = " + _rational(_number(value)))
    return tuple(result)


def render_solution(solution: Solution) -> tuple[tuple[str, ...], ...]:
    return tuple(render_step(step) for step in solution.steps)
