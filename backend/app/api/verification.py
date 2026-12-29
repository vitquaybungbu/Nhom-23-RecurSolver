"""M9.5 - POST /api/verification/lean."""

from typing import Any

from fastapi import APIRouter, Depends, Response

from app.api.recurrence import get_solver
from app.schemas import VerificationResult
from app.schemas.recurrence import RecurrenceRequest
from app.services.explanation import explain
from app.services.request_verification import RequestLeanVerifier
from app.services.solver import Solver, run_solver
from app.services.verification import Verifier, check

router = APIRouter(prefix="/api/verification", tags=["verification"])


def get_verifier() -> Verifier | None:
    return RequestLeanVerifier()


_SOLVER_DEPENDENCY = Depends(get_solver)


_VERIFIER_DEPENDENCY = Depends(get_verifier)


@router.post("/lean", response_model=VerificationResult)
def verify_lean(
    request: RecurrenceRequest,
    response: Response,
    solver: Solver = _SOLVER_DEPENDENCY,
    verifier: Verifier | None = _VERIFIER_DEPENDENCY,
) -> VerificationResult:
    raw = run_solver(solver, request)
    explain(raw, request.index_start)  # chặn đầu ra bộ giải sai trước khi kiểm chứng
    final: dict[str, Any] = next((s["data"] for s in raw["steps"] if s["kind"] == "final_formula"), {})
    algebraic = any(isinstance(r['value'], dict) for s in raw['steps'] if s['kind'] == 'roots' for r in s['data']['roots'])
    if isinstance(verifier, RequestLeanVerifier):
        verifier = None if solver.is_mock else verifier.bind(request)
    elif raw['method'] in ('ALGEBRAIC_ROOT_SUM', 'GENERATING_FUNCTION', 'MASTER_THEOREM', 'AKRA_BAZZI') or algebraic:
        verifier = None  # Legacy M7 supports neither algebraic nor generating certificates.
    elif request.index_start != 0 or final.get("start", 0) != 0 or final.get("exceptions"):
        verifier = None  # M7 legacy generator assumes zero-based initial window.
    result = check(raw, verifier)
    if raw["method"] == "ALGEBRAIC_ROOT_SUM" and result.lean.status.value == "passed":
        result.lean.log = "Kiểm chứng biểu diễn tổng lũy thừa Newton trên Q; chưa hình thức hóa tương đương với tổng nghiệm phức."
    response.headers["X-Mock"] = "true" if solver.is_mock else "false"
    return result
