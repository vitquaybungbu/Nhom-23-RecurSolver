"""M9.5 - POST /api/verification/lean."""
from fastapi import APIRouter, Depends, Response

from app.api.recurrence import get_solver
from app.services.request_verification import RequestLeanVerifier
from app.schemas import VerificationResult, SolutionResult, LeanCheck, VerificationStatus
from app.schemas.recurrence import RecurrenceRequest
from app.services.explanation import explain, numeric_check
from app.services.solver import Solver, SolverOutput, run_solver
from app.services.verification import Verifier, check

router = APIRouter(prefix="/api/verification", tags=["verification"])


def get_verifier() -> Verifier | None:
    return RequestLeanVerifier()  # máy chưa cài Lean thì kết quả là not_verified


@router.post("/lean", response_model=VerificationResult)
def verify_lean(
    request: RecurrenceRequest,
    response: Response,
    solver: Solver = Depends(get_solver),
    verifier: Verifier | None = Depends(get_verifier),
) -> VerificationResult:
    raw = run_solver(solver, request)
    if isinstance(raw, SolutionResult):
        lean = ((verifier.verify_generating_request(request, raw)
                 if raw.method.value == "GENERATING_FUNCTION"
                 else verifier.verify_algebraic_request(request, raw))
                if isinstance(verifier, RequestLeanVerifier) and not solver.is_mock
                else LeanCheck(status=VerificationStatus.UNAVAILABLE))
        result = VerificationResult(numeric=raw.verification.numeric, lean=lean)
    else:
        explain(raw, request.index_start)
        if isinstance(verifier, RequestLeanVerifier):
            output = SolverOutput.model_validate(raw)
            lean = (LeanCheck(status=VerificationStatus.UNAVAILABLE) if solver.is_mock
                    else verifier.verify_request(request, output))
            result = VerificationResult(numeric=numeric_check((output.verification or {}).get("numeric")), lean=lean)
        else:
            result = check(raw, verifier)
    response.headers["X-Mock"] = "true" if solver.is_mock else "false"
    return result
