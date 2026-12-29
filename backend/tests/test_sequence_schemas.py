import pytest
from pydantic import ValidationError

from app.schemas import ComputeMethod, ComputeRequest, ComputeResult, SequenceInferRequest


def test_infer_ok_and_bad():
    SequenceInferRequest(terms=["1", "1", "2", "3/2"])
    with pytest.raises(ValidationError):
        SequenceInferRequest(terms=["1", "x"])
    with pytest.raises(ValidationError):
        SequenceInferRequest(terms=["1"])


def test_compute_big_n_as_string():
    r = ComputeRequest(coefficients=["1", "1"], initial_values=["0", "1"],
                       n="1000000000000000000", modulus="1000000007")
    assert r.n == "1000000000000000000" and r.method == ComputeMethod.AUTO


@pytest.mark.parametrize("kw", [
    {"n": "1000000000000000001"}, {"n": "-1"}, {"n": "1.5"},
    {"modulus": "1"}, {"modulus": "abc"},
    {"initial_values": ["0"]},                 # sai do dai
    {"coefficients": ["1/2", "1"]},            # he so phai nguyen
])
def test_compute_invalid(kw):
    base = {"coefficients": ["1", "1"], "initial_values": ["0", "1"], "n": "10", "modulus": "7"}
    base.update(kw)
    with pytest.raises(ValidationError):
        ComputeRequest(**base)


def test_order_limit():
    with pytest.raises(ValidationError):
        ComputeRequest(coefficients=["1"] * 101, initial_values=["0"] * 101,
                       n="5", modulus="7")


def test_result_roundtrip():
    r = ComputeResult(value="5", n="10", modulus="7", method=ComputeMethod.FIDUCCIA,
                      elapsed_ms=1.2)
    assert ComputeResult.model_validate_json(r.model_dump_json()) == r
