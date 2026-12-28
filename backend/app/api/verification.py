"""M9.5 - POST /api/verification/lean."""
from fastapi import APIRouter, Depends, Response

from app.api.recurrence import get_solver
from app.core.verification import LeanVerifier
from app.schemas import VerificationResult
from app.schemas.recurrence import RecurrenceRequest
from app.services.explanation import explain
from app.services.solver import Solver, run_solver
from app.services.verification import Verifier, check

router = APIRouter(prefix="/api/verification", tags=["verification"])


def get_verifier() -> Verifier | None:
    return LeanVerifier()  # M7; cần lean trong PATH hoặc biến RECURSOLVER_LEAN


@router.post("/lean", response_model=VerificationResult)
def verify_lean(
    request: RecurrenceRequest,
    response: Response,
    solver: Solver = Depends(get_solver),
    verifier: Verifier | None = Depends(get_verifier),
) -> VerificationResult:
    raw = run_solver(solver, request)
    explain(raw, request.index_start)  # chặn đầu ra bộ giải sai trước khi kiểm chứng
    result = check(raw, verifier)
    response.headers["X-Mock"] = "true" if solver.is_mock else "false"
    return result
