"""M9.5 - Verification Service. Bộ kiểm chứng Lean (M7, Người 2) cài đặt giao thức Verifier."""
from typing import Any, Protocol

from app.core.explanation import ExplanationError, present_verification
from app.schemas import LeanCheck, VerificationResult, VerificationStatus

from .explanation import numeric_check
from .solver import SolverOutput

NO_LEAN = "Không kiểm chứng được: máy chủ chưa cài Lean 4, bài ngoài phạm vi hoặc quá thời gian."


class VerifierBadOutput(Exception):
    pass


class Verifier(Protocol):
    def verify(self, output: SolverOutput) -> dict[str, Any] | None:
        """Trả {"compiled": bool, "has_sorry": bool}."""
        ...


def _lean_check(lean: dict[str, Any] | None) -> LeanCheck:
    """`lean` đã được kiểm tra cấu trúc."""
    if lean is None:
        return LeanCheck()
    if not lean["compiled"]:
        status = VerificationStatus.FAILED
    elif lean["has_sorry"]:
        status = VerificationStatus.NOT_VERIFIED  # còn sorry: chưa phải chứng minh
    else:
        status = VerificationStatus.PASSED
    return LeanCheck(status=status, has_sorry=lean["has_sorry"])


def check(raw: Any, verifier: Verifier | None) -> VerificationResult:
    """`raw` phải được explain() kiểm tra trước. verifier=None: chưa nối Lean."""
    output = SolverOutput.model_validate(raw)
    payload = dict(output.verification or {})
    payload.pop("lean", None)  # chỉ tin kết quả Lean từ bộ kiểm chứng, không tin bộ giải
    if verifier is not None:
        payload["lean"] = verifier.verify(output)
    try:
        present_verification(payload)  # M8.6 chặn dữ liệu sai cấu trúc
    except ExplanationError as error:
        raise VerifierBadOutput(error.message) from error
    if payload.get("lean") is None:  # chưa nối Lean, hoặc M7 không kiểm chứng được
        lean = LeanCheck(status=VerificationStatus.UNAVAILABLE, log=NO_LEAN)
    else:
        lean = _lean_check(payload["lean"])
    return VerificationResult(numeric=numeric_check(payload.get("numeric")), lean=lean)
