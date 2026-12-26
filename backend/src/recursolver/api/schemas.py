from typing import Literal

from pydantic import BaseModel, Field


class RecurrenceRequest(BaseModel):
    """Input contract for a recurrence-solving request."""

    expression: str = Field(
        min_length=1,
        description="Công thức truy hồi, ví dụ: a(n) = 2*a(n-1) + 1",
    )
    initial_conditions: dict[int, str] = Field(default_factory=dict)
    variable: str = "n"
    method: Literal["auto", "characteristic", "master", "generating_function"] = "auto"


class SolutionStep(BaseModel):
    title: str
    explanation: str
    latex: str | None = None


class RecurrenceResponse(BaseModel):
    status: Literal["success", "unsupported"]
    recurrence_type: str | None = None
    method: str | None = None
    closed_form_latex: str | None = None
    steps: list[SolutionStep] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)
