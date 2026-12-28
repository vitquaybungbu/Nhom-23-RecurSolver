# RecurSolver FULL — tiến độ và bàn giao

**29/12/2026 | Nhóm 23 | Đề tài 11 — Toán rời rạc VJU**

**Trạng thái:** đã hợp nhất mã nguồn M1–M10, INT-01–10, M5-CP01–04 và M7-CP01–06. Đây là baseline mã nguồn tiếp theo, không phải bản release hoặc nghiệm thu học thuật. Dừng sau hợp nhất.

## 1. Baseline và phương pháp hợp nhất

- Baseline duy nhất: `RecurSolver.zip` người dùng gửi ở lượt này. Không tái dựng INT từ patch lịch sử. Đọc HANDOFF, bốn PROGRESS, PROGRESS/INT trong repo; đối chiếu nội dung ZIP theo đường dẫn và byte, rà soát diff và đường kết nối chính. Không thực hiện audit từng dòng của toàn bộ thuật toán.
- Snapshot thực tế **chưa có các file hoàn chỉnh M5**: 7 file khác và 10 file chưa có. Người dùng đã xác nhận nghiệm thu M5 local, nhưng snapshot không phản ánh các thay đổi overlay; vì vậy tích hợp overlay M5 cần thiết, không tuyên bố đồng nhất với máy local sau nghiệm thu nếu có sửa đổi chưa gửi.
- Thứ tự M5-CP04 → M7-CP02 → M7-CP04 → M7-CP06. Không áp dụng ZIP M7 lịch sử. Các file trùng dùng bản mới hơn: `request_verification.py`, `test_m7_request_bound.py` (CP04); `lean_runner.py` (CP06). Diff runner giữ tham số cwd từ CP02 và bổ sung phát hiện token cấm CP06. API giữ `Depends` và kiểm tra M8. M5 giữ logic compute, chỉ mở rộng infer. Giữ nguyên dispatcher, các file không liên quan, lockfile và cấu hình strict mypy/Ruff; không tắt gate.
- Chỉnh sửa nhỏ ngoài overlay: bỏ tiền tố f thừa ở 2 chuỗi Lean trong `request_proof.py` (không đổi nội dung sinh); bổ sung mục FULL vào API contract và PROGRESS. Không viết lại thuật toán. Lưu HANDOFF, tài liệu, log lịch sử và log mới.

| Overlay | File trong ZIP | Trùng byte với baseline | Khác baseline | Chưa có trong baseline |
|---|---:|---:|---:|---:|
| M5_CP04 | 17 | 0 | 7 | 10 |
| M7_CP02 | 12 | 0 | 3 | 9 |
| M7_CP04 | 6 | 0 | 0 | 6 |
| M7_CP06 | 10 | 0 | 6 | 4 |

## 2. Module M1–M10

| Module | Chức năng | Trạng thái mã nguồn / giới hạn |
|---|---|---|
| M1 | Parser và điều kiện đầu | Đã tích hợp; chuẩn hóa cú pháp, AST và cửa sổ đầu. |
| M2 | Classifier | Đã tích hợp; phân loại tuyến tính/chia để trị. |
| M3 | Algebra | Đã tích hợp; hữu tỷ chính xác, đa thức, thao tác đại số. |
| M4 | Solver | Đã tích hợp; đặc trưng, nghiệm bội, vô tỷ/phức bậc hai, đa trường căn, không thuần nhất/cộng hưởng, hàm sinh, Master/Akra–Bazzi. Chưa có nghiệm tường minh tổng quát cho nhân tử bất khả quy bậc ≥3. |
| M5 | Sequence analyzer | CP01–04 đã hợp nhất; nghiệm thu local theo người dùng; N3 còn thiếu bằng chứng OEIS. |
| M6 | Fast compute | Đã tích hợp; matrix, Fiduccia, modulo, đối chứng hữu hạn. |
| M7 | Formal verification | CP01–06 đã hợp nhất; chưa nghiệm thu Lean/N4. |
| M8 | Explanation | Đã tích hợp; bước giải, LaTeX, metadata miền, kiểm tra số học. |
| M9 | FastAPI | Đã tích hợp; solve/infer/compute/verification/export; JSON hiện tại giữ tương thích mở rộng của M5. |
| M10 | React/TypeScript | Đã tích hợp; nối M4/M5/M6, xuất lời giải; helper test 8/8. Build bản FULL chưa chạy. |

