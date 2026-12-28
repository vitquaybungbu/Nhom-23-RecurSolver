"""Dich vu day so cho /api/sequence/infer va /compute.

infer:   Berlekamp-Massey (M5).
compute: Fiduccia (mac dinh), luy thua ma tran hoac vong lap (M6).
Quy uoc: a(n) = c1*a(n-1) + ... + ck*a(n-k), initial_values = a(0)..a(k-1).
"""
from __future__ import annotations

import time
from collections import deque

from app.core.fast_compute import RecurrenceInputError, nth_term_fiduccia, nth_term_matrix
from app.core.sequence import SequenceInputError, analyze_sequence
from app.schemas import (
    ComputeMethod, ComputeRequest, ComputeResult, ErrorCode,
    SequenceInferRequest, SequenceInferResult,
)

MAX_LOOP_N = 10 ** 6
MAX_WORK = 2 * 10 ** 7      # n * k (chi voi ITERATIVE)
MAX_DIGITS = 100            # do dai he so, gia tri dau, modulus


class SequenceError(Exception):
    """Loi nghiep vu; router doi thanh ErrorResponse."""

    def __init__(self, code: ErrorCode, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


def infer(request: SequenceInferRequest) -> SequenceInferResult:
    try:
        return SequenceInferResult(**analyze_sequence(request.terms).to_dict())
    except SequenceInputError as error:
        raise SequenceError(ErrorCode.UNSUPPORTED_RECURRENCE, str(error)) from error


def _iterate(coefficients: list[int], initial: list[int], n: int, q: int) -> int:
    k = len(coefficients)
    if n > MAX_LOOP_N or n * k > MAX_WORK:
        raise SequenceError(ErrorCode.COMPUTATION_LIMIT,
                            "Vuot gioi han vong lap; hay dung FIDUCCIA.")
    window = deque((v % q for v in initial), maxlen=k)
    if n < k:
        return window[n]
    for _ in range(n - k + 1):
        window.append(sum(c * a for c, a in zip(coefficients, reversed(window))) % q)
    return window[-1]


def compute(request: ComputeRequest) -> ComputeResult:
    values = [*request.coefficients, *request.initial_values, request.modulus]
    if any(len(v) > MAX_DIGITS for v in values):
        raise SequenceError(ErrorCode.COMPUTATION_LIMIT, "So qua dai (toi da 100 ky tu).")
    n, q = int(request.n), int(request.modulus)
    coefficients = [int(c) for c in request.coefficients]
    initial = [int(v) for v in request.initial_values]
    method = (ComputeMethod.FIDUCCIA if request.method is ComputeMethod.AUTO
              else request.method)
    algorithms = {
        ComputeMethod.ITERATIVE: _iterate,
        ComputeMethod.FIDUCCIA: nth_term_fiduccia,
        ComputeMethod.MATRIX_POWER: nth_term_matrix,
    }

    start = time.perf_counter()
    try:
        value = algorithms[method](coefficients, initial, n, q)
    except RecurrenceInputError as error:
        raise SequenceError(ErrorCode.INVALID_INPUT, str(error)) from error
    return ComputeResult(
        value=str(value), n=request.n, modulus=request.modulus,
        method=method,
        elapsed_ms=(time.perf_counter() - start) * 1000,
    )
