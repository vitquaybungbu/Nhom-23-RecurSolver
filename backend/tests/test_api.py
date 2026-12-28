import pytest
from fastapi.testclient import TestClient

from app.api.recurrence import get_solver
from app.main import app

client = TestClient(app)
VALID = {"recurrence": "a(n) = 5*a(n-1) - 6*a(n-2)", "initial_conditions": {"0": "1", "1": "4"}}


def solve(**changes):
    return client.post("/api/recurrence/solve", json={**VALID, **changes})


def test_health():
    assert client.get("/api/health").json() == {"status": "ok"}


def test_solve_real_homogeneous():
    response = solve()
    body = response.json()
    assert response.headers["X-Mock"] == "false"
    assert body["status"] == "success"
    assert body["formula"] == "a(n) = 2*3^n - 2^n"
    assert len(body["steps"]) == 7
    assert body["steps"][-1]["latex"] == r"a_n = 2 \cdot 3^{n} - 2^{n}"
    assert body["verification"]["lean"]["status"] == "not_verified"


def test_solve_real_nonhomogeneous():
    response = solve(recurrence="a(n)=2*a(n-1)+1", initial_conditions={"0": "0"})
    assert response.status_code == 200
    assert len(response.json()["steps"]) == 8


@pytest.mark.parametrize("changes", [
    {"initial_conditions": {"0": "2", "1": "4"}},
    {"recurrence": "a(n)=a(n-1)+a(n-2)"},
])
def test_mock_never_answers_other_problems(changes):
    from app.services.mock_solver import MockSolver
    app.dependency_overrides[get_solver] = MockSolver
    try:
        response = solve(**changes)
    finally:
        app.dependency_overrides.clear()
    assert response.status_code == 422
    assert response.json()["code"] == "UNSUPPORTED_RECURRENCE"


@pytest.mark.parametrize("raw", [None, {}, {"method": "X", "steps": []}, {"method": "LINEAR_HOMOGENEOUS", "steps": []}])
def test_bad_solver_output_is_reported(raw):
    class BrokenSolver:
        is_mock = True

        def solve(self, request):
            return raw

    app.dependency_overrides[get_solver] = BrokenSolver
    try:
        response = solve()
    finally:
        app.dependency_overrides.clear()
    assert response.status_code == 502
    assert response.json()["details"]["reason"] == "SOLVER_BAD_OUTPUT"


@pytest.mark.parametrize("changes", [
    {"recurrence": "   "},
    {"recurrence": "a(n)"},
    {"recurrence": "a(n) = __import__('os')"},
    {"recurrence": 5},
    {"method": "MAGIC"},
    {"initial_conditions": {"0": "1", "2": "4"}},
    {"initial_conditions": {"0": "1.5"}},
    {"initial_conditions": {"0": 1}},
    {"initial_conditions": {"00": "1"}},
    {"initial_conditions": {"0": "1/0"}},
    {"index_start": 1},
    {"index_start": "0"},
    {"variable": "nn"},
    {"unknown": 1},
])
def test_invalid_request(changes):
    response = solve(**changes)
    assert response.status_code == 422
    assert response.json()["status"] == "error"
    assert response.json()["code"] == "INVALID_INPUT"


@pytest.mark.parametrize("body", ["", "abc", "[]", '{"recurrence": NaN, "initial_conditions": {"0": "1"}}'])
def test_broken_body_is_not_a_server_error(body):
    safe = TestClient(app, raise_server_exceptions=False)
    response = safe.post("/api/recurrence/solve", content=body, headers={"content-type": "application/json"})
    assert 400 <= response.status_code < 500


@pytest.mark.parametrize("path", ["/api/recurrence/solve", "/api/recurrence/export", "/api/verification/lean"])
def test_missing_initial_conditions(path):
    response = client.post(path, json={"recurrence": VALID["recurrence"]})
    assert response.status_code == 422
    assert response.json()["code"] == "MISSING_INITIAL_CONDITIONS"


@pytest.mark.parametrize("method,status", [("AUTO", 200), ("CHARACTERISTIC_EQUATION", 200), ("MASTER_THEOREM", 422)])
def test_method_choice(method, status):
    assert solve(method=method).status_code == status
