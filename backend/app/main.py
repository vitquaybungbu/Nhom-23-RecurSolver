"""Điểm khởi chạy:  uvicorn app.main:app --reload"""
from fastapi import FastAPI

from app.api import recurrence, sequence, verification
from app.api.errors import register_error_handlers
from app.schemas import ErrorResponse

app = FastAPI(title="RecurSolver API", version="0.1.0",
              responses={422: {"model": ErrorResponse}})
app.include_router(recurrence.router)
app.include_router(sequence.router)
app.include_router(verification.router)
register_error_handlers(app)


@app.get("/api/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok"}
