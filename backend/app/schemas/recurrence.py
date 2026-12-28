"""M9.2 - Đầu vào của API: RecurrenceProblem (bước 0) kèm kiểm tra chặt hơn.

Chỉ kiểm tra hình thức; phân tích cú pháp công thức là việc của M1.
Điều kiện đầu được phép rỗng theo Data Model; route nào cần giải thì tự đòi (services/solver.py).
"""
import re

from pydantic import ConfigDict, Field, StrictInt, StrictStr, field_validator, model_validator

from .common import RecurrenceProblem

_INDEX = re.compile(r"0|[1-9][0-9]{0,5}")
_RATIONAL = re.compile(r"-?[0-9]+(/[1-9][0-9]*)?")
_ALLOWED = re.compile(r"[A-Za-z0-9_()+\-*/^=. ]+")
MAX_ORDER = 100  # đề tài: k <= 100


class RecurrenceRequest(RecurrenceProblem):
    model_config = ConfigDict(extra="forbid")

    # 2000 (bước 0 ghi 500): truy hồi cấp 100 viết ra dài hơn 500 ký tự
    recurrence: StrictStr = Field(min_length=1, max_length=2000)
    initial_conditions: dict[str, StrictStr] = Field(default_factory=dict, max_length=MAX_ORDER)
    index_start: StrictInt = Field(default=0, ge=0, le=1000)

    @field_validator("recurrence")
    @classmethod
    def check_recurrence(cls, value: str) -> str:
        value = value.strip()
        if not _ALLOWED.fullmatch(value):
            raise ValueError("Công thức rỗng hoặc chứa ký tự không hỗ trợ")
        if value.count("=") != 1:
            raise ValueError("Công thức phải có đúng một dấu '='")
        return value

    @field_validator("initial_conditions")
    @classmethod
    def check_conditions(cls, values: dict[str, str]) -> dict[str, str]:
        for index, value in values.items():
            if not _INDEX.fullmatch(index):
                raise ValueError(f"Chỉ số không hợp lệ: {index[:20]!r}")
            if len(value) > 100 or not _RATIONAL.fullmatch(value):
                raise ValueError(f"Giá trị tại chỉ số {index} phải là số nguyên hoặc phân số p/q")
        return values

    @model_validator(mode="after")
    def check_consecutive(self) -> "RecurrenceRequest":
        indexes = sorted(int(i) for i in self.initial_conditions)
        expected = list(range(self.index_start, self.index_start + len(indexes)))
        if indexes != expected:
            raise ValueError(f"Điều kiện đầu phải liên tiếp, bắt đầu từ chỉ số {self.index_start}")
        return self