Kiến trúc chính thức: `backend/app/`, không dùng `backend/src/recursolver/`. Luồng RecurrenceRequest → DispatchSolver → M1/M2/M3/M4 → M8 → M9/M10. M5/M6 có endpoint riêng, UI chuyển dữ liệu hợp lệ; M7 gắn request gốc, kiểm tra raw output, không coi metadata tự khai là chứng minh.

## 3. INT-01–10

| INT | Nội dung đã triển khai |
|---|---|
| 01 | Hợp nhất cấu trúc, dependencies và test; bỏ scaffold trùng. |
| 02 | Nối DispatchSolver thật vào API. |
| 03 | Lời giải hữu tỷ, M8 và đối chiếu số học. |
| 04 | Nghiệm đại số bậc hai/đa trường căn. |
| 05 | Hàm sinh và metadata phân thức. |
| 06 | Master/Akra–Bazzi và điều kiện áp dụng. |
| 07 | Đồng bộ frontend, chuyển M5/M6. |
| 08 | Export JSON/Markdown/PDF, checker độc lập. |
| 09 | Hồi quy, smoke và cấu hình CI. |
| 10 | Công cụ nghiệm thu, coverage, Ruff/mypy và lockfile. |

Bằng chứng lịch sử: log INT-10 `docs/validation/INT-10/20261228T214826139022Z/summary.json` xác nhận các gate pytest coverage, core coverage, Ruff, mypy, HTTP smoke, frontend tests/build/lockfile đều passed trên máy thành viên. HANDOFF ghi 634 test và 91,80% branch coverage lõi trước đó; không áp các số này cho FULL. Không đồng nhất INT pass với M5/M7 pass. Chưa xác nhận CI remote, browser E2E, mutation.

## 4. M5 checkpoints

| CP | Nội dung |
|---|---|
| 01 | BM Fraction, dữ liệu ASCII, ngữ nghĩa cấp nhỏ nhất/duy nhất trên fit. |
| 02 | Tách training/holdout không refit, sai khác đầu tiên, UI chặn chuyển nếu sai. |
| 03 | Oracle Gauss–Jordan/rank độc lập; vét cạn tiền tố và ca suy biến, proof Hankel trong tài liệu. |
| 04 | Benchmark OEIS tái lập: seed 2305, mặc định 500 dãy, fit 16/holdout 8, cap 6; lưu SHA256 và số đo. |

Tất cả đã tích hợp. Người dùng xác nhận nghiệm thu M5 tại local, không có log M5 local mới trong đầu vào. Chưa có snapshot OEIS thực hay báo cáo 500 dãy; fixture và finite fit không chứng minh C-finite toàn dãy. Nguồn benchmark theo tài liệu CP04: https://oeis.org/stripped.gz, https://oeis.org/wiki/Download, https://oeis.org/LICENSE (CC BY-SA 4.0); chưa tải dữ liệu ở lượt này.

## 5. M7 checkpoints

| CP | Nội dung |
|---|---|
| 01 | Chứng chỉ gắn request chuẩn hóa, hữu tỷ/không thuần nhất/nghiệm bội/chỉ số dịch trong phạm vi. |
| 02 | Shared theorem window_unique/linear_unique; ví dụ và chứng chỉ closed_form. |
| 03 | Newton–Girard cho nhóm liên hợp bậc hai, diễn giải bằng tổng lũy thừa hữu tỷ. |
| 04 | Chứng chỉ hệ số hàm sinh; nếu có closed form, yêu cầu cả hai chứng chỉ. |
| 05 | Pin Lean/Mathlib v4.19.0; proof gate, CI và token audit. |
| 06 | Benchmark 120 ca M4 thật, 100 số hạng đối chứng M6 mỗi ca, seed 2026. |

Đã hợp nhất 6/6 checkpoint ở mức mã nguồn, không xác nhận bất kỳ chứng minh mới nào đã được Lean chấp nhận. Chứng chỉ hữu tỷ giới hạn 6 cấp, bậc 12, 40 term, chỉ số đầu ≤1000, hữu tỷ 128 bit; từ chối ngoại lệ miền/cấp hiệu dụng khác cấp nhập. Algebraic proof chưa hình thức hóa cầu nối đầy đủ sang số thực/phức; GF cần shared library, trạng thái tối đa 10 và mẫu số triệt tiêu forcing. Master/Akra–Bazzi không thuộc chứng chỉ này. Kiểm tra token cấm không thay thế audit tiên đề Lean.

