"""Dich vu day so cho /api/sequence/infer va /compute.

infer:   GIA LAP, chi nhan day Fibonacci 1,1,2,3,... (Berlekamp-Massey la M5, Nguoi 2).
compute: tinh that bang vong lap, gioi han nho (Fiduccia la M6, Nguoi 2).
Quy uoc: a(n) = c1*a(n-1) + ... + ck*a(n-k), initial_values = a(0)..a(k-1).
"""
from __future__ import annotations

import time
from collections import deque

from app.schemas import (
    ComputeMethod, ComputeRequest, ComputeResult, ErrorCode,
    SequenceInferRequest, SequenceInferResult,
)

MAX_LOOP_N = 10 ** 6
MAX_WORK = 2 * 10 ** 7      # n * k
MAX_DIGITS = 100            # do dai he so, gia tri dau, modulus


class SequenceError(Exception):
    """Loi nghiep vu; router doi thanh ErrorResponse."""

    def __init__(self, code: ErrorCode, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


def infer(request: SequenceInferRequest) -> SequenceInferResult:
    a, b = 1, 1
    for term in request.terms:
        if term != str(a):
            raise SequenceError(ErrorCode.UNSUPPORTED_RECURRENCE,
                                "Bo suy doan gia chi nhan day Fibonacci 1, 1, 2, 3, ...")
        a, b = b, a + b
    count = len(request.terms)
    return SequenceInferResult(
        order=2,
        coefficients=["1", "1"],
        recurrence="a(n) = a(n-1) + a(n-2)",
        initial_conditions={"0": "1", "1": "1"},
        terms_given=count,
        uniquely_determined=count >= 4,           # can >= 2L so hang
        terms_held_out_checked=max(0, count - 4),
    )


def compute(request: ComputeRequest) -> ComputeResult:
    if request.method not in (ComputeMethod.AUTO, ComputeMethod.ITERATIVE):
        raise SequenceError(ErrorCode.UNSUPPORTED_RECURRENCE,
                            f"Chua ho tro phuong phap {request.method.value}.")
    values = [*request.coefficients, *request.initial_values, request.modulus]
    if any(len(v) > MAX_DIGITS for v in values):
        raise SequenceError(ErrorCode.COMPUTATION_LIMIT, "So qua dai (toi da 100 ky tu).")
    n, k = int(request.n), len(request.coefficients)
    if n > MAX_LOOP_N or n * k > MAX_WORK:
        raise SequenceError(ErrorCode.COMPUTATION_LIMIT,
                            "Vuot gioi han vong lap; n lon can Fiduccia (chua co).")

    start = time.perf_counter()
    q = int(request.modulus)
    coefficients = [int(c) % q for c in request.coefficients]
    window = deque((int(v) % q for v in request.initial_values), maxlen=k)
    if n < k:
        value = window[n]
    else:
        for _ in range(n - k + 1):
            window.append(sum(c * a for c, a in zip(coefficients, reversed(window))) % q)
        value = window[-1]
    return ComputeResult(
        value=str(value), n=request.n, modulus=request.modulus,
        method=ComputeMethod.ITERATIVE,
        elapsed_ms=(time.perf_counter() - start) * 1000,
    )
