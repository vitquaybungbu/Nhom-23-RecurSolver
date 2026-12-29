# INT-01 — Bàn giao hợp nhất repository

## Phạm vi

Chỉ chuẩn hóa repository; chưa kết nối solver thật, chưa thay schema API hay thuật toán. Bản ZIP mới là snapshot đầy đủ, không phải overlay. Giải nén vào thư mục mới; nếu dùng Git trên branch hiện có, phải xóa riêng các file scaffold đã loại bỏ (copy đè không tự xóa file). Không xóa thư mục `.git`.

## Quy tắc hợp nhất

M1–M7 ưu tiên lõi nguồn A, M8–M10 lấy nguồn B. Các file chung backend/app giống byte; giữ toàn bộ. Tám đường dẫn khác nội dung: `.gitignore`, `README.md`, `PROGRESS.md`, `backend/pyproject.toml`, `backend/requirements.txt`, `backend/tests/conftest.py`, `backend/tests/test_polynomial.py`, `backend/tests/test_rational.py`. Ba file test/conftest dùng nguồn A; hai test đại số chỉ khác newline. README/PROGRESS gốc được giữ trong `docs/lich_su/INT01_sources/`.

## Thay đổi cấu trúc

- Loại `backend/src/recursolver/` (13 file); không còn package runtime trùng. `backend/tests/test_health.py` import `app.main` thay vì scaffold.
- Loại `frontend/src/lib/api.ts` không có call site, import type không tồn tại; giữ `frontend/src/services/api.ts` nguyên trạng. Đây là dọn scaffold sớm, không phải hoàn thành INT-07. Cập nhật `.env.example` vì client chính dùng URL tương đối.
- `pyproject.toml`: package discovery app/app.*, pytest và mypy path trỏ vào backend. Giữ project name recursolver-backend, Python >=3.11, dependency API và dev; pytest cho phép >=8,<10 theo lõi.
- `requirements.txt` chứa dependency runtime/dev thống nhất. `requirements-nguoi2.txt` là alias `-r requirements.txt` để lệnh cũ vẫn dùng được.
- `.github/workflows/ci.yml`: coverage app, Ruff app/tests, Node 22; bỏ cache tham chiếu lockfile chưa tồn tại. Không tạo lockfile giả. Giữ Lean CI cũ; static type gate, pin Lean, npm ci và coverage threshold chưa nghiệm thu.
- README song ngữ, backend README, PROJECT_STRUCTURE, PROGRESS và gitignore cập nhật.

## Kiểm thử mới

Môi trường Python 3.13.5, Node 22.16.0; pytest 9.0.2, FastAPI 0.128.2, Pydantic 2.13.5. AST parse 115 file Python, không lỗi. 13 package app được setuptools phát hiện. Mã Python backend/app đối chiếu từng byte với hai nguồn: không đổi. Toàn bộ 43 file test được giữ, test health sửa import.

- `python -m pytest -q`: exit 2, 12 collection errors do thiếu Hypothesis. Cài Hypothesis thử nhưng không tìm được bản phân phối có thể truy cập.
- Chạy lại với 12 file bị lỗi collection loại khỏi lệnh (không sửa test): 276 passed in 22.81s, exit 0. Log đầy đủ: `docs/INT01_test_subset.log`, `docs/INT01_test_full.log`.
- TestClient health 200; mock solve 200 X-Mock true; /api/v1/solve cũ không tồn tại. M4 và M5/M6 Fibonacci a(20)=6765.
- npm registry DNS EAI_AGAIN, chưa có lockfile hay build. Không chạy Lean/Lake, Ruff, mypy hay CI thực. Không tuyên bố full suite/coverage/mutation đạt.

## Chạy lại trên máy local

Từ root snapshot:

```powershell
cd backend
python -m pip install -e ".[dev]"
python -m pytest -q
python -m uvicorn app.main:app --reload
```

Terminal khác, từ root snapshot:

```powershell
cd frontend
npm install
npm run build
npm run dev
```

Khi tạo được lockfile, commit `frontend/package-lock.json` và chuyển CI qua npm ci ở checkpoint kiểm thử. Không commit node_modules/.venv/.lake.

## Git commit đề xuất

`chore(integration): consolidate repository structure and dependencies`

## Còn lại

INT-02 mới viết DispatchSolver. API solve/export/Lean vẫn dùng MockSolver. Không ghép sáu patch M7; không sửa M5/M7. Chờ người dùng ra lệnh tiếp.
