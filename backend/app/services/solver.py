"""M9.3 - Solver Service. Bộ giải thật (Người 2) chỉ cần cài đặt giao thức Solver."""
from typing import Any, Protocol

from pydantic import BaseModel, ConfigDict

from app.schemas.recurrence import RecurrenceRequest
from app.schemas import SolutionResult


class UnsupportedRecurrence(Exception):
    """Bộ giải không xử lý được bài này."""


class MissingInitialConditions(Exception):
    """Chưa có điều kiện đầu nên không tìm được hằng số."""


class SolverOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    method: str
    steps: list[dict[str, Any]]
    verification: dict[str, Any] | None = None


class Solver(Protocol):
    is_mock: bool

    def solve(self, request: RecurrenceRequest) -> dict[str, Any] | SolutionResult:
        """Trả {"method", "steps", "verification"?}; ném UnsupportedRecurrence nếu không giải được."""
        ...


def run_solver(solver: Solver, request: RecurrenceRequest) -> dict[str, Any] | SolutionResult:
    """Mọi route giải bài đều đi qua đây."""
    if not request.initial_conditions:
        raise MissingInitialConditions("Cần nhập điều kiện đầu để giải.")
    return solver.solve(request)
