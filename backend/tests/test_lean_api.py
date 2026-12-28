"""Nối M7 với API. Dùng lệnh giả thay cho Lean để không phụ thuộc máy chạy test."""
import sys

import pytest
from fastapi.testclient import TestClient

from app.api.verification import get_verifier
from app.core.verification import LeanVerifier
from app.main import app

client = TestClient(app)
PROBLEM = {"recurrence": "a(n)=5*a(n-1)-6*a(n-2)",
           "initial_conditions": {"0": "1", "1": "4"}}


@pytest.mark.parametrize("exit_code, status", [(0, "passed"), (1, "failed")])
def test_lean_result_reaches_api(exit_code, status):
    fake = [sys.executable, "-c", f"raise SystemExit({exit_code})"]
    app.dependency_overrides[get_verifier] = lambda: LeanVerifier(command=fake)
    try:
        body = client.post("/api/verification/lean", json=PROBLEM).json()
    finally:
        app.dependency_overrides.clear()
    assert body["lean"]["status"] == status


def test_missing_lean_is_unavailable(monkeypatch):
    monkeypatch.setenv("RECURSOLVER_LEAN", "khong-co-lean")
    body = client.post("/api/verification/lean", json=PROBLEM).json()
    assert body["lean"]["status"] == "unavailable"
