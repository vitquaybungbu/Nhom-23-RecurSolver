# RecurSolver backend — INT-07

Từ thư mục `backend/`:

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
python demo.py
python -m uvicorn app.main:app --reload
```

Swagger UI: http://127.0.0.1:8000/docs

| Endpoint | Trạng thái INT-07 |
|---|---|
| GET /api/health | API chính |
| POST /api/recurrence/solve | DispatchSolver tuyến tính/hàm sinh/Master/Akra–Bazzi, X-Mock: false |
| POST /api/recurrence/export?format=markdown hoặc json | DispatchSolver tuyến tính/hàm sinh/Master/Akra–Bazzi |
| POST /api/verification/lean | DispatchSolver; Lean cũ không hỗ trợ nghiệm đại số/hàm sinh/kết luận tiệm cận; chưa nghiệm thu |
| POST /api/sequence/infer | M5 |
| POST /api/sequence/compute | M6 |

Lõi M1–M7 ở `app/core/`, M8 ở `app/core/explanation/` và `app/services/explanation.py`; M9 ở `app/api/`, `app/schemas/`, `app/services/`.
`app/services/solver.py` định nghĩa hợp đồng bộ giải. `app/services/dispatch_solver.py` nối M1/M2/M4 với M8; xem `docs/INT-06-07.md` (tại root).
