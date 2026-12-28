# RecurSolver – Người 2 (M4–M7): tiến độ

Quy ước: a_n = c_1 a_{n-1} + ... + c_k a_{n-k}; coeffs=[c_1..c_k]; init=[a_0..a_{k-1}].

## Đã xong
- [x] M6.1 + M6.6 `fast_compute/sequential.py`: first_terms, nth_term_sequential (int/Fraction, mod tùy chọn)
- [x] M6.2 `fast_compute/matrix.py`: companion_matrix, mat_mul, mat_pow, nth_term_matrix
- [x] `fast_compute/validation.py`: validate_input, RecurrenceInputError
- [x] M6.3 + M6.4 `fast_compute/polymod.py`: poly_mul, poly_reduce, poly_mulmod
      (hệ số đa thức từ bậc thấp đến cao; poly_reduce luôn trả đúng k hệ số)
- [x] Vá validation: không modulo thì chỉ nhận int/Fraction (trước đó float lọt qua)
- [x] M6.5 `fast_compute/fiduccia.py`: x_pow_mod, nth_term_fiduccia
- [x] M6.7 `backend/benchmarks/bench_fast_compute.py`, số liệu ở `results_m6.csv`
      k=100: Fiduccia 0,055–0,086 s; ma trận 3,3–7,8 s; nhanh hơn 60–90 lần
      (Python 3.13, x86_64, q=10^9+7, seed 2026, trung vị 3 lần) -> đạt
- **M6 hoàn tất.**
- [x] M5.1 `sequence/validation.py`: parse_terms (int/Fraction/"p/q", cấm float, tối đa 5000)
- [x] M5.2-M5.4 `sequence/berlekamp_massey.py`: berlekamp_massey(terms) -> [c_1..c_L] (Fraction)
      L=0 -> [] (dãy toàn 0); duy nhất khi N >= 2L. Test: 71/71 qua.
- [x] M5.5 + M5.6 `sequence/analyzer.py`: analyze_sequence(terms) -> SequenceAnalysis
      (.to_dict() khớp SequenceInferResult; .to_m6() cho M6). Giới hạn L <= 100. Test: 84/84 qua.
      Dãy ngẫu nhiên: 200 số hạng 0,3 s; 5000 số hạng bị từ chối sau 0,3 s (L > 100).
- **M5 hoàn tất.** Sau đó: M4.4.
- [x] M4.4 `core/solvers/master.py`: solve_master(a, b, [(c, k, p), ...]) -> MasterResult
      f(n) = tổng c*n^k*log(n)^p; so sánh k với log_b(a) chính xác (b^u so với a^v).
      `.to_dict()` khớp SolutionResult. Test: 115/115 qua.
      Không áp dụng -> MasterNotApplicable(reason, message), code MASTER_NOT_APPLICABLE.
      Chưa nhận: f có 2^n, n!, hoặc bậc k vô tỷ. Khe hở n log n (Ví dụ giáo trình) chờ M4.5.
- [x] M4.5 Akra–Bazzi (2 phần). Test: 153/153 qua.
  - `core/solvers/akra_exponent.py`: find_exponent([(a_i, b_i)]), compare_with_p(k, terms).
  - `core/solvers/akra_bazzi.py`: solve_akra_bazzi([(a_i, b_i)], [(c, k, q)]) -> AkraBazziResult;
        `.to_dict()` khớp SolutionResult. Lỗi: AkraBazziNotApplicable (UNSUPPORTED_RECURRENCE),
        AkraBazziInputError (INVALID_INPUT). h_i chỉ được giả thiết, không nhập.
  - Ghép: Người 3 cần nhánh /akra-bazzi; Người 1 cần trả về (a_i, b_i) và (c, k, q).
