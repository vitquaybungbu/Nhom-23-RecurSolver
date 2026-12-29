# RecurSolver (English below)

**Ứng dụng giải công thức truy hồi và trình bày lời giải từng bước.**

[Phiên bản v1.0.0](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/releases/tag/v1.0.0) · [Tải ứng dụng Windows](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/releases/download/v1.0.0/RecurSolver_v1.0.0.zip) · [English](#english)

## 1. Giới thiệu

RecurSolver là ứng dụng web hỗ trợ giải và phân tích công thức truy hồi, lựa chọn phương pháp phù hợp và trình bày lời giải dưới dạng toán học.

Dự án được thực hiện bởi **Nhóm 23 – Trường Đại học Việt Nhật**, trong khuôn khổ **Bài tập dự án số 11 – Toán rời rạc**.

## 2. Chức năng chính

- **Nhập và phân loại:** Phân tích công thức truy hồi và điều kiện đầu.
- **Giải truy hồi:** Phương trình đặc trưng, hàm sinh, định lý Master và phương pháp Akra–Bazzi.
- **Phân tích dãy số:** Suy luận truy hồi bằng thuật toán Berlekamp–Massey.
- **Tính số hạng:** Tính nhanh bằng thuật toán Fiduccia, hỗ trợ modulo.
- **Kiểm chứng:** Đối chiếu số học và chứng minh hình thức bằng Lean 4 trong phạm vi hỗ trợ.
- **Trình bày và xuất lời giải:** Công thức toán học bằng KaTeX; xuất Markdown, JSON và PDF.

## 3. Cấu trúc thư mục

```text
RecurSolver/
├── backend/
│   ├── app/                 # Lõi thuật toán, dịch vụ và REST API
│   ├── tests/               # Kiểm thử backend
│   └── pyproject.toml       # Cấu hình và dependencies Python
├── frontend/                # Giao diện React và kiểm thử frontend
├── lean4/                   # Định nghĩa và chứng minh Lean 4
├── scripts/                 # Công cụ kiểm thử, benchmark và nghiệm thu
├── packaging/               # Launcher và công cụ đóng gói Windows
├── docs/                    # Tài liệu kỹ thuật và bằng chứng nghiệm thu
├── .github/workflows/       # CI và workflow phát hành
└── README.md
```

## 4. Công nghệ sử dụng

- **Backend:** Python, FastAPI, Uvicorn, Pydantic.
- **Frontend:** React, TypeScript, Vite, KaTeX.
- **Formal Verification:** Lean 4.19.0, Mathlib.
- **PDF Export:** ReportLab.
- **Testing:** Pytest, Hypothesis, SymPy (đối chiếu kết quả), Ruff, mypy.
- **Version Control & CI:** Git, GitHub Actions.

## 5. Cài đặt và sử dụng

### 5.1. Bản phát hành Windows (khuyến nghị)

Yêu cầu Windows, Python 3.11+, Node.js 22.12+ (khuyến nghị), npm và Internet trong lần cài đặt đầu tiên.

1. Tải [RecurSolver_v1.0.0.zip](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/releases/download/v1.0.0/RecurSolver_v1.0.0.zip) và giải nén vào thư mục mới.
2. Chạy `INSTALL.bat`.
3. Chạy `START.bat` để mở ứng dụng tại `http://127.0.0.1:4173`.
4. Nếu cần kiểm chứng Lean, cài Elan, mở CMD mới và chạy `INSTALL_LEAN.bat`.

<sub><i>(Backend chạy tại cổng 8000; đóng cả hai cửa sổ server để thoát. Đây không phải gói standalone/offline. Lean 4 và Mathlib được thiết lập riêng.)</i></sub>

Kiểm tra tính toàn vẹn của ZIP bằng [file SHA-256](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/releases/download/v1.0.0/RecurSolver_v1.0.0.zip.sha256).

### 5.2. Chạy từ mã nguồn

Clone repository:

```bash
git clone https://github.com/vitquaybungbu/Nhom-23-RecurSolver.git
cd Nhom-23-RecurSolver
```

Khởi chạy backend trong CMD (Windows):

```bat
cd backend
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -e ".[dev]"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

<sub><i>(Trên macOS/Linux, thay lệnh kích hoạt bằng `source .venv/bin/activate`.)</i></sub>

Mở terminal khác tại thư mục gốc, khởi chạy frontend:

```bash
cd frontend
npm ci
npm run dev
```

- Giao diện phát triển: http://localhost:5173
- Tài liệu REST API: http://127.0.0.1:8000/docs

### 5.3. Thiết lập Lean 4 (tùy chọn)

Sau khi cài Elan, chạy từ thư mục gốc:

```bash
cd lean4
lake exe cache get
lake build
```

<sub><i>(Toolchain và Mathlib được cố định trong thư mục lean4. Nếu chưa thiết lập Lean, chức năng kiểm chứng hình thức có thể trả về trạng thái unavailable.)</i></sub>

## 6. Đóng góp

1. Tạo branch riêng từ `main`.
2. Triển khai, kiểm thử và commit thay đổi.
3. Tạo Pull Request để review và kiểm tra CI trước khi hợp nhất.

## 7. Giấy phép

Chưa công bố giấy phép riêng.

## 8. Trạng thái dự án

**v1.0.0 – Đã phát hành chính thức ngày 29/12/2026.** Các module M1–M10 đã được tích hợp và bộ công cụ đóng gói Windows đã được nghiệm thu.

| Hạng mục | Kết quả |
| --- | --- |
| Backend pytest | 925 passed, 30 skipped |
| Branch coverage M1–M7 | 89,77% (ngưỡng 85%) |
| Ruff / mypy | Passed |
| Frontend | 9/9 tests; build thành công |
| Lean 4 – M7 gate | 120/120 ca benchmark; exit 0 |
| Đóng gói Windows | Passed |
| CI trên MAIN và workflow phát hành | Passed |

- [CI nghiệm thu cuối](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/actions/runs/52535639873)
- [Workflow đóng gói và phát hành](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/actions/runs/52535639905)
- [Release Notes](packaging/RELEASE_NOTES.md)

<sub><i>(30 test Lean được skip trong job pytest thông thường; kiểm chứng thực tế được chạy riêng trong job Lean. RC.2 đã được người dùng xác nhận khởi chạy trên Windows, và v1.0.0 đã được kiểm thử lại trên Windows runner. N2 đầy đủ và N3 OEIS b-files chưa được nghiệm thu toàn bộ; kết quả CI không đồng nghĩa mọi tiêu chí học thuật đã hoàn tất.)</i></sub>

<br><br><br>

# English

**A web application for solving recurrence relations with step-by-step explanations.**

[Version v1.0.0](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/releases/tag/v1.0.0) · [Download for Windows](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/releases/download/v1.0.0/RecurSolver_v1.0.0.zip)

## 1. Introduction

RecurSolver is a web application for solving and analyzing recurrence relations, selecting suitable methods, and presenting mathematical solutions.

The project was developed by **Group 23 – Vietnam Japan University** as **Discrete Mathematics Project Assignment No. 11**.

## 2. Core Features

- **Input and classification:** Parse recurrence relations and initial conditions.
- **Recurrence solving:** Characteristic equations, generating functions, the Master Theorem, and Akra–Bazzi.
- **Sequence analysis:** Infer recurrences using Berlekamp–Massey.
- **Term computation:** Fast Fiduccia-based computation with modular arithmetic.
- **Verification:** Numerical checking and formal verification with Lean 4 within the supported scope.
- **Solution presentation and export:** Mathematical typesetting with KaTeX; Markdown, JSON, and PDF export.

## 3. Project Structure

```text
RecurSolver/
├── backend/
│   ├── app/                 # Core algorithms, services, and REST API
│   ├── tests/               # Backend tests
│   └── pyproject.toml       # Python configuration and dependencies
├── frontend/                # React UI and frontend tests
├── lean4/                   # Lean 4 definitions and proofs
├── scripts/                 # Test, benchmark, and validation tools
├── packaging/               # Windows launchers and packaging tools
├── docs/                    # Technical documentation and validation evidence
├── .github/workflows/       # CI and release workflows
└── README.md
```

## 4. Technologies

- **Backend:** Python, FastAPI, Uvicorn, Pydantic.
- **Frontend:** React, TypeScript, Vite, KaTeX.
- **Formal Verification:** Lean 4.19.0, Mathlib.
- **PDF Export:** ReportLab.
- **Testing:** Pytest, Hypothesis, SymPy (result comparison), Ruff, mypy.
- **Version Control & CI:** Git, GitHub Actions.

## 5. Installation and Usage

### 5.1. Windows Release (recommended)

Requires Windows, Python 3.11+, Node.js 22.12+ (recommended), npm, and an Internet connection during initial installation.

1. Download [RecurSolver_v1.0.0.zip](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/releases/download/v1.0.0/RecurSolver_v1.0.0.zip) and extract it into a new directory.
2. Run `INSTALL.bat`.
3. Run `START.bat` to open the application at `http://127.0.0.1:4173`.
4. For Lean verification, install Elan, open a new CMD window, and run `INSTALL_LEAN.bat`.

<sub><i>(The backend uses port 8000; close both server windows to stop the application. This is not a standalone/offline package. Lean 4 and Mathlib require separate setup.)</i></sub>

Verify ZIP integrity using the [SHA-256 file](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/releases/download/v1.0.0/RecurSolver_v1.0.0.zip.sha256).

### 5.2. Running from Source

Clone the repository:

```bash
git clone https://github.com/vitquaybungbu/Nhom-23-RecurSolver.git
cd Nhom-23-RecurSolver
```

Start the backend in CMD (Windows):

```bat
cd backend
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -e ".[dev]"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

<sub><i>(On macOS/Linux, use `source .venv/bin/activate` instead.)</i></sub>

Open another terminal in the repository root and start the frontend:

```bash
cd frontend
npm ci
npm run dev
```

- Development UI: http://localhost:5173
- REST API documentation: http://127.0.0.1:8000/docs

### 5.3. Lean 4 Setup (optional)

After installing Elan, run from the repository root:

```bash
cd lean4
lake exe cache get
lake build
```

<sub><i>(The Lean toolchain and Mathlib are pinned in lean4. Without Lean setup, formal verification may return an unavailable status.)</i></sub>

## 6. Contributing

1. Create a separate branch from `main`.
2. Implement, test, and commit changes.
3. Submit a Pull Request for review and CI checks before merging.

## 7. License

No separate license has been published.

## 8. Project Status

**v1.0.0 – Officially released on December 29, 2026.** Modules M1–M10 have been integrated and the Windows packaging workflow has been validated.

| Item | Result |
| --- | --- |
| Backend pytest | 925 passed, 30 skipped |
| M1–M7 branch coverage | 89.77% (85% threshold) |
| Ruff / mypy | Passed |
| Frontend | 9/9 tests; successful build |
| Lean 4 – M7 gate | 120/120 benchmark cases; exit 0 |
| Windows packaging | Passed |
| MAIN CI and release workflow | Passed |

- [Final validation CI](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/actions/runs/52535639873)
- [Packaging and release workflow](https://github.com/vitquaybungbu/Nhom-23-RecurSolver/actions/runs/52535639905)
- [Release Notes](packaging/RELEASE_NOTES.md)

<sub><i>(30 Lean tests are skipped in the regular pytest job; actual formal verification is run in a separate Lean job. RC.2 was confirmed to launch on a user's Windows machine, and v1.0.0 was retested on a Windows runner. Full N2 and N3 OEIS b-file validation remains incomplete; passing CI does not imply all academic requirements have been fulfilled.)</i></sub>
