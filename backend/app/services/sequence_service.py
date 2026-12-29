"""Dich vu day so cho /api/sequence/infer va /compute.

infer:   dung M5 (Berlekamp-Massey, Nguoi 2), cap toi da 100.
compute: dung M6 (Fiduccia / ma tran / vong lap, Nguoi 2).
Quy uoc: a(n) = c1*a(n-1) + ... + ck*a(n-k), initial_values = a(0)..a(k-1).
"""
from __future__ import annotations

import time

from app.core.fast_compute import nth_term_fiduccia, nth_term_matrix, nth_term_sequential
from app.core.sequence import SequenceInputError, analyze_sequence
from app.schemas import (
    ComputeMethod,
    ComputeRequest,
    ComputeResult,
    ErrorCode,
    SequenceInferRequest,
    SequenceInferResult,
)

MAX_LOOP_N = 10 ** 6
MAX_WORK = 2 * 10 ** 7      # n * k
MAX_DIGITS = 100            # do dai he so, gia tri dau, modulus
_ALGORITHMS = {
    ComputeMethod.ITERATIVE: nth_term_sequential,
    ComputeMethod.MATRIX_POWER: nth_term_matrix,
    ComputeMethod.FIDUCCIA: nth_term_fiduccia,
}


class SequenceError(Exception):
    """Loi nghiep vu; router doi thanh ErrorResponse."""

    def __init__(self, code: ErrorCode, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


def infer(request: SequenceInferRequest) -> SequenceInferResult:
    """M5 (Nguoi 2): tim truy hoi cap nho nhat bang Berlekamp-Massey."""
    try:
        analysis = analyze_sequence(request.terms, training_terms=request.training_terms)
        return SequenceInferResult(**analysis.to_dict())
    except SequenceInputError as error:
        raise SequenceError(ErrorCode.UNSUPPORTED_RECURRENCE, str(error)) from error


def compute(request: ComputeRequest) -> ComputeResult:
    """M6 (Nguoi 2): AUTO dung Fiduccia; hai cach con lai de doi chung."""
    method = (ComputeMethod.FIDUCCIA if request.method == ComputeMethod.AUTO
              else request.method)
    values = [*request.coefficients, *request.initial_values, request.modulus]
    if any(len(v) > MAX_DIGITS for v in values):
        raise SequenceError(ErrorCode.COMPUTATION_LIMIT, "So qua dai (toi da 100 ky tu).")
    n, k = int(request.n), len(request.coefficients)
    if method == ComputeMethod.ITERATIVE and (n > MAX_LOOP_N or n * k > MAX_WORK):
        raise SequenceError(ErrorCode.COMPUTATION_LIMIT,
                            "Vuot gioi han vong lap; hay chon AUTO hoac FIDUCCIA.")

    start = time.perf_counter()
    q = int(request.modulus)
    coefficients = [int(c) % q for c in request.coefficients]
    initial = [int(v) % q for v in request.initial_values]
    value = _ALGORITHMS[method](coefficients, initial, n, q)
    return ComputeResult(
        value=str(value), n=request.n, modulus=request.modulus, method=method,
        elapsed_ms=(time.perf_counter() - start) * 1000,
    )
