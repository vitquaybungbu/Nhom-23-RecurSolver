# RecurSolver (English below)

**Ứng dụng giải công thức truy hồi và trình bày lời giải từng bước.**

## 1. Giới thiệu

RecurSolver là ứng dụng web hỗ trợ giải và phân tích các công thức truy hồi. Ứng dụng hướng đến việc nhận dạng dạng truy hồi, lựa chọn phương pháp giải phù hợp và trình bày quá trình giải một cách rõ ràng, dễ theo dõi.

Dự án được thực hiện trong khuôn khổ **Bài tập dự án số 11 – Toán rời rạc**.

## 2. Chức năng chính

- **Nhập và nhận dạng:** Tiếp nhận công thức truy hồi, điều kiện đầu và phân loại dạng truy hồi.
- **Giải công thức truy hồi:** Hỗ trợ các phương pháp như phương trình đặc trưng, hàm sinh, định lý thợ (Master Theorem) và Akra–Bazzi.
- **Phân tích dãy số:** Nhận dạng quy luật và tìm công thức truy hồi từ các số hạng đầu vào.
- **Tính toán số hạng:** Tính số hạng thứ n, hỗ trợ tính toán modulo và các phương pháp tối ưu cho chỉ số lớn.
- **Trình bày lời giải:** Hiển thị các bước biến đổi, công thức và kết quả dưới dạng toán học.
- **Kiểm chứng:** Hỗ trợ kiểm tra kết quả và định hướng tích hợp chứng minh hình thức bằng Lean 4.

<sub><i>(Các chức năng trên là mục tiêu phát triển của dự án; mức độ hoàn thiện sẽ được cập nhật trong quá trình triển khai.)</i></sub>

## 3. Cấu trúc thư mục

```text
RecurSolver/
├── backend/                  # Mã nguồn xử lý phía máy chủ
│   ├── app/                 # Các module xử lý chính
│   ├── tests/                # Kiểm thử Backend
│   └── pyproject.toml        # Cấu hình và dependencies Python
├── frontend/                 # Giao diện người dùng
├── lean4/                    # Các định nghĩa và chứng minh Lean 4
├── docs/                     # Tài liệu dự án
├── .github/workflows/        # Quy trình CI
├── .gitignore                # Các tệp và thư mục không đưa lên Git
└── README.md                 # Tài liệu giới thiệu dự án
```

<sub><i>(Đây là cấu trúc đã hợp nhất tại INT-01. Các thư mục như datasets/ và scripts/ có thể được bổ sung khi cần trong quá trình phát triển.)</i></sub>

## 4. Công nghệ sử dụng

- **Backend:** Python, FastAPI.
- **Frontend:** React, TypeScript, Vite.
- **Math Rendering:** KaTeX hoặc MathJax.
- **Symbolic Computation:** SymPy (công cụ đối chiếu kết quả, không thay thế lõi đại số tự cài đặt).
- **Formal Verification:** Lean 4, Mathlib.
- **Testing:** Pytest, Hypothesis.
- **Version Control:** Git, GitHub.

<sub><i>(Công nghệ sử dụng chính thức và phiên bản cụ thể sẽ được cập nhật khi thống nhất môi trường phát triển.)</i></sub>

## 5. Cài đặt và sử dụng

### 5.1. Yêu cầu hệ thống

- Python 3.11+.
- Node.js 20.19+ (nhánh 20) hoặc 22.12+ và npm.
- Elan, Lean 4 và Lake.
- Git.

### 5.2. Cài đặt và khởi chạy Backend

Mở terminal tại thư mục dự án:

```bash
cd backend
python -m venv .venv
```

Kích hoạt môi trường ảo:

```bash
# Windows
.\.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Cài đặt dependencies và chạy API:

```bash
python -m pip install -e ".[dev]"
python -m uvicorn app.main:app --reload
```

Backend mặc định chạy tại `http://localhost:8000`. Tài liệu API có thể truy cập tại `http://localhost:8000/docs`.

### 5.3. Cài đặt và khởi chạy Frontend

Mở terminal khác tại thư mục dự án:

```bash
cd frontend
npm install
npm run dev
```

Frontend mặc định chạy tại `http://localhost:5173`.

### 5.4. Kiểm tra Lean 4

```bash
cd lean4
lake exe cache get
lake build
```

<sub><i>(Lean chưa được nghiệm thu tại INT-01. Yêu cầu phiên bản và hướng dẫn chi tiết sẽ được cập nhật khi môi trường dự án được chốt.)</i></sub>

## 6. Đóng góp

Mọi đóng góp nhằm cải thiện mã nguồn, sửa lỗi và phát triển chức năng đều được hoan nghênh.

1. Tạo branch mới cho phần việc cần thực hiện.
2. Triển khai và kiểm thử thay đổi trên branch đó.
3. Commit các thay đổi với nội dung mô tả rõ ràng.
4. Tạo Pull Request để các thành viên kiểm tra trước khi hợp nhất vào nhánh chính.

<sub><i>(Quy ước đặt tên branch, commit và quy trình review chi tiết sẽ được thống nhất trong quá trình làm việc nhóm.)</i></sub>

## 7. Giấy phép

Đang cập nhật.

## 8. Trạng thái dự án

