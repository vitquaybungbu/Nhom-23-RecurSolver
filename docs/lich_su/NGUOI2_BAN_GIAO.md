# RecurSolver – Bàn giao của Người 2 (M4–M7), ngày 28/12/2026

Lịch sử chi tiết: `PROGRESS.md`. Quy ước chung: a_n = c_1·a_{n-1} + … + c_k·a_{n-k};
`coeffs=[c_1..c_k]`, `init=[a_0..a_{k-1}]`; dùng int/Fraction, không float.

## 1. Đã có

| Module | Nội dung | Hàm vào (`backend/app/core/`) |
|---|---|---|
| M4.4 | Định lý thợ | `solvers.solve_master(a, b, [(c,k,p)])` → `.to_dict()` theo SolutionResult |
| M4.5 | Akra–Bazzi | `solvers.solve_akra_bazzi([(a_i,b_i)], [(c,k,q)])` → `.to_dict()` |
| M5 | Berlekamp–Massey | `sequence.analyze_sequence(terms)` → `.to_dict()`, `.to_m6()` |
| M6 | Tính số hạng lớn | `fast_compute.nth_term_fiduccia(coeffs, init, n, mod)`; đối chứng `nth_term_matrix`, `first_terms` |
| M7 | Sinh chứng minh Lean | `verification.generate_lean(coeffs, init)` |
| M7 | Chạy Lean, nối M9 | `verification.LeanVerifier().verify(output)` |

## 2. Chưa có (đừng ghi là đã xong trong báo cáo)

- M4.1–M4.3, M4.7 (bộ giải tuyến tính) và M4.6 (hàm sinh): chờ Algebra Engine của Người 1.
  Vì vậy **chưa có** `solve(request) -> {method, steps}` thật cho M9; vẫn dùng bộ giải giả.
- `verification.closed_form()` chỉ là bản tạm (nghiệm nguyên), thay bằng kết quả M4.
- N3 (500 dãy OEIS) chưa làm. Mutation testing chưa làm.
- Lean: chưa nhận nghiệm hữu tỷ không nguyên của đa thức hệ số phân số, vô tỷ, phức,
  không thuần nhất, chia để trị; cấp > 6.
- `LeanVerifier` mới thử bằng lệnh giả, **chưa chạy với Lean cài trên máy**.

## 3. Kết quả kiểm thử

- Test của Người 2: 173/173 đạt (Python 3.13); độ phủ `app/core` 97% (dòng + nhánh).
- Lean (live.lean-lang.org, v4.38.0-rc2, người dùng chạy): 120 ca nghiệm đơn
  (`backend/benchmarks/lean_cases.lean`) và 6 ca nghiệm bội (`lean_proofs/nghiem_boi.lean`) đạt.
- M6: k=100, Fiduccia 0,055–0,086 s, nhanh hơn ma trận 60–90 lần
  (`backend/benchmarks/results_m6.csv`).

## 4. Các bước ghép

1. Chép 4 thư mục `backend/app/core/{fast_compute,sequence,solvers,verification}` vào dự án.
   Chép `backend/tests/test_*.py` và `backend/benchmarks/`. **Không ghi đè** `__init__.py`
   sẵn có. Chép `tests/conftest.py` nếu dự án chưa có.
2. Cài thêm `pip install -r requirements-nguoi2.txt` (cần cho test).
3. Lean: `app/api/verification.py`, `get_verifier()` trả `LeanVerifier()`.
   Máy chạy cần Lean 4 (`lean` trong PATH hoặc biến `RECURSOLVER_LEAN`).
4. M5: trong `app/services/sequence_service.py`, thay infer giả bằng
   `SequenceInferResult(**analyze_sequence(request.terms).to_dict())`;
   đổi `SequenceInputError` thành `SequenceError` của service.
5. M6: thay vòng lặp compute bằng `nth_term_fiduccia` (hiện service giới hạn n ≤ 10^6).
   Có modulo thì hệ số và điều kiện đầu phải là int.
6. M4.4/4.5: cần thêm nhánh trong API cho chia để trị. Ánh xạ `MasterNotApplicable` →
   `MASTER_NOT_APPLICABLE`, `AkraBazziNotApplicable` → `UNSUPPORTED_RECURRENCE`,
   `*InputError` → `INVALID_INPUT`. Người 1 (M2) cần trả a, b và các số hạng của f.

Đã thử ghép bước 1 và 3 với `recursolver 1.zip` (bản sao): API `/api/verification/lean`
trả `passed` với lệnh Lean giả; schema của M4.4, M4.5, M5 khớp.
Chạy chung toàn bộ test sau khi ghép: 304/304 đạt.

## 5. Cần thống nhất giữa ba người

- `verify()` trả `None` khi không kiểm chứng được (ngoài phạm vi, chưa có Lean, quá giờ).
  M9 hiện hiển thị `not_verified`, chưa có lý do.
- Điều kiện đầu dùng cho Lean lấy từ bước `initial_system` của bộ giải, chưa đối chiếu request.
- Bộ giải phải đưa hằng số của nghiệm bội theo thứ tự n^0, n^1, … trong `constants`.
- Phân công M4 tuyến tính: "Kế hoạch chính" giao Người 2, "Kế hoạch thực hiện" giao Người 1.
