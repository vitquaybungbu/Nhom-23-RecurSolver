import pytest

from app.core.explanation import ExplanationError, StepCollector, StepKind, build_solution


def mock_payload():
    """a(n)=5a(n-1)-6a(n-2), a0=1, a1=4  =>  a(n) = 2*3^n - 2^n"""
    return [
        {"kind": "classification", "data": {"order": 2}},
        {"kind": "characteristic_equation", "data": {"coefficients": ["5", "-6"]}},
        {"kind": "roots", "data": {"roots": [
            {"value": "2", "multiplicity": 1}, {"value": "3", "multiplicity": 1}]}},
        {"kind": "homogeneous_solution", "data": {"terms": [
            {"root": "2", "constants": ["A"]}, {"root": "3", "constants": ["B"]}]}},
        {"kind": "initial_system", "data": {"equations": [
            {"coefficients": {"A": "1", "B": "1"}, "rhs": "1"},
            {"coefficients": {"A": "2", "B": "3"}, "rhs": "4"}]}},
        {"kind": "constants", "data": {"values": {"A": "-1", "B": "2"}}},
        {"kind": "final_formula", "data": {"expression": [
            {"coefficient": "2", "power": 0, "base": "3"},
            {"coefficient": "-1", "power": 0, "base": "2"}]}},
    ]


def build(payload, method="LINEAR_HOMOGENEOUS"):
    return build_solution(method, StepCollector.from_payload(payload).steps)


def error_code(action):
    with pytest.raises(ExplanationError) as info:
        action()
    return info.value.code


def test_mock_answer_matches_direct_computation():
    values = [1, 4]
    for n in range(2, 50):
        values.append(5 * values[n - 1] - 6 * values[n - 2])
    assert values == [2 * 3**n - 2**n for n in range(50)]


def test_steps_are_ordered_and_numbered_even_if_input_is_shuffled():
    solution = build(list(reversed(mock_payload())))
    assert [s.number for s in solution.steps] == list(range(1, 8))
    assert solution.steps[0].kind == StepKind.CLASSIFICATION
    assert solution.steps[-1].kind == StepKind.FINAL_FORMULA


def test_nonhomogeneous_requires_particular_solution():
    assert error_code(lambda: build(mock_payload(), "LINEAR_NON_HOMOGENEOUS")) == "MISSING_STEP"
    payload = mock_payload() + [{"kind": "particular_solution", "data": {"expression": [{"coefficient": "1", "power": 0, "base": "1"}]}}]
    assert build(payload, "LINEAR_NON_HOMOGENEOUS").steps[4].kind == StepKind.PARTICULAR_SOLUTION
    assert error_code(lambda: build(payload)) == "UNEXPECTED_STEP"


def test_duplicate_step():
    payload = mock_payload()
    assert error_code(lambda: build(payload + payload[:1])) == "DUPLICATE_STEP"


def test_multiplicity_must_match_order():
    payload = mock_payload()
    payload[2]["data"]["roots"][0]["multiplicity"] = 2
    assert error_code(lambda: build(payload)) == "INCONSISTENT_STEPS"


@pytest.mark.parametrize("kind,data,code", [
    ("abc", {}, "UNKNOWN_STEP"),
    ("roots", {}, "MISSING_FIELD"),
    ("constants", {"values": {"A": 0.5}}, "FLOAT_NOT_ALLOWED"),
    ("roots", None, "INVALID_STEP"),
])
def test_collector_rejects_bad_step(kind, data, code):
    assert error_code(lambda: StepCollector().add(kind, data)) == code


def test_collector_copies_data():
    data = {"values": {"A": "1"}}
    collector = StepCollector()
    collector.add(StepKind.CONSTANTS, data)
    data["values"]["A"] = "9"
    assert collector.steps[0].data["values"]["A"] == "1"


def test_unsupported_method():
    assert error_code(lambda: build(mock_payload(), "AKRA_BAZZI")) == "UNSUPPORTED_METHOD"
