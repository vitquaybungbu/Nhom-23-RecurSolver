# API Specification – RecurSolver (v0.1, mock)

Nguồn chuẩn: `docs/openapi.json` (sinh từ FastAPI). Chạy: `cd backend && uvicorn app.main:app --reload`, xem `/docs`.

## Quy ước chung
- JSON, UTF-8. **Số lớn và số hữu tỷ là chuỗi**: `"1000000000000000000"`, `"-3/4"`.
- Mọi lỗi cùng một dạng `ErrorResponse`: `{status:"error", code, message, position, details}`.
- 422: dữ liệu sai hoặc ngoài phạm vi hỗ trợ; 400: lỗi nghiệp vụ; 500: `INTERNAL_ERROR`.
- Lean chỉ coi là "verified" khi `lean.status == "passed"` **và** `has_sorry == false`.

## Endpoint
| Method | Đường dẫn | Vào | Ra | Trạng thái |
|---|---|---|---|---|
| GET | `/api/health` | – | `{status, version}` | thật |
| POST | `/api/recurrence/parse` | RecurrenceProblem | ParseResult | mock (bài mẫu) |
| POST | `/api/recurrence/classify` | RecurrenceProblem | ClassifyResult | mock (bài mẫu) |
| POST | `/api/recurrence/solve` | RecurrenceProblem | SolutionResult | mock (bài mẫu) |
| POST | `/api/recurrence/generating-function` | RecurrenceProblem | SolutionResult | từ chối (chưa có lõi) |
| POST | `/api/recurrence/akra-bazzi` | RecurrenceProblem | SolutionResult | từ chối (chưa có lõi) |
| POST | `/api/sequence/infer` | SequenceInferRequest | SequenceInferResult | mock (chỉ dãy Fibonacci) |
| POST | `/api/sequence/compute` | ComputeRequest | ComputeResult | vòng lặp thật, n ≤ 10^6 |
| POST | `/api/verification/lean` | RecurrenceProblem | VerificationResult | mock: luôn `unavailable` |

## Hợp đồng với đồng đội
- **Người 1 (M1–M3)** cung cấp lớp phân tích/phân loại thay `MockAnalyzer` (`parse`, `classify`).
- **Người 2 (M4–M7)** cung cấp `SolverBackend.solve(problem) -> SolutionResult` và dịch vụ dãy số (`infer`, `compute`), Lean. `SolutionStep` chỉ cần `kind`, `title`, `latex`; phần `explanation` tiếng Việt do M8 điền.
- Đổi model dùng chung = báo cả nhóm trước khi merge (cập nhật cả `schemas/` và `frontend/src/types/api.ts`).

## Ví dụ
```json
POST /api/recurrence/solve
{"recurrence":"a(n) = 5*a(n-1) - 6*a(n-2)","initial_conditions":{"0":"1","1":"4"}}
→ formula: "a(n) = 2*3^n - 2^n"
```