## 6. Kiểm tra nhanh thực tế trên FULL

Môi trường Python 3.13.5, Node v22.16.0. Sau merge: 140 file Python parse AST thành công; 231 passed, 22 skipped trong 23,27 giây (16 file test tập trung); frontend helper 8/8. Sau sửa hai f-string thừa: chạy lại M7 request/extended, 47 passed, 22 skipped trong 5,42 giây. Không cộng hai lượt thành tổng độc lập. Nhóm 22 skip yêu cầu Lean thật. Benchmark test `test_lean_cases.py` đã sinh và đối chiếu hữu hạn 120 ca, không chạy Lean.

Lệnh từ backend (lượt 231 passed):
```sh
python -m pytest -q tests/test_m5_holdout.py tests/test_m5_reference.py tests/test_m5_benchmark.py tests/test_m7_request_bound.py tests/test_m7_extended.py tests/test_m7_gate.py tests/test_lean_api.py tests/test_lean_runner.py tests/test_lean_cases.py tests/test_verification_errors.py tests/test_int04_05.py tests/test_int06_07.py tests/test_int08_09.py tests/test_sequence_api.py tests/test_sequence_schemas.py tests/test_dispatch_solver.py
```
Frontend: `npm test`. Root: `python scripts/check_m7_lean.py --report ...` trả exit 2 vì thiếu lake, 0/120 accepted (chưa chạy compiler, không phải 120 thất bại). Log thật trong `docs/validation/FULL/`. Không chạy full pytest/coverage, Ruff/mypy do chưa có công cụ, production build do không cài frontend dependencies mới, remote CI, mutation, E2E; Hypothesis chưa cài. Không xóa các test yêu cầu dependency. Chưa sinh `lake-manifest.json` (không có trong baseline; cần Lake resolve). Giữ `frontend/package-lock.json` nguyên byte.

## 7. Tồn đọng và căn cứ học thuật

- Giáo trình Toán rời rạc VJU, TS. Phạm Văn Khánh: mục 2.3.3 (lũy thừa/modulo), 2.4 (ma trận), 2.5 (độ phức tạp), 2.6 (quy nạp), 2.7.3–2.7.5 (chia để trị, giải truy hồi, Lean), 3.5 (truy hồi/hàm sinh), Phụ lục B (Lean). Bộ đề bài tập lớn, Đề tài 11 RecurSolver, trang 27–29; yêu cầu chung M2/M3/M5/M6, R1–R9 (trang 4–6). Phần mục lục và quy định chung đã có trong nguồn dự án; nội dung chi tiết nguyên văn N1–N4 của Đề tài 11 chưa truy xuất được trong lượt này. Ngưỡng N3 500 dãy và N4 ≥100 chứng minh là theo HANDOFF/PROGRESS, chưa đối chiếu nguyên văn; không tự kết luận đạt.
- N3: chạy benchmark OEIS thật, nguồn/giấy phép/ngày tải và số liệu đúng phạm vi; N4: chuẩn bị Lean/Mathlib pin, commit manifest, chạy gate toàn bộ 120 ca và 22 ca real-Lean, không skip, không sorry; xác nhận tiêu chí chính thức. Yêu cầu chung M6 (định lý then chốt Lean), R3 (branch ≥85%, property-based tests và mutation), R8 (median/IQR, profiler, tối ưu trước/sau), R9 (CI thật, PR review) vẫn cần kiểm chứng trên bản hiện tại. Rà soát F/T/N toàn bộ và các giới hạn thuật toán, không gán đạt khi chưa có bằng chứng.
- Kỹ thuật: chạy lại strict mypy/Ruff trên code mới (không giảm gate), đầy đủ pytest, build `npm ci` + `npm run build`, HTTP smoke, browser E2E và remote CI. Kiểm tra tính tương thích môi trường Python 3.11 CI / 3.15 local; PDF export vẫn hiển thị mã LaTeX. Không tự chuyển sang nghiệm thu, đóng gói ứng dụng hoặc release.

## 8. Manifest và dọn repository

