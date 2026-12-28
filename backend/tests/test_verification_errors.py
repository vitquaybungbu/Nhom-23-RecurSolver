import pytest
from fastapi.testclient import TestClient

from app.api.recurrence import get_solver
from app.api.verification import get_verifier
from app.main import app
from app.services.mock_solver import MockSolver
from test_api import VALID

client = TestClient(app, raise_server_exceptions=False)


@pytest.fixture(autouse=True)
def reset():
    yield
    app.dependency_overrides.clear()


def use_verifier(result):
    class Fake:
        def verify(self, output):
            return result

    app.dependency_overrides[get_verifier] = Fake


def verify():
    return client.post("/api/verification/lean", json=VALID)


def test_without_lean_is_not_verified():
    app.dependency_overrides[get_verifier] = lambda: None  # không phụ thuộc máy có Lean hay không
    body = verify().json()
    assert (body["lean"]["status"], body["lean"]["has_sorry"]) == ("unavailable", None)
    assert body["numeric"]["status"] == "not_verified"


@pytest.mark.parametrize("compiled,has_sorry,status", [
    (True, False, "passed"), (True, True, "not_verified"), (False, False, "failed"),
])
def test_with_lean_result(compiled, has_sorry, status):
    use_verifier({"compiled": compiled, "has_sorry": has_sorry})
    lean = verify().json()["lean"]
    assert (lean["status"], lean["has_sorry"]) == (status, has_sorry)


def test_solver_cannot_claim_lean_proof():
    class Claiming(MockSolver):
        def solve(self, request):
            return {**super().solve(request), "verification": {"lean": {"compiled": True, "has_sorry": False}}}

    app.dependency_overrides[get_solver] = Claiming
    app.dependency_overrides[get_verifier] = lambda: None
    assert verify().json()["lean"]["status"] == "unavailable"


def test_bad_verifier_output():
    use_verifier({"compiled": "yes"})
    response = verify()
    assert response.status_code == 502
    assert response.json()["details"]["reason"] == "VERIFIER_BAD_OUTPUT"


def test_unexpected_error_hides_details():
    class Crashing:
        is_mock = True

        def solve(self, request):
            raise RuntimeError("bí mật nội bộ")

    app.dependency_overrides[get_solver] = Crashing
    response = client.post("/api/recurrence/solve", json=VALID)
    assert response.status_code == 500
    assert response.json()["code"] == "INTERNAL_ERROR"
    assert "bí mật" not in response.text


@pytest.mark.parametrize("method,path,status,code", [
    ("get", "/khong-co", 404, "NOT_FOUND"),
    ("get", "/api/recurrence/solve", 405, "METHOD_NOT_ALLOWED"),
])
def test_http_errors_share_format(method, path, status, code):
    response = getattr(client, method)(path)
    assert response.status_code == status
    assert response.json()["details"]["reason"] == code
