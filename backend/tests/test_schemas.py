import pytest
from pydantic import ValidationError

from app.schemas import *


def test_problem_ok():
    p = RecurrenceProblem(recurrence="a(n) = 5*a(n-1) - 6*a(n-2)",
                          initial_conditions={"0": "1", "1": "4"})
    assert p.method == SolveMethod.AUTO and p.variable == "n"


@pytest.mark.parametrize("ic", [{"x": "1"}, {"-1": "1"}, {"0": "1.5"}, {"0": "1/0"}])
def test_problem_bad_ic(ic):
    with pytest.raises(ValidationError):
        RecurrenceProblem(recurrence="a(n)=a(n-1)", initial_conditions=ic)


def test_rational_and_big_ints_as_strings():
    p = RecurrenceProblem(recurrence="a(n)=a(n-1)",
                          initial_conditions={"0": "-3/4"})
    assert p.initial_conditions["0"] == "-3/4"


def test_result_roundtrip_and_lean_rule():
    r = SolutionResult(recurrence_type=RecurrenceType.LINEAR_HOMOGENEOUS,
                       method=SolveMethod.CHARACTERISTIC_EQUATION,
                       formula="a(n) = 2*3^n - 2^n")
    assert SolutionResult.model_validate_json(r.model_dump_json()) == r
    assert not r.verification.lean_verified
    r.verification.lean = LeanCheck(status=VerificationStatus.PASSED, has_sorry=None)
    assert not r.verification.lean_verified      # thieu thong tin sorry -> khong cong nhan
    r.verification.lean.has_sorry = False
    assert r.verification.lean_verified


def test_error_response():
    e = ErrorResponse(code=ErrorCode.SYNTAX_ERROR, message="thieu ngoac", position=7)
    assert e.status == "error"
