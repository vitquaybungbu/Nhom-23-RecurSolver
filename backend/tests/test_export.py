import copy
import json

import pytest
from test_explanation import mock_payload

from app.core.explanation import ExplanationError, build_report, to_json, to_markdown


def report(payload=None, **kwargs):
    return build_report("LINEAR_HOMOGENEOUS", payload or mock_payload(), **kwargs)


def test_markdown_export():
    text = to_markdown(report())
    assert text.count("## Bước ") == 7
    assert "a_n = 2 \\cdot 3^{n} - 2^{n}" in text
    assert "Chưa được kiểm chứng" in text


def test_json_export_round_trip():
    data = json.loads(to_json(report(verification={"lean": {"compiled": True, "has_sorry": False}})))
    assert data["verification"]["level"] == "proved"
    assert len(data["steps"]) == 7


JUNK = [None, "", "x", 0, -1, True, [], [None], ["x"], {}, {"x": None}]


def test_junk_data_only_raises_explanation_error():
    """Thay lần lượt từng trường bằng dữ liệu rác: không được lọt lỗi Python thô."""
    for index, step in enumerate(mock_payload()):
        for field in step["data"]:
            for junk in JUNK:
                payload = copy.deepcopy(mock_payload())
                payload[index]["data"][field] = junk
                try:
                    report(payload)
                except ExplanationError:
                    pass


@pytest.mark.parametrize("steps", [None, "abc", 5, [{"kind": [], "data": {}}]])
def test_junk_payload(steps):
    with pytest.raises(ExplanationError):
        build_report("LINEAR_HOMOGENEOUS", steps)


@pytest.mark.parametrize("index,field,value", [
    (1, "coefficients", "56"),
    (3, "terms", [{"root": "2", "constants": "AB"}]),
])
def test_string_is_not_treated_as_array(index, field, value):
    payload = mock_payload()
    payload[index]["data"][field] = value
    with pytest.raises(ExplanationError):
        report(payload)


@pytest.mark.parametrize("verification", ["", 0, False, []])
def test_junk_verification(verification):
    with pytest.raises(ExplanationError):
        report(verification=verification)
