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
    if solution.method is Method.GENERATING_FUNCTION:
        final = data[StepKind.GENERATING_RESULT]
        setup = data[StepKind.GENERATING_SETUP]
        frac = data[StepKind.GENERATING_FRACTION]
        start = final['start']
        if start < index_start or start != setup['start'] or len(setup['coefficients']) != order or any(final[k] != frac[k] for k in ('numerator','denominator')):
            raise ExplanationError('INCONSISTENT_STEPS', 'Generating steps do not agree')
        conditions = [Condition(text=f"Hàm sinh tính từ chỉ số {start}; hệ số mẫu tự do bằng 1.", checked=True),
                      Condition(text="Hàm sinh hình thức, không yêu cầu hội tụ giải tích.", checked=False)]
        for i, v in final.get('exceptions', {}).items():
            conditions.append(Condition(text=f"Số hạng ngoại lệ: {data[StepKind.CLASSIFICATION].get('sequence','a')}({i}) = {v}.", checked=False))
        return tuple(conditions)
    coefficients = data[StepKind.CHARACTERISTIC_EQUATION]["coefficients"]
    equations = data[StepKind.INITIAL_SYSTEM]["equations"]

    if len(coefficients) != order:
        raise ExplanationError("INCONSISTENT_STEPS", f"Có {len(coefficients)} hệ số nhưng cấp là {order}")
    if Fraction(coefficients[-1]) == 0:
        raise ExplanationError("INCONSISTENT_STEPS", "Hệ số cuối c_k bằng 0, cấp truy hồi không đúng")
    if len(equations) != order:
        raise ExplanationError("INCONSISTENT_STEPS", f"Có {len(equations)} phương trình điều kiện đầu, cần {order}")

    variable = data[StepKind.CLASSIFICATION].get("variable", "n")
    sequence = data[StepKind.CLASSIFICATION].get("sequence", "a")
    conditions = [
        Condition(text=f"Các hệ số c_1, …, c_k là hằng số, không phụ thuộc {variable}.", checked=False),
        Condition(text=f"c_k ≠ 0 nên truy hồi có đúng cấp {order}.", checked=True),
        Condition(text=f"Có đủ {order} phương trình từ điều kiện đầu.", checked=True),
    ]
    if solution.method is Method.LINEAR_NONHOMOGENEOUS:
        conditions.append(Condition(text=f"Vế phải có dạng P({variable})·s^{variable}, với P là đa thức.", checked=False))
    final = data[StepKind.FINAL_FORMULA]
    start = final.get("start", index_start)
    if type(start) is not int or start < index_start:
        raise ExplanationError("INVALID_VALUE", "Mốc hiệu lực công thức không hợp lệ")
    conditions.append(Condition(text=f"Công thức được xét với {variable} ≥ {start}.", checked=False))
    for index, value in final.get("exceptions", {}).items():
        conditions.append(Condition(text=f"Số hạng ngoại lệ: {sequence}({index}) = {value}.", checked=False))
    return tuple(conditions)
