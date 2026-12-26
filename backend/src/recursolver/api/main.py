from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from recursolver.api.schemas import RecurrenceRequest, RecurrenceResponse

app = FastAPI(
    title="RecurSolver API",
    description="REST API for solving recurrence relations step by step.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "recursolver-api"}


@app.post("/api/v1/solve", response_model=RecurrenceResponse)
def solve_recurrence(request: RecurrenceRequest) -> RecurrenceResponse:
    # TODO: Connect parser -> classifier -> solver -> explanation engine.
    # Do not silently return a fabricated mathematical solution.
    return RecurrenceResponse(
        status="unsupported",
        notes=[
            "Solver chưa được triển khai. Endpoint và API contract đã sẵn sàng để tích hợp.",
            f"Đầu vào đã nhận: {request.expression}",
        ],
    )
