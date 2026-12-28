"""M9.1 - Nhận request cho nhóm /api/recurrence."""
from fastapi import APIRouter, Depends, Response

from app.schemas import SolutionResult
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver
from app.services.explanation import explain, to_solution_result
from app.services.export import ExportFormat, export_report
from app.services.solver import Solver, run_solver

router = APIRouter(prefix="/api/recurrence", tags=["recurrence"])


def get_solver() -> Solver:
    return DispatchSolver()


_SOLVER_DEPENDENCY = Depends(get_solver)


@router.post("/solve", response_model=SolutionResult)
def solve(
    request: RecurrenceRequest, response: Response, solver: Solver = _SOLVER_DEPENDENCY
) -> SolutionResult:
    result = to_solution_result(run_solver(solver, request), request.index_start, request.variable)
    # SolutionResult không có trường mock nên báo qua header
    response.headers["X-Mock"] = "true" if solver.is_mock else "false"
    return result


@router.post("/export", response_class=Response)
def export(
    request: RecurrenceRequest,
    format: ExportFormat = ExportFormat.MARKDOWN,
    solver: Solver = _SOLVER_DEPENDENCY,
) -> Response:
    """M9.7 - giải rồi trả file tải về (server không lưu trạng thái)."""
    raw = run_solver(solver, request)
    report = explain(raw, request.index_start)
    body, media_type, filename = export_report(report, format, solver.is_mock, request, raw)
    headers = {"Content-Disposition": f'attachment; filename="{filename}"'}
    return Response(content=body, media_type=media_type, headers=headers)
