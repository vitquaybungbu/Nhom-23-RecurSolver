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

/** Gửi POST; chỉ trả Response khi thành công, còn lại ném ApiError. */
async function send(path: string, payload: object): Promise<Response> {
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
  if (response.ok) return response;

  // May chu tat thi proxy co the tra trang loi khong phai JSON.
  const data: unknown = await response.json().catch(() => null);
  if (isErrorResponse(data)) throw new ApiError(data, response.status);
  throw internalError(`Máy chủ trả dữ liệu không đọc được (HTTP ${response.status}).`, response.status);
}

async function post<T>(
  path: string, payload: object, onHeaders?: (headers: Headers) => void,
): Promise<T> {
  const response = await send(path, payload);
  const data: unknown = await response.json().catch(() => null);
  if (data === null) {
    throw internalError(`Máy chủ trả dữ liệu không đọc được (HTTP ${response.status}).`, response.status);
  }
  onHeaders?.(response.headers);
  return data as T;
}

export type ExportFormat = "markdown" | "json" | "pdf";

/** File lời giải do máy chủ tạo (M9.7). */
export async function exportSolution(problem: RecurrenceProblem, format: ExportFormat) {
  const response = await send(`/api/recurrence/export?format=${format}`, problem);
  return response.blob();
}

/** `mock` = true khi máy chủ đang dùng bộ giải giả (header X-Mock). */
export async function solve(problem: RecurrenceProblem) {
  let mock = false;
  const result = await post<SolutionResult>("/api/recurrence/solve", problem,
    headers => { mock = headers.get("X-Mock") === "true"; });
  return { result, mock };
}

export const verifyLean = (problem: RecurrenceProblem) =>
  post<VerificationResult>("/api/verification/lean", problem);

export const inferSequence = (request: SequenceInferRequest) =>
  post<SequenceInferResult>("/api/sequence/infer", request);

export const computeTerm = (request: ComputeRequest) =>
  post<ComputeResult>("/api/sequence/compute", request);
