from fastapi import FastAPI

app = FastAPI(
    title="RecurSolver API",
    description="A recurrence equation solver",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to RecurSolver!"
    }


@app.get("/api/health")
def health():
    return {
        "status": "healthy"
    }
