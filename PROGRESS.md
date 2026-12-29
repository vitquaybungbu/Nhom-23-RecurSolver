# RecurSolver — Tiến độ tích hợp M1–M10

## INT-01 — Hoàn thành thay đổi cấu trúc; kiểm thử đầy đủ còn chờ môi trường

- Hai nguồn: `recursolver_M1_M7.zip` (lõi chuẩn) và `recursolver_03_M10_merged.zip` (M8–M10).
- Hợp nhất cây thư mục; giữ nguyên từng byte toàn bộ mã nguồn Python trong `backend/app/` từ hai nguồn, kể cả M5/M7. Không thêm sáu patch M7 mở rộng.
- Bỏ 13 file scaffold `backend/src/recursolver/`, chuyển health test sang `app.main`; bỏ client cũ `frontend/src/lib/api.ts` không có call site, cập nhật `.env.example` theo Vite proxy.
- Hợp nhất dependency, pyproject, gitignore, README, CI và tài liệu cấu trúc. Giữ toàn bộ 43 file test (chỉ thay import health test; dùng conftest và test lõi từ M1–M7 khi trùng).
- Python 3.13.5: 276 test đạt, 0 thất bại trong tập có thể chạy. Full suite dừng khi collection vì 12 file cần Hypothesis chưa cài. Không thay test để bỏ qua kiểm thử trong repo.
- 115 file Python qua AST parse. Health HTTP 200; solve mẫu HTTP 200 với `X-Mock: true`; M4 và M5/M6 cho Fibonacci a(20)=6765. Package discovery tìm được 13 package app.
- Không tải được npm dependencies/lockfile (DNS), Hypothesis (không có bản phân phối truy cập được); chưa build frontend, chưa chạy Ruff/mypy, Lean hoặc GitHub Actions. CI vẫn dùng npm install cho đến khi tạo lockfile; chưa xác nhận coverage/mutation.

## INT-02/03 — Kết nối solver thật và lời giải hữu tỷ

- DispatchSolver là mặc định của solve/export/Lean; MockSolver giữ làm fixture test.
- Adapter M1/M2/M4 chuyển đầu vào JSON sang bài toán chuẩn, chọn đúng phương pháp tuyến tính, trả các bước M8 chính xác dưới dạng chuỗi hữu tỷ. Lấy nghiệm riêng từ lời giải tự do M4, không viết thuật toán giải mới.
- M8/M9 giữ tên dãy, biến, chỉ số đầu, phạm vi công thức và số hạng ngoại lệ; đối chiếu 100 số hạng từ M4, không đồng nhất với chứng minh Lean.
- API trả 422 cho lỗi parser/phương pháp ngoài phạm vi. API Lean cũ bị chặn khi cửa sổ đầu dịch hoặc có ngoại lệ; generator/runner M7 giữ nguyên.
- Chi tiết, kiểm thử và phạm vi: `docs/INT-02-03.md`.

## INT-04/05 — Nghiệm đại số bậc hai và hàm sinh

- DispatchSolver chuyển nghiệm vô tỷ/phức, nhiều trường căn, nghiệm bội và nghiệm riêng từ M4 sang M8 bằng dữ liệu chính xác (chuỗi hữu tỷ hoặc object a,b,d). Không dùng float.
- Phương pháp GENERATING_FUNCTION gọi M4 thật, trả phân thức, phân thức đơn giản nếu có và công thức tường minh nếu đã đối chiếu; nếu chưa có thì trả phép trích hệ số và metadata closed_form=false. Giữ chỉ số dịch và ngoại lệ.
- API solve/export dùng cùng lời giải M8; Lean cũ trả unavailable cho nghiệm đại số hoặc hàm sinh. Không thay đổi generator/runner M7.
- 30 test mới, thay thế hai kỳ vọng 422 cũ bằng test chức năng; hồi quy 322/322 test khả dụng, full suite bị chặn ở 12 file do thiếu Hypothesis. Chi tiết: `docs/INT-04-05.md`.

## INT-06/07 — Master/Akra–Bazzi và đồng bộ frontend
- [x] Nối M4.4/M4.5 qua adapter chuẩn hóa chi phí hữu tỷ; AUTO xử lý khe hở logarit. Giả thiết định lý tách khỏi numeric/Lean. Solve/export hoạt động, giữ schema public.
- [x] Frontend hỗ trợ biến/chỉ số đầu, hiển thị điều kiện và trạng thái, liên kết M5 với M4/M6. Thuật toán lõi không thay đổi.
- Hồi quy 348/348 test backend khả dụng, 27 test mới, 5/5 test helper frontend. Full suite thiếu Hypothesis; npm EAI_AGAIN, build chưa đạt do thiếu dependencies. Xem `docs/INT-06-07.md`.

