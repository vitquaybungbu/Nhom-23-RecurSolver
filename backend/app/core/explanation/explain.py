"""M8.4 - Lời giải thích tiếng Việt theo mẫu, ghép với công thức LaTeX của M8.3."""

import re

from pydantic import BaseModel, ConfigDict

from app.core.explanation.models import ExplanationError

from .latex import render_named_step
from .models import Method, Solution, SolutionStep, StepKind


class ExplainedStep(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    number: int
    kind: StepKind
    title: str
    explanation: str
    latex: tuple[str, ...]


TITLES = {
    StepKind.GENERATING_SETUP: "Thiết lập hàm sinh",
    StepKind.GENERATING_FRACTION: "Tìm phân thức hàm sinh",
    StepKind.PARTIAL_FRACTIONS: "Phân tích phân thức đơn giản",
    StepKind.GENERATING_RESULT: "Trích hệ số hàm sinh",
    StepKind.CLASSIFICATION: "Nhận dạng truy hồi",
    StepKind.CHARACTERISTIC_EQUATION: "Lập phương trình đặc trưng",
    StepKind.ROOTS: "Tìm nghiệm đặc trưng",
    StepKind.HOMOGENEOUS_SOLUTION: "Viết nghiệm tổng quát của phần thuần nhất",
    StepKind.PARTICULAR_SOLUTION: "Tìm nghiệm riêng",
    StepKind.INITIAL_SYSTEM: "Áp dụng điều kiện đầu",
    StepKind.CONSTANTS: "Giải tìm các hằng số",
    StepKind.FINAL_FORMULA: "Kết luận công thức tường minh",
}


def _text(step: SolutionStep, method: Method, repeated: bool) -> str:
    data = step.data
    nonhomogeneous = method is Method.LINEAR_NONHOMOGENEOUS
    if method is Method.GENERATING_FUNCTION:
        if step.kind is StepKind.CLASSIFICATION:
            kind = "không thuần nhất" if data.get('nonhomogeneous') else "thuần nhất"
            return f"Truy hồi tuyến tính hệ số hằng {kind}, cấp {data['order']}."
        if step.kind is StepKind.GENERATING_SETUP:
            return "Đặt m là chỉ số tương đối từ cửa sổ điều kiện đầu và lập Q(x) từ hệ số truy hồi."
        if step.kind is StepKind.GENERATING_FRACTION:
            return "Nhân truy hồi với lũy thừa của x rồi cộng, tính phần điều kiện đầu và vế phải, sau đó rút gọn phân thức."
        if step.kind is StepKind.PARTIAL_FRACTIONS:
            return "Tách phân thức theo các cực và bội của chúng để trích hệ số bằng khai triển nhị thức."
        if step.kind is StepKind.GENERATING_RESULT:
            return ("Trích hệ số để thu công thức tường minh." if data['closed_form'] else
                    "Phân thức đã được đối chiếu số học; chưa có công thức tường minh được xác nhận. " + data.get('reason', ''))
    match step.kind:
        case StepKind.CLASSIFICATION:
            kind = "không thuần nhất" if nonhomogeneous else "thuần nhất"
            return f"Đây là truy hồi tuyến tính hệ số hằng {kind}, cấp {data['order']}."
        case StepKind.CHARACTERISTIC_EQUATION:
            source = "phần thuần nhất (bỏ vế phải)" if nonhomogeneous else "công thức truy hồi"
            return f"Thay a_n = r^n (r ≠ 0) vào {source} rồi rút gọn lũy thừa chung của r."
        case StepKind.ROOTS:
            count = len(data["roots"])
            if repeated:
                return f"Phương trình có {count} nghiệm khác nhau, trong đó có nghiệm bội. m là số bội của mỗi nghiệm."
            return f"Phương trình có {count} nghiệm, tất cả đều là nghiệm đơn."
        case StepKind.HOMOGENEOUS_SOLUTION:
            if repeated:
                return ("Nghiệm r có bội m ứng với số hạng gồm một đa thức theo n, bậc không quá m − 1, "
                        "nhân với r^n. Cộng các số hạng của mọi nghiệm.")
            return "Mỗi nghiệm đơn r ứng với một số hạng dạng hằng số nhân r^n. Cộng tất cả lại."
        case StepKind.PARTICULAR_SOLUTION:
            return "Chọn một nghiệm thỏa toàn bộ truy hồi, kể cả vế phải."
        case StepKind.INITIAL_SYSTEM:
            general = "a_n = a_n^(h) + a_n^(p)" if nonhomogeneous else "nghiệm tổng quát"
            return f"Thay các điều kiện đầu vào {general} để được hệ phương trình theo các hằng số."
        case StepKind.CONSTANTS:
            return "Giải hệ phương trình vừa lập để tìm giá trị các hằng số."
        case StepKind.FINAL_FORMULA:
            general = "a_n^(h) + a_n^(p)" if nonhomogeneous else "nghiệm tổng quát"
            return f"Thay các hằng số vừa tìm được vào {general}."

    raise ExplanationError("INVALID_STEP", f"Unsupported explanation step: {step.kind}")


def explain_solution(solution: Solution) -> tuple[ExplainedStep, ...]:
    # render_step chạy trước để dữ liệu sai bị chặn bằng ExplanationError.
    classification = next(step.data for step in solution.steps if step.kind is StepKind.CLASSIFICATION)
    sequence, variable = classification.get("sequence", "a"), classification.get("variable", "n")
    formulas = [render_named_step(step, sequence, variable) for step in solution.steps]
    repeated = any(
        root["multiplicity"] > 1
        for step in solution.steps if step.kind is StepKind.ROOTS
        for root in step.data["roots"]
    )
    def named_text(step: SolutionStep) -> str:
        text = _text(step, solution.method, repeated)
        text = re.sub(r"\bn\b", lambda _: variable, text)
        return text.replace(f"a_{variable}", f"{sequence}_{variable}")

    return tuple(
        ExplainedStep(
            number=step.number, kind=step.kind, title=TITLES[step.kind],
            explanation=named_text(step), latex=latex,
        )
        for step, latex in zip(solution.steps, formulas)
    )
