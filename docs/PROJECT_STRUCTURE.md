# Cấu trúc dự án — INT-01

```text
backend/
  app/
    main.py              # FastAPI entrypoint
    core/
      parser/            # M1
      classifier/        # M2
      algebra/           # M3 + căn thức M4
      solvers/           # M4
      sequence/          # M5
      fast_compute/      # M6
      verification/      # M7
      explanation/       # M8
    api/                 # M9 routes
    schemas/             # M9 models
    services/            # M8/M9 adapters (MockSolver hiện tại)
  tests/
  benchmarks/
  pyproject.toml
  requirements.txt
frontend/
  src/
    services/api.ts      # API client chính
    types/api.ts         # TypeScript contract
    App.tsx              # M10
lean4/                   # Lean project
lean_proofs/             # Chứng minh hiện có
docs/                    # Hợp đồng, lịch sử, nhật ký
.github/workflows/       # CI
```

Các module lõi dùng package `app.core`. Chỉ API/services phụ trách kết nối với giao diện. INT-01 mới thống nhất cấu trúc; DispatchSolver và chuyển đổi schema thực hiện từ INT-02. `docs/lich_su/` và `docs/step0/` là tài liệu lịch sử, không phải hướng dẫn vận hành hiện tại.