- 32 file thêm (chưa tính chính file tiến độ này), 17 file sửa; 917 file sinh tự động/backup loại khỏi ZIP gốc; 1 ZIP log trùng byte được bỏ vì đã có toàn bộ file giải nén.
- Dọn: `.coverage` (1), `.int10_mypy_backup` (33), `.int10_mypy_round2_backup` (6), `.int10_mypy_round3_backup` (1), `.ruff_remaining_backup` (12), `dist` (62), `node_modules` (797), `recursolver_backend.egg-info` (5). Không đưa cache mới phát sinh khi chạy test. Giữ mã, test, tài liệu, log có giá trị và lockfile; chỉ giữ `.env.example`, không có `.env` thực.
- ZIP đặt nội dung repo trực tiếp tại root để dễ dùng làm baseline, không bọc thêm thư mục RecurSolver. Giữ thư mục `.github`.

### Thêm
- `backend/app/core/sequence/reference.py`
- `backend/app/core/verification/algebraic_proof.py`
- `backend/app/core/verification/generating_proof.py`
- `backend/app/core/verification/request_proof.py`
- `backend/app/services/request_verification.py`
- `backend/tests/test_m5_benchmark.py`
- `backend/tests/test_m5_holdout.py`
- `backend/tests/test_m5_reference.py`
- `backend/tests/test_m7_extended.py`
- `backend/tests/test_m7_gate.py`
- `backend/tests/test_m7_request_bound.py`
- `docs/M5_CP01_CP02.md`
- `docs/M5_CP03_CP04.md`
- `docs/M7_CP01_CP02.md`
- `docs/M7_CP03_CP04.md`
- `docs/M7_CP05_CP06.md`
- `docs/lich_su/RecurSolver_HANDOFF_M5.md`
- `docs/validation/FULL/frontend_tests.log`
- `docs/validation/FULL/m7_gate.json`
- `docs/validation/FULL/pytest_m7_final.log`
- `docs/validation/FULL/pytest_target.log`
- `docs/validation/m5_regression.log`
- `docs/validation/m5_regression_available.log`
- `docs/validation/m5_target.log`
- `docs/validation/m7_cp02_target_final.log`
- `docs/validation/m7_cp06_sandbox.json`
- `docs/validation/m7_regression.log`
- `docs/validation/m7_regression_final.log`
- `lean4/Recursolver/LinearUniqueness.lean`
- `lean4/examples/M7LinearUniqueness.lean`
- `scripts/benchmark_m5_oeis.py`
- `scripts/check_m7_lean.py`
- `RecurSolver_FULL_PROGRESS.md`

### Sửa
- `.github/workflows/ci.yml`
- `PROGRESS.md`
- `backend/app/api/verification.py`
- `backend/app/core/sequence/analyzer.py`
- `backend/app/core/verification/lean_runner.py`
- `backend/app/schemas/sequence.py`
- `backend/app/services/sequence_service.py`
- `backend/benchmarks/gen_lean_cases.py`
- `backend/benchmarks/lean_cases.lean`
- `docs/API_SPECIFICATION.md`
- `frontend/src/SequenceAnalyzer.tsx`
- `frontend/src/integration.ts`
- `frontend/src/types/api.ts`
- `frontend/tests/integration.test.mjs`
- `lean4/Recursolver.lean`
- `lean4/lakefile.toml`
- `lean4/lean-toolchain`

### Loại bỏ ngoài cache/backup
- `docs/validation/INT-10/20261228T212646941081Z.zip` (bản ZIP trùng log đã giải nén)

## 9. GitHub commit

Summary: `chore(integration): merge M5 and M7 checkpoints`

Description: `Integrate M5 CP01–04 and M7 CP01–06, preserve INT-10 contracts, clean generated files, and record focused validation. Lean/N4 and full acceptance remain pending.`

Dừng ở baseline FULL; chưa tạo release, chưa tag v1.0.

## 10. SHA-256 đầu vào

- `RecurSolver.zip`: `06f441877e01302efdb04f7285e3726b9c75cfc880017a9c41defbd5ebd321bf`
- `RecurSolver_M5_CP04_overlay.zip`: `e9b76ba4c789660d9ac861cc575b13e0b7028b2c8a1ad50b488267bb205758fc`
- `RecurSolver_M7_CP02_overlay.zip`: `0572168256c70d95e0d3e60bac72c2b66aa97a8318fb88bfb168b0e1e551b4fc`
- `RecurSolver_M7_CP04_overlay.zip`: `e8466b2e076e06184b62bdaff6e95e9b8c23662d2b0bb8bc1348f95a8c0f28c2`
- `RecurSolver_M7_CP06_overlay.zip`: `ab88642e7bcb85ef8847fe72debdb7ded744070a64ba58efa67fce2f1d1d6323`
