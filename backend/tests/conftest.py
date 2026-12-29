
import pytest

# Các test này của Người 3 viết cho bộ giải giả và khi chưa có Lean.
_MOCK_MODULES = {"test_api", "test_export_api", "test_verification_errors"}


@pytest.fixture(autouse=True)
def _mock_services(request):
    if request.module.__name__.split(".")[-1] not in _MOCK_MODULES:
        yield
        return
    from app.api.recurrence import get_solver
    from app.api.verification import get_verifier
    from app.main import app
    from app.services.mock_solver import MockSolver

    app.dependency_overrides[get_solver] = MockSolver
    app.dependency_overrides[get_verifier] = lambda: None
    yield
    app.dependency_overrides.clear()
