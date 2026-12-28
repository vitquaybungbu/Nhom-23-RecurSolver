"""M8.4 - Lời giải thích tiếng Việt theo mẫu, ghép với công thức LaTeX của M8.3."""
from pydantic import BaseModel, ConfigDict

from .latex import render_step
from .models import Method, Solution, SolutionStep, StepKind


class ExplainedStep(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    number: int
    kind: StepKind
    title: str
    explanation: str
    latex: tuple[str, ...]


TITLES = {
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


def explain_solution(solution: Solution) -> tuple[ExplainedStep, ...]:
    # render_step chạy trước để dữ liệu sai bị chặn bằng ExplanationError.
    formulas = [render_step(step) for step in solution.steps]
    repeated = any(
        root["multiplicity"] > 1
        for step in solution.steps if step.kind is StepKind.ROOTS
        for root in step.data["roots"]
    )
    return tuple(
        ExplainedStep(
            number=step.number, kind=step.kind, title=TITLES[step.kind],
            explanation=_text(step, solution.method, repeated), latex=latex,
        )
        for step, latex in zip(solution.steps, formulas)
    )
