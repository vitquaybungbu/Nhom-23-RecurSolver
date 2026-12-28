"""Hợp đồng dữ liệu TẠM THỜI của M8. Khi Data Model (bước 0) chốt, sửa tại đây.

Quy ước: số hữu tỷ truyền dạng chuỗi ("-3/2") hoặc int, tuyệt đối không dùng float.
"""
from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict


class ExplanationError(ValueError):
    """Dữ liệu bước giải không hợp lệ. `code` để M9 ánh xạ sang lỗi API."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


class Method(str, Enum):
    LINEAR_HOMOGENEOUS = "LINEAR_HOMOGENEOUS"
    LINEAR_NONHOMOGENEOUS = "LINEAR_NON_HOMOGENEOUS"


class StepKind(str, Enum):
    # Thứ tự khai báo chính là thứ tự trình bày trong lời giải.
    CLASSIFICATION = "classification"
    CHARACTERISTIC_EQUATION = "characteristic_equation"
    ROOTS = "roots"
    HOMOGENEOUS_SOLUTION = "homogeneous_solution"
    PARTICULAR_SOLUTION = "particular_solution"
    INITIAL_SYSTEM = "initial_system"
    CONSTANTS = "constants"
    FINAL_FORMULA = "final_formula"


class RawStep(BaseModel):
    """Một bước thô do bộ giải phát ra."""
    model_config = ConfigDict(frozen=True, extra="forbid")

    kind: StepKind
    data: dict[str, Any]


class SolutionStep(RawStep):
    """Bước đã được đánh số trong lời giải."""
    number: int


class Solution(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    method: Method
    steps: tuple[SolutionStep, ...]
