"""M8.6 - Trình bày kết quả kiểm chứng. M8 không tự kiểm chứng, chỉ diễn giải kết quả từ M7."""

from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, ValidationError

from .models import ExplanationError

MIN_TERMS = 100  # F6: đối chiếu ít nhất 100 số hạng


class _Strict(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class NumericCheck(_Strict):
    passed: StrictBool
    terms_checked: StrictInt = Field(ge=0)


class LeanCheck(_Strict):
    compiled: StrictBool
    has_sorry: StrictBool


class VerificationInput(_Strict):
    numeric: NumericCheck | None = None
    lean: LeanCheck | None = None


class Level(str, Enum):
    NOT_VERIFIED = "not_verified"
    NUMERIC_ONLY = "numeric_only"
    PROVED = "proved"
    FAILED = "failed"


class VerificationView(_Strict):
    level: Level
    headline: str
    details: tuple[str, ...]


HEADLINES = {
    Level.NOT_VERIFIED: "Chưa được kiểm chứng",
    Level.NUMERIC_ONLY: "Đã đối chiếu số học (chưa phải chứng minh)",
    Level.PROVED: "Đã được Lean 4 chứng minh",
    Level.FAILED: "Kiểm tra thất bại: công thức không khớp",
}


def present_verification(payload: dict[str, Any] | None = None) -> VerificationView:
    try:
        result = VerificationInput.model_validate({} if payload is None else payload)
    except ValidationError as error:
        raise ExplanationError("INVALID_VERIFICATION", str(error)) from error

    numeric, lean = result.numeric, result.lean
    level = Level.NOT_VERIFIED
    details = []

    if numeric is None:
        details.append("Chưa đối chiếu số học.")
    elif not numeric.passed:
        details.append(f"Đối chiếu số học phát hiện sai khác (đã kiểm tra {numeric.terms_checked} số hạng).")
    else:
        details.append(f"Khớp {numeric.terms_checked} số hạng khi đối chiếu số học.")
        if numeric.terms_checked >= MIN_TERMS:
            level = Level.NUMERIC_ONLY
        else:
            details.append(f"Cần ít nhất {MIN_TERMS} số hạng để công nhận đối chiếu.")

    if lean is None:
        details.append("Chưa chạy Lean 4.")
    elif lean.compiled and not lean.has_sorry:
        details.append("Lean 4 biên dịch thành công, không còn sorry.")
        level = Level.PROVED
    elif not lean.compiled:
        details.append("Lean 4 biên dịch lỗi: chưa có chứng minh.")
    else:
        details.append("Chứng minh Lean còn sorry: chưa hoàn chỉnh.")

    if numeric is not None and not numeric.passed:
        level = Level.FAILED  # phản ví dụ số được ưu tiên hơn mọi trạng thái khác

    return VerificationView(level=level, headline=HEADLINES[level], details=tuple(details))
