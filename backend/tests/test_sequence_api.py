from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def infer(terms):
    return client.post("/api/sequence/infer", json={"terms": terms})


def test_infer_uses_berlekamp_massey():
    body = infer(["2", "4", "10", "28", "82", "244"]).json()
    assert body["coefficients"] == ["4", "-3"]
    assert body["initial_conditions"] == {"0": "2", "1": "4"}
    assert body["uniquely_determined"] is True


def test_infer_order_too_large():
    # 201 so hang toan 0 roi den 1: cap 202 > 100
    response = infer(["0"] * 201 + ["1"])
    assert response.status_code == 422
    assert response.json()["code"] == "UNSUPPORTED_RECURRENCE"


def compute(method, n="30", **extra):
    body = {"coefficients": ["1", "1"], "initial_values": ["0", "1"], "n": n,
            "modulus": "1000000007", "method": method, **extra}
    return client.post("/api/sequence/compute", json=body)


def test_compute_methods_agree():
    for method in ("ITERATIVE", "MATRIX_POWER", "FIDUCCIA"):
        assert compute(method).json()["value"] == "832040"
    assert compute("AUTO").json()["method"] == "FIDUCCIA"


def test_compute_large_n():
    n = str(10 ** 18)
    fast = compute("FIDUCCIA", n=n).json()["value"]
    assert compute("MATRIX_POWER", n=n).json()["value"] == fast
    assert compute("ITERATIVE", n=n).json()["code"] == "COMPUTATION_LIMIT"
