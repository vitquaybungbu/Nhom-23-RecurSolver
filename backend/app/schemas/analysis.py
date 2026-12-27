"""Model cho /api/recurrence/parse va /classify (phien ban 1).

Dung lai tu docs/step0/openapi.json vi file goc khong co trong cac goi buoc 0.
"""
from __future__ import annotations

from typing import Dict, List, Optional

from pydantic import BaseModel, Field

from .common import RecurrenceType, SolveMethod


class ParseResult(BaseModel):
    order: int = Field(ge=1)
    coefficients: List[str]
    forcing_term: Optional[str] = None
    initial_conditions: Dict[str, str] = Field(default_factory=dict)
    normalized: str


class ClassifyResult(BaseModel):
    recurrence_type: RecurrenceType
    suggested_method: SolveMethod
    reason: str = ""
