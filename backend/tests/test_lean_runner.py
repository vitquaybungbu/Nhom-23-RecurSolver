import copy
import sys
from types import SimpleNamespace

from app.core.verification import LeanVerifier, lean_source, run_lean


def _fake(code: str):
    """Lệnh giả thay cho lean (chỉ để thử phần chạy tiến trình)."""
    return [sys.executable, "-c", code]


def _step(kind, **data):
    return {"kind": kind, "data": data}


def _term(c, b, power=0):
    return {"coefficient": c, "power": power, "base": b}


STEPS = [
    _step("characteristic_equation", coefficients=["5", "-6"]),
    _step("homogeneous_solution", terms=[{"root": "2", "constants": ["A"]},
                                         {"root": "3", "constants": ["B"]}]),
    _step("initial_system", equations=[{"coefficients": {"A": "1", "B": "1"}, "rhs": "1"},
                                       {"coefficients": {"A": "2", "B": "3"}, "rhs": "4"}]),
    _step("final_formula", expression=[_term("2", "3"), _term("-1", "2")]),
]
OUTPUT = SimpleNamespace(method="LINEAR_HOMOGENEOUS", steps=STEPS)


def test_run_results():
    assert run_lean("x", _fake("pass")) == {"compiled": True, "has_sorry": False}
    assert run_lean("x", _fake("raise SystemExit(1)")) == {"compiled": False, "has_sorry": False}
    assert run_lean("x", _fake("print(\"declaration uses 'sorry'\")"))["has_sorry"]
    assert run_lean("sorry", _fake("pass"))["has_sorry"]
    timeout = "print('maximum number of heartbeats'); raise SystemExit(1)"
    assert run_lean("x", _fake(timeout)) is None


def test_cannot_run_is_none():
    assert run_lean("x", ["/khong/co/lean"]) is None
    assert run_lean("x", _fake("import time; time.sleep(5)"), timeout=0.5) is None


def test_source_uses_solver_formula():
    text = lean_source("LINEAR_HOMOGENEOUS", STEPS)
    assert "1 * a n = (-1) * (2 : Int)^n + 2 * (3 : Int)^n" in text
    assert "sorry" not in text
    wrong = copy.deepcopy(STEPS)
    wrong[-1]["data"]["expression"][0]["coefficient"] = "7"
    assert "7 * (3 : Int)^n" in lean_source("LINEAR_HOMOGENEOUS", wrong)  # để Lean bác bỏ


def test_out_of_scope_is_none():
    assert lean_source("LINEAR_NON_HOMOGENEOUS", STEPS) is None
    assert lean_source("LINEAR_HOMOGENEOUS", []) is None
    negative = copy.deepcopy(STEPS)
    negative[-1]["data"]["expression"][0]["power"] = -1
    assert lean_source("LINEAR_HOMOGENEOUS", negative) is None
    shifted = copy.deepcopy(STEPS)
    shifted[2]["data"]["equations"].reverse()
    assert lean_source("LINEAR_HOMOGENEOUS", shifted) is None


def test_verifier():
    assert LeanVerifier(_fake("pass")).verify(OUTPUT) == {"compiled": True, "has_sorry": False}


def test_repeated_root_from_solver():
    steps = [
        _step("characteristic_equation", coefficients=["4", "-4"]),
        _step("homogeneous_solution", terms=[{"root": "2", "constants": ["A", "B"]}]),
        _step("initial_system", equations=[{"coefficients": {"A": "1", "B": "0"}, "rhs": "1"},
                                           {"coefficients": {"A": "2", "B": "2"}, "rhs": "4"}]),
        _step("final_formula", expression=[_term("1", "2"), _term("1", "2", 1)]),
    ]
    assert "(1 + 1 * (n : Int)) * (2 : Int)^n" in lean_source("LINEAR_HOMOGENEOUS", steps)
