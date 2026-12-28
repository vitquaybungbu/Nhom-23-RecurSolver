import json
from pathlib import Path

from check_solver import check

EXAMPLES = Path(__file__).parents[2] / "docs" / "examples"


def test_examples_pass():
    for path in EXAMPLES.glob("*.json"):
        assert check(str(path)) == 0


def test_wrong_formula_is_caught(tmp_path):
    content = json.loads((EXAMPLES / "homogeneous.json").read_text(encoding="utf-8"))
    content["output"]["steps"][-1]["data"]["expression"][0]["coefficient"] = "3"
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(content), encoding="utf-8")
    assert check(str(bad)) == 1


def test_missing_file():
    assert check("khong-co.json") == 1
