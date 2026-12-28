"""M8.5 - Điều kiện áp dụng và giả thiết.

checked=True : M8 đã kiểm tra được từ dữ liệu bước giải.
checked=False: giả thiết nhận từ bộ phân loại / bộ giải, M8 không tự kiểm tra.
"""
from fractions import Fraction

from pydantic import BaseModel, ConfigDict

from .latex import render_step
from .models import ExplanationError, Method, Solution, StepKind


class Condition(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    text: str
    checked: bool


def list_conditions(solution: Solution, index_start: int = 0) -> tuple[Condition, ...]:
    if type(index_start) is not int or index_start < 0:
        raise ExplanationError("INVALID_VALUE", f"index_start phải là số nguyên >= 0: {index_start!r}")
    for step in solution.steps:
        render_step(step)  # chặn dữ liệu sai trước khi đọc
    data = {step.kind: step.data for step in solution.steps}
    order = data[StepKind.CLASSIFICATION]["order"]
    coefficients = data[StepKind.CHARACTERISTIC_EQUATION]["coefficients"]
    equations = data[StepKind.INITIAL_SYSTEM]["equations"]

    if len(coefficients) != order:
        raise ExplanationError("INCONSISTENT_STEPS", f"Có {len(coefficients)} hệ số nhưng cấp là {order}")
    if Fraction(coefficients[-1]) == 0:
        raise ExplanationError("INCONSISTENT_STEPS", "Hệ số cuối c_k bằng 0, cấp truy hồi không đúng")
    if len(equations) != order:
        raise ExplanationError("INCONSISTENT_STEPS", f"Có {len(equations)} phương trình điều kiện đầu, cần {order}")

    conditions = [
        Condition(text="Các hệ số c_1, …, c_k là hằng số, không phụ thuộc n.", checked=False),
        Condition(text=f"c_k ≠ 0 nên truy hồi có đúng cấp {order}.", checked=True),
        Condition(text=f"Có đủ {order} phương trình từ điều kiện đầu.", checked=True),
    ]
    if solution.method is Method.LINEAR_NONHOMOGENEOUS:
        conditions.append(Condition(text="Vế phải có dạng P(n)·s^n, với P là đa thức.", checked=False))
    conditions.append(Condition(text=f"Công thức được xét với n ≥ {index_start}.", checked=False))
    return tuple(conditions)
