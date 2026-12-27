"""Data Model dung chung (hop dong du lieu) cua RecurSolver - phien ban 1.

Quy uoc:
- So nguyen lon (n den 10^18, modulus) va so huu ty LUON la chuoi:
  JavaScript `number` mat chinh xac tu 2^53.
- So huu ty dang "p/q" (q > 0, toi gian) hoac "p" neu la so nguyen.
- Cong thuc dang van ban ASCII (a(n) = ...) va LaTeX trong truong rieng.
"""
from __future__ import annotations

import re
from enum import Enum
from typing import Dict, List, Optional

from pydantic import BaseModel, Field, field_validator

_INT = re.compile(r"^-?\d+$")
_RAT = re.compile(r"^-?\d+(/[1-9]\d*)?$")


class RecurrenceType(str, Enum):
    LINEAR_HOMOGENEOUS = "LINEAR_HOMOGENEOUS"
    LINEAR_NON_HOMOGENEOUS = "LINEAR_NON_HOMOGENEOUS"
    DIVIDE_AND_CONQUER = "DIVIDE_AND_CONQUER"
    AKRA_BAZZI = "AKRA_BAZZI"
    UNSUPPORTED = "UNSUPPORTED"


class SolveMethod(str, Enum):
    AUTO = "AUTO"
    CHARACTERISTIC_EQUATION = "CHARACTERISTIC_EQUATION"
    UNDETERMINED_COEFFICIENTS = "UNDETERMINED_COEFFICIENTS"
    GENERATING_FUNCTION = "GENERATING_FUNCTION"
    MASTER_THEOREM = "MASTER_THEOREM"
    AKRA_BAZZI = "AKRA_BAZZI"


class StepKind(str, Enum):
    SETUP = "SETUP"            # thiet lap, nhan dang
    TRANSFORM = "TRANSFORM"    # bien doi dai so
    ROOTS = "ROOTS"            # tim nghiem
    SOLVE_SYSTEM = "SOLVE_SYSTEM"  # giai he dieu kien dau
    RESULT = "RESULT"          # ket luan
    CHECK = "CHECK"            # kiem tra


class VerificationStatus(str, Enum):
    NOT_VERIFIED = "not_verified"
    PASSED = "passed"
    FAILED = "failed"
    UNAVAILABLE = "unavailable"   # vd. nghiem dac trung khong huu ty -> chua sinh Lean


class ErrorCode(str, Enum):
    SYNTAX_ERROR = "SYNTAX_ERROR"
    MISSING_INITIAL_CONDITIONS = "MISSING_INITIAL_CONDITIONS"
    INVALID_INPUT = "INVALID_INPUT"
    UNSUPPORTED_RECURRENCE = "UNSUPPORTED_RECURRENCE"
    MASTER_NOT_APPLICABLE = "MASTER_NOT_APPLICABLE"
    COMPUTATION_LIMIT = "COMPUTATION_LIMIT"
    LEAN_ERROR = "LEAN_ERROR"
    INTERNAL_ERROR = "INTERNAL_ERROR"


class RecurrenceProblem(BaseModel):
    """Dau vao chung cho parse / classify / solve."""
    recurrence: str = Field(min_length=1, max_length=500,
                            examples=["a(n) = 5*a(n-1) - 6*a(n-2)"])
    initial_conditions: Dict[str, str] = Field(
        default_factory=dict, examples=[{"0": "1", "1": "4"}])
    variable: str = Field(default="n", pattern=r"^[a-z]$")
    index_start: int = Field(default=0, ge=0, le=1000)
    method: SolveMethod = SolveMethod.AUTO

    @field_validator("initial_conditions")
    @classmethod
    def _check_ic(cls, v: Dict[str, str]) -> Dict[str, str]:
        for k, val in v.items():
            if not _INT.match(k) or int(k) < 0:
                raise ValueError(f"chi so dieu kien dau khong hop le: {k!r}")
            if not _RAT.match(val):
                raise ValueError(f"gia tri dieu kien dau khong hop le: {val!r}")
        return v


class SolutionStep(BaseModel):
    """Mot buoc giai - Nguoi 2 (solver) sinh du lieu tho, M8 dinh dang lai."""
    index: int = Field(ge=1)
    kind: StepKind
    title: str
    latex: str = ""
    explanation: str = ""          # tieng Viet; M8 dien vao
    meta: Dict[str, str] = Field(default_factory=dict)


class NumericCheck(BaseModel):
    status: VerificationStatus = VerificationStatus.NOT_VERIFIED
    terms_checked: int = Field(default=0, ge=0)
    first_mismatch_index: Optional[int] = None


class LeanCheck(BaseModel):
    status: VerificationStatus = VerificationStatus.NOT_VERIFIED
    has_sorry: Optional[bool] = None
    lean_file: Optional[str] = None
    log: Optional[str] = None


class VerificationResult(BaseModel):
    numeric: NumericCheck = Field(default_factory=NumericCheck)
    lean: LeanCheck = Field(default_factory=LeanCheck)

    @property
    def lean_verified(self) -> bool:
        """Chi 'verified' khi Lean PASS va khong con sorry."""
        return (self.lean.status == VerificationStatus.PASSED
                and self.lean.has_sorry is False)


class SolutionResult(BaseModel):
    status: str = Field(default="success", pattern="^(success|error)$")
    recurrence_type: RecurrenceType
    method: SolveMethod
    formula: str                    # ASCII, vd "a(n) = 2*3^n - 2^n"
    formula_latex: str = ""
    steps: List[SolutionStep] = Field(default_factory=list)
    verification: VerificationResult = Field(default_factory=VerificationResult)


class ErrorResponse(BaseModel):
    status: str = "error"
    code: ErrorCode
    message: str
    position: Optional[int] = Field(default=None, ge=0,
                                    description="vi tri ky tu loi cu phap")
    details: Dict[str, str] = Field(default_factory=dict)
