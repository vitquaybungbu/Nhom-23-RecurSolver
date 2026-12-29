"""M9.3 - Solver Service. Bộ giải thật (Người 2) chỉ cần cài đặt giao thức Solver."""
from typing import Any, Protocol

from pydantic import BaseModel, ConfigDict

from app.schemas.recurrence import RecurrenceRequest


class UnsupportedRecurrence(Exception):
    """Bộ giải không xử lý được bài này."""


class MasterUnavailable(UnsupportedRecurrence):
    def __init__(self, message: str, reason: str):
        super().__init__(message)
        self.reason = reason


class ComputationLimit(Exception):
    """Exact result exceeds a supported API computation or serialization limit."""


class MissingInitialConditions(Exception):
    """Chưa có điều kiện đầu nên không tìm được hằng số."""


class SolverOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    method: str
    steps: list[dict[str, Any]]
    verification: dict[str, Any] | None = None


class Solver(Protocol):
    is_mock: bool

    def solve(self, request: RecurrenceRequest) -> dict[str, Any]:
        """Trả {"method", "steps", "verification"?}; ném UnsupportedRecurrence nếu không giải được."""
        ...


def run_solver(solver: Solver, request: RecurrenceRequest) -> dict[str, Any]:
    """Mọi route giải bài đều đi qua đây."""
    if solver.is_mock and not request.initial_conditions:
        raise MissingInitialConditions("Cần nhập điều kiện đầu để giải.")
    return solver.solve(request)