- Ghép M4.4 với Người 3: POST /solve và explanation.py hiện chỉ xử lý truy hồi tuyến tính;
      cần nhánh riêng nhận thẳng `solve_master(...).to_dict()` (đã có đủ bước giải tiếng Việt),
      và ánh xạ MasterNotApplicable -> ErrorCode.MASTER_NOT_APPLICABLE (details["reason"]).
      Cần Người 1 (M2) trả về a, b và các số hạng (c, k, p).
- Ghép với Người 3 (trong services/sequence_service.py, thay infer giả):
      `SequenceInferResult(**analyze_sequence(request.terms).to_dict())`,
      đổi SequenceInputError thành SequenceError(ErrorCode.UNSUPPORTED_RECURRENCE, ...).
- Chưa làm: N3 (500 dãy OEIS), công thức tường minh (chờ M4).
- Gói bàn giao của Người 2: `recursolver_02.zip` (đã gồm M7 phần 1, 2)
- Test: xem `backend/tests/` (cần pytest, hypothesis, sympy; chạy `python -m pytest` trong `backend/`)

## M7 (đang làm)
- [x] Phần 1: `core/verification/lean_generator.py`: generate_lean(coeffs, init, form=None, namespace) -> str;
      closed_form() tạm thay M4 (cấp <= 6, c_i và a_i nguyên, k nghiệm nguyên phân biệt).
      ĐÃ BIÊN DỊCH ĐẠT: Mau_M7_kiemtra.lean (5 ca) trên live.lean-lang.org, v4.38.0-rc2.
- [x] Phần 2: `core/verification/lean_runner.py`: LeanVerifier().verify(output) ->
      {compiled, has_sorry} hoặc None (ngoài phạm vi / chưa cài Lean / quá 60 s).
      Lean chứng minh công thức của bộ giải (final_formula). Test: 167/167 qua (dùng lệnh giả).
      CHƯA chạy với Lean cài trên máy: cần `lean` trong PATH hoặc biến RECURSOLVER_LEAN.
      Ghép (Người 3): trong app/api/verification.py, get_verifier() trả LeanVerifier().
      Đã thử với check() của recursolver 1.zip (bộ giải giả): passed / failed / not_verified đúng.
      Lưu ý: điều kiện đầu lấy từ initial_system của bộ giải, chưa đối chiếu với request.
- [x] Phần 3a: `benchmarks/gen_lean_cases.py` -> `lean_cases.lean` (120 ca, seed 2026, cấp 1-6,
      mỗi ca đối chiếu 100 số hạng với M6). Test Python 169/169.
      Khuôn hiện tại: sat_scale, sat_add, sat_geo (mỗi nghiệm một bổ đề), uniq; không dùng omega
      (các khuôn cũ dùng omega bị hết maxHeartbeats ở cấp 4, 6).
      Mau_M7_6loi.lean (ca 102, 118-120, cấp 1, dãy 0): SẠCH LỖI trên live.lean-lang.org v4.38.0-rc2.
      Bộ 120 ca: người dùng xác nhận biên dịch ĐẠT (28/12) -> N4 đạt.
- [x] Phần 3b-1: nghiệm bội phía Python: root_multiplicities(), closed_form() trả thêm powers;
      đối chiếu M6 300 ca. generate_lean còn từ chối nghiệm bội.
- [x] Phần 3b-2: nghiệm bội: mỗi nghiệm một bổ đề (đa thức theo n)*r^n, chứng minh bằng grind;
      lean_source() nhận power > 0. 120 ca nghiệm đơn không đổi. Test 173/173.
      6 ca bội (lean_proofs/nghiem_boi.lean) biên dịch ĐẠT.
- Gói bàn giao tổng hợp: xem NGUOI2_BAN_GIAO.md.

## Kế tiếp (theo thứ tự đề xuất)
1. M7    thử biên dịch nghiệm bội
2. M4 tuyến tính + hàm sinh (chờ Algebra Engine của Người 1)

## Lưu ý
- Chưa nhận được mã `recursolver/` cũ; thư mục này được dựng lại từ đầu.
- Báo Người 1: nhóm theo "Kế hoạch chính" (Người 2 giữ trọn M4).
