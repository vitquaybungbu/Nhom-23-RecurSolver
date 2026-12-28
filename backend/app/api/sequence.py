"""POST /api/sequence/infer va /api/sequence/compute.

Moi loi tra theo ErrorResponse; loi kiem tra du lieu vao xu ly o app/api/errors.py.
"""

from typing import Any

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.schemas import (
    ComputeRequest,
    ComputeResult,
    ErrorResponse,
    SequenceInferRequest,
    SequenceInferResult,
)
from app.services import sequence_service
from app.services.sequence_service import SequenceError

router = APIRouter(prefix="/api/sequence", tags=["sequence"])

_ERRORS: dict[int | str, dict[str, Any]] = {422: {"model": ErrorResponse}}


def _error(error: SequenceError) -> JSONResponse:
    body = ErrorResponse(code=error.code, message=error.message)
    return JSONResponse(status_code=422, content=body.model_dump(mode="json"))


@router.post("/infer", response_model=SequenceInferResult, responses=_ERRORS)
def infer(request: SequenceInferRequest) -> SequenceInferResult | JSONResponse:
    try:
        return sequence_service.infer(request)
    except SequenceError as error:
        return _error(error)


@router.post("/compute", response_model=ComputeResult, responses=_ERRORS)
def compute(request: ComputeRequest) -> ComputeResult | JSONResponse:
    try:
        return sequence_service.compute(request)
    except SequenceError as error:
        return _error(error)
