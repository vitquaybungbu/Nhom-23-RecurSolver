"""Luồng thật: công thức -> M1 -> M2 -> M4 -> M8 -> API (không dùng bộ giải giả)."""
import random

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def solve(recurrence, initial, **extra):
    body = {"recurrence": recurrence, "initial_conditions": initial, **extra}
    return client.post("/api/recurrence/solve", json=body)


@pytest.mark.parametrize("recurrence, initial, formula", [
    ("a(n)=5*a(n-1)-6*a(n-2)", {"0": "1", "1": "4"}, "a(n) = -2^n + 2*3^n"),
    ("a(n)=2*a(n-1)+1", {"0": "0"}, "a(n) = -1 + 2^n"),
    ("a(n)=4*a(n-1)-4*a(n-2)", {"0": "1", "1": "4"}, "a(n) = 2^n + n*2^n"),
])
def test_solves_real_problems(recurrence, initial, formula):
    response = solve(recurrence, initial)
    assert response.status_code == 200, response.json()
    assert response.headers["X-Mock"] == "false"
    assert response.json()["formula"] == formula
    assert response.json()["verification"]["numeric"]["status"] == "passed"


def test_random_problems_match_iteration():
    from fractions import Fraction
    from app.schemas.recurrence import RecurrenceRequest
    from app.services.linear_solver import LinearSolver

    rng = random.Random(11)
    for _ in range(300):
        roots = [rng.choice([-3, -2, -1, 1, 2, 3]) for _ in range(rng.randint(1, 4))]
        poly = [1]
        for r in roots:  # nhân (x - r)
            poly = [a - r * b for a, b in zip(poly + [0], [0] + poly)]
        coeffs = [-c for c in poly[1:]]
        u, v, base = rng.randint(-3, 3), rng.randint(-3, 3), rng.choice([1, 2, -2, 5])
        start, k = rng.randint(0, 3), len(coeffs)
        values = [Fraction(rng.randint(-5, 5), rng.randint(1, 3)) for _ in range(k)]
        source = "a(n)=" + "+".join(f"({c})*a(n-{i})" for i, c in enumerate(coeffs, 1))
        source += f"+(({u})*n+({v}))*({base})^n"
        request = RecurrenceRequest(
            recurrence=source, index_start=start,
            initial_conditions={str(start + i): str(x) for i, x in enumerate(values)})
        output = LinearSolver().solve(request)
        final = output["steps"][-1]["data"]["expression"]
        for n in range(start + k, start + k + 20):
            values.append(sum(c * values[-i] for i, c in enumerate(coeffs, 1))
                          + (u * n + v) * Fraction(base) ** n)
        for n, x in enumerate(values, start):
            assert x == sum(Fraction(t["coefficient"]) * n ** t["power"] * Fraction(t["base"]) ** n
                            for t in final), source


@pytest.mark.parametrize("recurrence, initial, code", [
    ("a(n)=2*a(n/2)+n", {"0": "1"}, "UNSUPPORTED_RECURRENCE"),
    ("a(n)=5*a(n-1)-6*a(n-2)", {"0": "1"}, "MISSING_INITIAL_CONDITIONS"),
    ("a(n)=2*a(n-1)", {"0": "1", "1": "7"}, "UNSUPPORTED_RECURRENCE"),
    ("a(n)=2*+*a(n-1)", {"0": "1"}, "SYNTAX_ERROR"),
])
def test_errors(recurrence, initial, code):
    response = solve(recurrence, initial)
    assert response.status_code == 422, response.json()
    assert response.json()["code"] == code


def test_api_accepts_irrational_characteristic_roots():
    response = solve("a(n)=a(n-1)+a(n-2)", {"0": "0", "1": "1"})
    assert response.status_code == 200, response.json()
    assert "sqrt(5)" in response.json()["formula"]
    assert response.json()["verification"]["numeric"]["status"] == "passed"
    assert response.json()["verification"]["lean"]["status"] == "not_verified"


def test_infer_and_compute():
    terms = [str(3 ** n + 2 ** n) for n in range(8)]
    body = client.post("/api/sequence/infer", json={"terms": terms}).json()
    assert body["coefficients"] == ["5", "-6"]
    request = {"coefficients": ["5", "-6"], "initial_values": ["2", "5"],
               "n": str(10 ** 18), "modulus": "1000000007"}
    result = client.post("/api/sequence/compute", json=request).json()
    assert result["method"] == "FIDUCCIA"
    q = 10 ** 9 + 7
    assert int(result["value"]) == (pow(3, 10 ** 18, q) + pow(2, 10 ** 18, q)) % q
