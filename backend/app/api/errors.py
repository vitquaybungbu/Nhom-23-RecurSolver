"""M9.6 - Mọi lỗi trả cùng một dạng ErrorResponse (Data Model bước 0).

{"status": "error", "code", "message", "position", "details"}
`code` thuộc ErrorCode; lý do chi tiết hơn (nếu có) nằm ở details["reason"].
"""
import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from app.core.explanation import ExplanationError
from app.core.parser.errors import ParseError
from app.core.solvers.master import MasterNotApplicable
from app.schemas import ErrorCode, ErrorResponse
from app.services.solver import MissingInitialConditions, UnsupportedRecurrence
from app.services.verification import VerifierBadOutput

logger = logging.getLogger("recursolver")


def _reply(status: int, code: ErrorCode, message: str, headers=None, **details: str) -> JSONResponse:
    body = ErrorResponse(code=code, message=message, details=details)
    return JSONResponse(status_code=status, content=body.model_dump(mode="json"), headers=headers)


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(RequestValidationError)
    def invalid_request(_: Request, error: RequestValidationError):
        # Chỉ báo lỗi đầu tiên; không chép lại cả dữ liệu người dùng (NaN sẽ làm hỏng JSON).
        first = error.errors()[0]
        field = ".".join(str(p) for p in first["loc"][1:]) or "body"
        return _reply(422, ErrorCode.INVALID_INPUT,
                      f"Dữ liệu không hợp lệ tại '{field}': {first['msg']}", field=field)

    @app.exception_handler(ParseError)
    def bad_syntax(_: Request, error: ParseError):
        return _reply(422, ErrorCode.SYNTAX_ERROR, str(error))

    @app.exception_handler(MasterNotApplicable)
    def master_not_applicable(_: Request, error: MasterNotApplicable):
        return _reply(422, ErrorCode.MASTER_NOT_APPLICABLE, str(error), reason=error.reason)

    @app.exception_handler(UnsupportedRecurrence)
    def unsupported(_: Request, error: UnsupportedRecurrence):
        return _reply(422, ErrorCode.UNSUPPORTED_RECURRENCE, str(error))

    @app.exception_handler(MissingInitialConditions)
    def missing_conditions(_: Request, error: MissingInitialConditions):
        return _reply(422, ErrorCode.MISSING_INITIAL_CONDITIONS, str(error))

    @app.exception_handler(ExplanationError)
    def bad_solver(_: Request, error: ExplanationError):
        return _reply(502, ErrorCode.INTERNAL_ERROR, f"{error.code}: {error.message}",
                      reason="SOLVER_BAD_OUTPUT")

    @app.exception_handler(VerifierBadOutput)
    def bad_verifier(_: Request, error: VerifierBadOutput):
        return _reply(502, ErrorCode.LEAN_ERROR, "Bộ kiểm chứng trả dữ liệu sai cấu trúc.",
                      reason="VERIFIER_BAD_OUTPUT")

    @app.exception_handler(HTTPException)
    def http_error(_: Request, error: HTTPException):
        reason = {404: "NOT_FOUND", 405: "METHOD_NOT_ALLOWED"}.get(error.status_code, "HTTP_ERROR")
        return _reply(error.status_code, ErrorCode.INVALID_INPUT, str(error.detail),
                      headers=error.headers, reason=reason)

    @app.exception_handler(Exception)
    def unexpected(_: Request, error: Exception):
        logger.error("Lỗi không lường trước", exc_info=error)  # chi tiết chỉ ghi ở máy chủ
        return _reply(500, ErrorCode.INTERNAL_ERROR, "Máy chủ gặp lỗi không lường trước.")
