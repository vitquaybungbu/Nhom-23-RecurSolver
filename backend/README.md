# RecurSolver backend (Người 3: Module 8 và 9)

    python -m pip install -r requirements.txt
    python -m pytest
    python demo.py                              # thử M8
    python -m uvicorn app.main:app --reload     # API: http://127.0.0.1:8000/docs

## API
| Endpoint | Trả về |
|---|---|
| GET /api/health | {status} |
| POST /api/recurrence/solve | SolutionResult, header X-Mock |
| POST /api/recurrence/export?format=markdown hoặc json | file tải về |
| POST /api/verification/lean | VerificationResult, header X-Mock |

Request: {"recurrence": "a(n)=5*a(n-1)-6*a(n-2)", "initial_conditions": {"0": "1", "1": "4"}, "variable": "n", "index_start": 0, "method": "AUTO"}
Lỗi (ErrorResponse): {"status": "error", "code", "message", "position", "details"}

## Điểm nối
- Bộ giải (Người 2): app/services/solver.py; thay tại get_solver() trong app/api/recurrence.py.
- Lean (M7): app/services/verification.py; thay tại get_verifier() trong app/api/verification.py.
- Định dạng từng bước: app/core/explanation/collector.py và latex.py.

## Chưa có
Bộ giải thật (đang dùng 2 bài mẫu), Lean, nghiệm vô tỷ/phức, Master, Akra-Bazzi, hàm sinh, xuất PDF,
các endpoint parse / classify / generating-function / akra-bazzi / sequence. CORS hoặc proxy: làm ở M10.

## Sau khi gộp bước 0 (27/12/2026)
- Data Model chung: app/schemas/{common,sequence,analysis}.py, bản TypeScript ở frontend/src/types/api.ts.
- API giải, kiểm chứng và lỗi đã dùng Data Model này (/export vẫn dùng Report của M8).
- Đặc tả bước 0: docs/step0/. Mã API bước 0 (chưa chạy được): reference/step0/.
