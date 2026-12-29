from fastapi.testclient import TestClient
from test_api import VALID

from app.api.recurrence import get_solver
from app.main import app
from app.services.mock_solver import MockSolver

client = TestClient(app)


def export(**params):
    return client.post("/api/recurrence/export", json=VALID, params=params)


def test_markdown_download():
    response = export()
    assert response.status_code == 200
    assert 'filename="loi_giai.md"' in response.headers["content-disposition"]
    assert "BỘ GIẢI GIẢ" not in response.text and "## Bước 7." in response.text


def test_json_download():
    body = export(format="json").json()
    assert body["mock"] is False and len(body["report"]["steps"]) == 7


def test_unknown_format():
    assert export(format="csv").status_code == 422


def test_solve_ignores_lean_claim_from_solver():
    class Claiming(MockSolver):
        def solve(self, request):
            return {**super().solve(request), "verification": {"lean": {"compiled": True, "has_sorry": False}}}

    app.dependency_overrides[get_solver] = Claiming
    try:
        body = client.post("/api/recurrence/solve", json=VALID).json()
    finally:
        app.dependency_overrides.clear()
    assert body["verification"]["lean"]["status"] == "not_verified"
