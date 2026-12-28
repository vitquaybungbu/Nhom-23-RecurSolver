import pytest
from test_explanation import build, mock_payload

from app.core.explanation import ExplanationError, Level, list_conditions, present_verification


def test_conditions_of_mock_solution():
    conditions = list_conditions(build(mock_payload()), index_start=0)
    assert len(conditions) == 4
    assert sum(c.checked for c in conditions) == 2
    assert "n ≥ 0" in conditions[-1].text


def test_nonhomogeneous_adds_forcing_assumption():
    payload = mock_payload() + [{"kind": "particular_solution", "data": {"expression": []}}]
    conditions = list_conditions(build(payload, "LINEAR_NON_HOMOGENEOUS"))
    assert any("P(n)" in c.text and not c.checked for c in conditions)


@pytest.mark.parametrize("index,key,value", [
    (1, "coefficients", ["5"]),
    (1, "coefficients", ["5", "0"]),
    (4, "equations", [{"coefficients": {"A": "1"}, "rhs": "1"}]),
])
def test_inconsistent_data_is_rejected(index, key, value):
    payload = mock_payload()
    payload[index]["data"][key] = value
    with pytest.raises(ExplanationError) as info:
        list_conditions(build(payload))
    assert info.value.code == "INCONSISTENT_STEPS"


def numeric(passed=True, terms=200):
    return {"passed": passed, "terms_checked": terms}


def lean(compiled=True, has_sorry=False):
    return {"compiled": compiled, "has_sorry": has_sorry}


@pytest.mark.parametrize("payload,level", [
    (None, Level.NOT_VERIFIED),
    ({"numeric": numeric()}, Level.NUMERIC_ONLY),
    ({"numeric": numeric(terms=99)}, Level.NOT_VERIFIED),
    ({"lean": lean()}, Level.PROVED),
    ({"lean": lean(has_sorry=True)}, Level.NOT_VERIFIED),
    ({"numeric": numeric(), "lean": lean(compiled=False)}, Level.NUMERIC_ONLY),
    ({"numeric": numeric(passed=False), "lean": lean()}, Level.FAILED),
])
def test_verification_levels(payload, level):
    assert present_verification(payload).level is level


@pytest.mark.parametrize("payload", [
    {"numeric": {"passed": "false", "terms_checked": 100}},
    {"lean": {"compiled": True}},
    {"status": "verified"},
])
def test_invalid_verification_payload(payload):
    with pytest.raises(ExplanationError) as info:
        present_verification(payload)
    assert info.value.code == "INVALID_VERIFICATION"