**INT-10 – Đã ghi nhận nghiệm thu pytest và Ruff trên máy thành viên; đang hoàn tất các gate tích hợp.**

API solve/export dùng DispatchSolver, hỗ trợ nghiệm hữu tỷ/vô tỷ/phức và hàm sinh trong phạm vi M4. Master/Akra–Bazzi đã nối; M5/M6 có API riêng và liên kết giao diện. Export Markdown/JSON/PDF; JSON dùng được với `backend/check_solver.py`. PDF dùng font Unicode TTF có sẵn (hoặc `RECURSOLVER_PDF_FONT`); công thức trong PDF là mã LaTeX. Máy thành viên: 634 test đạt, Ruff không lỗi. Frontend build, mypy, coverage toàn lõi, Lean và CI chưa nghiệm thu. Chạy từ root: `python scripts/validate_integration.py --install-frontend`. Xem `PROGRESS.md` và `docs/INT-10.md`.

Các chức năng, tài liệu và thành phần của dự án sẽ được cập nhật trong quá trình thực hiện.


<br><br><br>

# English

**A web application for solving recurrence relations with step-by-step explanations.**

## 1. Introduction

RecurSolver is a web application designed to solve and analyze recurrence relations. It aims to classify recurrence types, select suitable solving methods, and present clear, step-by-step solutions.

The project is developed as **Discrete Mathematics Project Assignment No. 11**.

## 2. Core Features

- **Input and Classification:** Accept recurrence relations and initial conditions, then identify their types.
- **Recurrence Solving:** Support characteristic equations, generating functions, the Master Theorem, and the Akra–Bazzi method.
- **Sequence Analysis:** Identify patterns and infer recurrence relations from input terms.
- **Term Computation:** Calculate the nth term, support modular arithmetic, and optimize computations for large indices.
- **Solution Presentation:** Display mathematical expressions, derivations, and results step by step.
- **Verification:** Support result checking and planned integration of formal proofs with Lean 4.

<sub><i>(These features represent the project's development goals. Their implementation status will be updated throughout development.)</i></sub>

## 3. Project Structure

```text
RecurSolver/
├── backend/                  # Server-side application
│   ├── app/                 # Core application modules
│   ├── tests/                # Backend tests
│   └── pyproject.toml        # Python configuration and dependencies
├── frontend/                 # User interface
├── lean4/                    # Lean 4 definitions and proofs
├── docs/                     # Project documentation
├── .github/workflows/        # CI workflows
├── .gitignore                # Files and directories excluded from Git
└── README.md                 # Project documentation
```

<sub><i>(This is the unified INT-01 structure. Directories such as datasets/ and scripts/ may be added as development progresses.)</i></sub>

## 4. Technologies

- **Backend:** Python, FastAPI.
- **Frontend:** React, TypeScript, Vite.
- **Math Rendering:** KaTeX or MathJax.
- **Symbolic Computation:** SymPy (for result comparison; it does not replace the self-implemented algebra core).
- **Formal Verification:** Lean 4, Mathlib.
- **Testing:** Pytest, Hypothesis.
- **Version Control:** Git, GitHub.

<sub><i>(The final technology stack and specific versions will be updated after the development environment is agreed upon.)</i></sub>

## 5. Installation and Usage

### 5.1. Requirements

- Python 3.11+.
- Node.js 20.19+ (20.x) or 22.12+ and npm.
- Elan, Lean 4, and Lake.
- Git.

### 5.2. Installing and Running the Backend

Open a terminal in the project directory:

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows
.\.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install dependencies and start the API:

```bash
python -m pip install -e ".[dev]"
python -m uvicorn app.main:app --reload
```

The Backend runs at `http://localhost:8000` by default. API documentation is available at `http://localhost:8000/docs`.

### 5.3. Installing and Running the Frontend

Open another terminal in the project directory:

```bash
cd frontend
npm install
npm run dev
```

The Frontend runs at `http://localhost:5173` by default.

### 5.4. Checking Lean 4

```bash
cd lean4
lake exe cache get
lake build
```

<sub><i>(Lean verification is not yet accepted at INT-01; toolchain pinning and formal verification are deferred.)</i></sub>

## 6. Contributing

Contributions to improve the source code, fix bugs, and develop new features are welcome.

1. Create a branch for the task.
2. Implement and test your changes on that branch.
3. Commit your changes with a clear message.
4. Submit a Pull Request for review before merging into the main branch.

<sub><i>(Branch naming, commit conventions, and detailed review procedures will be agreed upon during development.)</i></sub>

## 7. License

To be updated.

## 8. Project Status

**INT-10 – Full pytest and Ruff confirmed on a member machine; integration gates pending.**

Solve/export use DispatchSolver for rational and quadratic algebraic solutions and generating functions within M4 limits. Master/Akra–Bazzi are connected; M5/M6 retain API routes and UI transfers. Markdown/JSON/PDF exports are available; JSON can be checked by `backend/check_solver.py`. PDF uses an installed Unicode TTF font (or `RECURSOLVER_PDF_FONT`) and displays literal LaTeX. A member machine reported 634 passing tests and no Ruff issues. Frontend build, mypy, full core coverage, Lean and CI remain unverified. From the root, run `python scripts/validate_integration.py --install-frontend`. See `PROGRESS.md` and `docs/INT-10.md`.

Features, documentation, and project components will be updated throughout development.