## INT-08/09 — Export và kiểm thử tích hợp
- [x] PDF export và JSON có request/output; CLI check_solver đối chiếu độc lập với AST đề bài gốc, 100 số hạng sau cửa sổ đầu, gồm nghiệm đại số, không thuần nhất và hàm sinh. Master/Akra–Bazzi chỉ kiểm tra cấu trúc, exit 2.
- 32 test mới; 380/380 test backend khả dụng, 7/7 Node tests, 11 lượt HTTP smoke qua Uvicorn đúng kỳ vọng; 125 Python file parse đạt, 13 TS/TSX parse đạt; 44 file core M1–M7/Lean giữ nguyên. Coverage cục bộ export/checker 93% kết hợp, không phải coverage lõi.
- INT-09 đã cấu hình CI và thực hiện các kiểm tra khả dụng. Full suite thiếu Hypothesis (12 file), coverage toàn tập bị timeout, npm DNS lỗi; chưa có lockfile, production build, Ruff/mypy, CI thực tế, Lean, mutation hoặc browser E2E. Xem `docs/INT-08-09.md`.

## Tình trạng module

| Module | Trạng thái |
|---|---|
| M1–M3 | Đã nối M1/M2/M3 qua adapter tuyến tính. |
| M4 | CP01–CP10 trong phạm vi lõi; đã nối nghiệm hữu tỷ/vô tỷ/phức và hàm sinh với M8/M9. |
| M5 | Giữ nguyên thuật toán và API; hoàn thiện sau tích hợp. |
| M6 | Giữ nguyên thuật toán và API. |
| M7 | Giữ generator/runner và Lean project cũ; chưa nghiệm thu Lean/N4; hoàn thiện sau tích hợp. |
| M8 | Đã nối lời giải hữu tỷ/đại số, hàm sinh, chỉ số dịch và ngoại lệ. |
| M9 | API chính `app.main`, DispatchSolver thật cho tuyến tính, hàm sinh và Master/Akra–Bazzi. |
| M10 | Giao diện đã nối M4/M5/M6, export PDF và 7 Node test đạt; production build chưa xác nhận. |

## Checkpoint tiếp theo

- [x] INT-01: hợp nhất cấu trúc và cấu hình (full test/build chưa xác minh).
- [x] INT-02: DispatchSolver, nối M1/M2/M4 với API.
- [x] INT-03: nghiệm hữu tỷ, giải thích, kiểm tra số học.
- [x] INT-04: nghiệm vô tỷ/phức và đa trường căn.
- [x] INT-05: hàm sinh.
- [x] INT-06: Master/Akra–Bazzi.
- [x] INT-07: đồng bộ frontend (triển khai; build/UI nghiệm thu tại INT-09).
- [x] INT-08: export và check_solver.
- [x] INT-09: full pytest 634 passed và Ruff đạt trên máy thành viên (ảnh 29/12/2026); các gate coverage/typecheck/build/CI chuyển sang INT-10.
- [ ] INT-10: đã rà soát, cập nhật hồ sơ và công cụ nghiệm thu; còn chờ coverage, mypy, build, lockfile, browser và CI.

Sau khi các gate tích hợp được xác nhận, chuyển sang M5/M7. Chưa tự chuyển checkpoint.

Xem `docs/INT-01.md` và `docs/lich_su/INT01_sources/` để đối chiếu. Các số 391/602/617/311 test trong tài liệu cũ là lịch sử, không phải kết quả INT-01.

## INT-10 — cập nhật 29/12/2026

- Máy thành viên: Ruff `All checks passed!`; pytest `634 passed, 1 warning in 70.85s` (bằng chứng ảnh terminal; chưa nhận snapshot sau auto-fix).
- Sandbox: tái dựng INT-09 với các bản vá có sẵn, không có 177 sửa tự động từ máy thành viên; 380 test khả dụng đạt, 7 Node test đạt, 11 HTTP smoke đạt. Không đồng nhất hai snapshot.
- Bổ sung `scripts/validate_integration.py` và `scripts/check_core_coverage.py`, CI kiểm tra branch coverage riêng M1–M7 >=85%; không giảm quy tắc lint hoặc ngưỡng nghiệm thu.
- Chưa có frontend build/lockfile, mypy, full coverage, browser E2E hoặc GitHub Actions xanh; Lean/N4, mutation và M5 hoàn thiện còn lại. Xem `docs/INT-10.md`.

## FULL — hợp nhất M5 và M7 (29/12/2026)

Đã hợp nhất các overlay M5-CP04, M7-CP02, M7-CP04, M7-CP06 vào snapshot `RecurSolver.zip`. M5 CP01–04 và M7 CP01–06 đã có mã nguồn trong cùng repository. Xem `RecurSolver_FULL_PROGRESS.md` tại root để biết trạng thái hiện hành, manifest, bằng chứng kiểm tra nhanh và các giới hạn. Các số liệu INT ở trên là lịch sử. Chưa nghiệm thu N3/N4 hoặc phát hành v1.0.

## Acceptance round 01 (29/12/2026)

Baseline FULL, partial acceptance: M5 targeted mutation 8/8; M6 symmetric square optimization and profiling; available regression 472 passed/22 skipped before optimization; 34 focused tests passed after. Full coverage, Ruff/mypy, OEIS, Lean/N4, production build, browser and remote CI not yet accepted. See `RecurSolver_ACCEPTANCE_PROGRESS.md` and `docs/validation/ACCEPTANCE/`.
