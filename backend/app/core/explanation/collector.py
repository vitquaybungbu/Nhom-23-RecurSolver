"""M8.1 - Thu thập các bước tính."""
from collections.abc import Iterable, Mapping
from copy import deepcopy
from typing import Any

from pydantic import ValidationError

from .models import ExplanationError, RawStep, StepKind

# Trường bắt buộc của từng bước (M8.3 sẽ dựa vào đây để sinh LaTeX).
REQUIRED_FIELDS: dict[StepKind, frozenset[str]] = {
    StepKind.CLASSIFICATION: frozenset({"order"}),
    StepKind.CHARACTERISTIC_EQUATION: frozenset({"coefficients"}),  # c1..ck
    StepKind.ROOTS: frozenset({"roots"}),  # [{"value", "multiplicity"}]
    StepKind.HOMOGENEOUS_SOLUTION: frozenset({"terms"}),
    StepKind.PARTICULAR_SOLUTION: frozenset({"expression"}),
    StepKind.INITIAL_SYSTEM: frozenset({"equations"}),
    StepKind.CONSTANTS: frozenset({"values"}),
    StepKind.GENERATING_SETUP: frozenset({'start', 'coefficients'}),
    StepKind.GENERATING_FRACTION: frozenset({'numerator', 'denominator'}),
    StepKind.PARTIAL_FRACTIONS: frozenset({'terms'}),
    StepKind.GENERATING_RESULT: frozenset({'expression', 'closed_form', 'start', 'numerator', 'denominator'}),
    StepKind.FINAL_FORMULA: frozenset({"expression"}),
}


def _reject_float(value: Any, path: str) -> None:
    if isinstance(value, float):
        raise ExplanationError("FLOAT_NOT_ALLOWED", f"{path}: dùng chuỗi phân số, không dùng float")
    if isinstance(value, Mapping):
        for key, item in value.items():
            _reject_float(item, f"{path}.{key}")
    elif isinstance(value, (list, tuple)):
        for index, item in enumerate(value):
            _reject_float(item, f"{path}[{index}]")


class StepCollector:
    def __init__(self) -> None:
        self._steps: list[RawStep] = []

    def add(self, kind: StepKind | str, data: Mapping[str, Any]) -> None:
        try:
            step_kind = StepKind(kind)
        except ValueError:
            raise ExplanationError("UNKNOWN_STEP", f"Loại bước không hỗ trợ: {kind!r}") from None
        if not isinstance(data, Mapping):
            raise ExplanationError("INVALID_STEP", f"{step_kind.value}: data phải là object")
        if step_kind not in REQUIRED_FIELDS:
            raise ExplanationError("UNKNOWN_STEP", "Bước tiệm cận phải đi qua adapter định lý")
        missing = REQUIRED_FIELDS[step_kind] - data.keys()
        if missing:
            raise ExplanationError("MISSING_FIELD", f"{step_kind.value}: thiếu {sorted(missing)}")
        _reject_float(data, step_kind.value)
        try:
            # deepcopy: bộ giải sửa dict sau đó cũng không ảnh hưởng lời giải.
            self._steps.append(RawStep(kind=step_kind, data=deepcopy(dict(data))))
        except ValidationError as error:
            raise ExplanationError("INVALID_STEP", str(error)) from error

    @classmethod
    def from_payload(cls, payload: Iterable[Mapping[str, Any]]) -> "StepCollector":
        """Điểm nối duy nhất với đầu ra của bộ giải (Người 2)."""
        collector = cls()
        if not isinstance(payload, (list, tuple)):
            raise ExplanationError("INVALID_STEP", "Danh sách bước phải là mảng")
        for item in payload:
            if not isinstance(item, Mapping) or set(item) != {"kind", "data"}:
                raise ExplanationError("INVALID_STEP", "Mỗi bước phải có đúng 'kind' và 'data'")
            collector.add(item["kind"], item["data"])
        return collector

    @property
    def steps(self) -> tuple[RawStep, ...]:
        return tuple(self._steps)
