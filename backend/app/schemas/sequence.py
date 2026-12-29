"""Model cho /api/sequence/infer va /api/sequence/compute (phien ban 1).

Quy uoc giu nguyen: so lon va so huu ty la CHUOI.
"""
from __future__ import annotations

import re
from enum import Enum

from pydantic import BaseModel, Field, field_validator, model_validator

_INT = re.compile(r"^-?\d+$")
_RAT = re.compile(r"-?[0-9]+(/0*[1-9][0-9]*)?")
MAX_N = 10 ** 18
MAX_ORDER = 100


class ComputeMethod(str, Enum):
    AUTO = "AUTO"
    ITERATIVE = "ITERATIVE"
    MATRIX_POWER = "MATRIX_POWER"
    FIDUCCIA = "FIDUCCIA"


class SequenceInferRequest(BaseModel):
    terms: list[str] = Field(min_length=2, max_length=5000,
                             examples=[["1", "1", "2", "3", "5", "8", "13", "21"]])

    training_terms: int | None = Field(default=None, ge=1, strict=True)

    @model_validator(mode="after")
    def _training_split(self) -> SequenceInferRequest:
        if self.training_terms is not None and self.training_terms >= len(self.terms):
            raise ValueError("training_terms phai nho hon so so hang")
        return self

    @field_validator("terms")
    @classmethod
    def _rational_terms(cls, v: list[str]) -> list[str]:
        for t in v:
            if not _RAT.fullmatch(t):
                raise ValueError(f"so hang khong hop le: {t!r}")
        return v


class SequenceInferResult(BaseModel):
    order: int = Field(ge=0)                       # cap nho nhat L
    coefficients: list[str]                        # c_1..c_L (huu ty)
    recurrence: str                                # "a(n) = a(n-1) + a(n-2)"
    initial_conditions: dict[str, str] = Field(default_factory=dict)
    terms_given: int = Field(ge=0)
    # True khi du 2L so hang FIT; khong khang dinh quy luat day vo han.
    uniquely_determined: bool
    terms_held_out_checked: int = Field(default=0, ge=0)
    training_terms: int | None = Field(default=None, ge=1)
    holdout_passed: bool | None = None
    first_holdout_mismatch: int | None = Field(default=None, ge=0)


class ComputeRequest(BaseModel):
    """a_n mod q cho truy hoi tuyen tinh he so nguyen cap k <= 100."""
    coefficients: list[str] = Field(min_length=1, max_length=MAX_ORDER)
    initial_values: list[str] = Field(min_length=1, max_length=MAX_ORDER)
    n: str = Field(examples=["1000000000000000000"])
    modulus: str = Field(examples=["1000000007"])
    method: ComputeMethod = ComputeMethod.AUTO

    @field_validator("coefficients", "initial_values")
    @classmethod
    def _ints(cls, v: list[str]) -> list[str]:
        for t in v:
            if not _INT.match(t):
                raise ValueError(f"phai la so nguyen (chuoi): {t!r}")
        return v

    @field_validator("n")
    @classmethod
    def _n(cls, v: str) -> str:
        if not re.match(r"^\d+$", v) or int(v) > MAX_N:
            raise ValueError("n phai la so nguyen khong am <= 10^18 (dang chuoi)")
        return v

    @field_validator("modulus")
    @classmethod
    def _q(cls, v: str) -> str:
        if not re.match(r"^\d+$", v) or int(v) < 2:
            raise ValueError("modulus phai la so nguyen >= 2 (dang chuoi)")
        return v

    @model_validator(mode="after")
    def _same_order(self) -> ComputeRequest:
        if len(self.initial_values) != len(self.coefficients):
            raise ValueError("so gia tri dau phai bang cap truy hoi k")
        return self


class ComputeResult(BaseModel):
    value: str                                     # a_n mod q
    n: str
    modulus: str
    method: ComputeMethod
    elapsed_ms: float | None = Field(default=None, ge=0)
