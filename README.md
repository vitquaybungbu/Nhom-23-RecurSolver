# RecurSolver (English below)

**Ứng dụng giải công thức truy hồi và trình bày lời giải từng bước.**

## 1. Giới thiệu

RecurSolver là ứng dụng web hỗ trợ giải và phân tích các công thức truy hồi. Ứng dụng hướng đến việc nhận dạng dạng truy hồi, lựa chọn phương pháp giải phù hợp và trình bày quá trình giải một cách rõ ràng, dễ theo dõi.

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
├── backend/              # Mã nguồn xử lý phía máy chủ
├── frontend/             # Giao diện người dùng
├── lean/                 # Các định nghĩa và chứng minh Lean 4
├── tests/                # Kiểm thử
├── docs/                 # Tài liệu dự án
├── datasets/             # Dữ liệu và bộ kiểm thử
├── scripts/              # Các tập lệnh hỗ trợ
├── .github/              # Cấu hình GitHub và CI/CD
├── README.md             # Tài liệu giới thiệu dự án
├── requirements.txt      # Các thư viện Python
└── pyproject.toml        # Cấu hình dự án Python
```

<sub><i>(Cấu trúc thư mục có thể được điều chỉnh khi các thành phần được triển khai.)</i></sub>


## 4. Công nghệ sử dụng

- **Backend:** Python, FastAPI.
- **Frontend:** React, TypeScript.
- **Math Rendering:** KaTeX hoặc MathJax.
- **Symbolic Computation:** SymPy (công cụ đối chiếu kết quả).
- **Formal Verification:** Lean 4, Mathlib.
- **Testing:** Pytest, Hypothesis.
- **Version Control:** Git, GitHub.

<sub><i>(Công nghệ sử dụng chính thức: Đang cập nhật.)</i></sub>


## 5. Cài đặt và sử dụng

### 5.1. Yêu cầu hệ thống

- Python: Đang cập nhật.
- Node.js: Đang cập nhật.
- Lean 4: Đang cập nhật.
- Git: Đang cập nhật.

### 5.2. Cài đặt

Đang cập nhật.

### 5.3. Khởi chạy ứng dụng

Đang cập nhật.


## 6. Giấy phép

Đang cập nhật.


## 7. Trạng thái dự án

**Đang phát triển.**

Các chức năng, tài liệu và thành phần của dự án sẽ được cập nhật trong quá trình thực hiện.


<br><br><br>

# English

**A web application for solving recurrence relations with step-by-step explanations.**

## 1. Introduction

RecurSolver is a web application designed to solve and analyze recurrence relations. It aims to classify recurrence types, select suitable solving methods, and present clear, step-by-step solutions.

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
├── backend/              # Server-side application
├── frontend/             # User interface
├── lean/                 # Lean 4 definitions and proofs
├── tests/                # Test suites
├── docs/                 # Project documentation
├── datasets/             # Datasets and test cases
├── scripts/              # Utility scripts
├── .github/              # GitHub and CI/CD configuration
├── README.md             # Project documentation
├── requirements.txt      # Python dependencies
└── pyproject.toml        # Python project configuration
```

<sub><i>(The directory structure may change as the project evolves.)</i></sub>


## 4. Technologies

- **Backend:** Python, FastAPI.
- **Frontend:** React, TypeScript.
- **Math Rendering:** KaTeX or MathJax.
- **Symbolic Computation:** SymPy (reference and verification tool).
- **Formal Verification:** Lean 4, Mathlib.
- **Testing:** Pytest, Hypothesis.
- **Version Control:** Git, GitHub.

<sub><i>(Official technology stack: To be updated.)</i></sub>


## 5. Installation and Usage

### 5.1. Requirements

- Python: To be updated.
- Node.js: To be updated.
- Lean 4: To be updated.
- Git: To be updated.

### 5.2. Installation

To be updated.

### 5.3. Running the Application

To be updated.


## 6. License

To be updated.


## 7. Project Status

**Under Development.**

Features, documentation, and project components will be updated throughout development.
