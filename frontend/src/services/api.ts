// Goi API backend. Duong dan tuong doi "/api": khi chay dev, Vite chuyen tiep sang cong 8000.
import type {
  ComputeRequest, ComputeResult, ErrorResponse, RecurrenceProblem,
  SequenceInferRequest, SequenceInferResult, SolutionResult, VerificationResult,
} from "../types/api";

/** Moi loi cua API deu nem ApiError; `body` theo ErrorResponse. */
export class ApiError extends Error {
  readonly body: ErrorResponse;
  readonly status: number; // 0 = khong ket noi duoc may chu

  constructor(body: ErrorResponse, status: number) {
    super(body.message);
    this.name = "ApiError";
    this.body = body;
    this.status = status;
  }
}

function internalError(message: string, status: number): ApiError {
  return new ApiError(
    { status: "error", code: "INTERNAL_ERROR", message, position: null, details: {} },
    status,
  );
}

function isErrorResponse(data: unknown): data is ErrorResponse {
  const d = data as Partial<ErrorResponse> | null;
  return d?.status === "error" && typeof d.code === "string" && typeof d.message === "string";
}

async function post<T>(path: string, payload: object): Promise<T> {
  let response: Response;
  try {
    response = await fetch(path, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
  } catch {
    throw internalError("Không kết nối được máy chủ.", 0);
  }

  // May chu tat thi proxy co the tra trang loi khong phai JSON.
  const data: unknown = await response.json().catch(() => null);
  if (response.ok && data !== null) return data as T;
  if (isErrorResponse(data)) throw new ApiError(data, response.status);
  throw internalError(`Máy chủ trả dữ liệu không đọc được (HTTP ${response.status}).`, response.status);
}

export const solve = (problem: RecurrenceProblem) =>
  post<SolutionResult>("/api/recurrence/solve", problem);

export const verifyLean = (problem: RecurrenceProblem) =>
  post<VerificationResult>("/api/verification/lean", problem);

export const inferSequence = (request: SequenceInferRequest) =>
  post<SequenceInferResult>("/api/sequence/infer", request);

export const computeTerm = (request: ComputeRequest) =>
  post<ComputeResult>("/api/sequence/compute", request);
