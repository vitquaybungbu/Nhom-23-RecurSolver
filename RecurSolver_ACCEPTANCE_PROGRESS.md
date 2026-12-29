# RecurSolver — Acceptance round 01

29/12/2026 | Nhóm 23 | Baseline: RecurSolver_FULL.zip. Trạng thái: ACCEPTANCE_PARTIAL — chưa release.

## 1. Phạm vi và kết quả thực tế

M1–M10, INT-01–10, M5 CP01–04, M7 CP01–06 đã tích hợp ở baseline. Giữ `backend/app/`, API contract, cấu hình mypy strict, lockfile và mọi test cũ. Không coi triển khai xong là đạt toàn bộ tiêu chí.

| Hạng mục | Kết quả lượt này |
|---|---|
| Hồi quy Python khả dụng trước tối ưu | 472 passed, 22 skipped, 0 failed trên 41 file test; 494 ca thu thập được. 12 file khác không thu thập được do thiếu Hypothesis. |
| M6 tối ưu mới | 3 test mới đạt; 500 đối chiếu đa thức, thêm ca hữu tỷ/validation và 120 đối chiếu Fiduccia/ma trận/tuần tự. |
| Sau tối ưu | 34 passed trong nhóm M5/M6/M7 (bao gồm 3 test mới); không cộng với 472 vì có ca trùng. Chưa chạy lại toàn bộ 41 file sau tối ưu. |
| Branch coverage | Hai lượt có coverage hồi quy bị giới hạn thời gian; nhóm 34 ca sau tối ưu tạo báo cáo 381/1168 = 32,62% nhánh lõi, chỉ là coverage tập trung, không phải coverage toàn bộ. Chưa xác nhận ngưỡng 85%. |
| Ruff/mypy | Không chạy được do chưa cài; không giảm gate, không tuyên bố đạt. |
| HTTP smoke | 11/11 lượt gọi, pass trên backend thật, sau sửa script vẫn pass. |
| Frontend | TypeScript strict tsc --noEmit và 8/8 helper tests đạt cả trước/sau chỉnh sửa chú thích benchmark. |
| Production build | npm ci bị giới hạn thời gian; tận dụng package từ snapshot Windows để typecheck, Vite build không chạy được vì thiếu native binding Linux. Không thay lockfile. |
| Browser E2E | Kịch bản mới đã viết. Chromium chặn localhost (ERR_BLOCKED_BY_ADMINISTRATOR) trước khi có ca nào chạy. Lượt thử dùng bundle TS tạm, không phải production build; không đóng gói bundle tạm. |
| M5 mutation | 8/8 mutant chỉ định bị phát hiện trên 463 prefix độc lập; 100% trên tập mutant này, không đại diện mọi mutant. |
| OEIS N3 | Không tải được stripped.gz do DNS; chưa có thực nghiệm 500 dãy thật. |
| Lean/N4 | Gate exit 2, lake thiếu; 0 ca được xác nhận trong lượt này, không phải 120 ca thất bại. Chưa tạo lake-manifest.json. |
| Remote CI/PR | Chưa chạy/duyệt được trên GitHub; không có quyền repo từ ZIP. |
| Release v1.0 | Chưa tạo; không đóng gói app khi chưa đủ bằng chứng. |

Lưu log gốc tại `docs/validation/ACCEPTANCE/`. Các log timeout không phải kết quả pass. Các số 634 test và 91,80% coverage lịch sử không được chuyển sang bản này. Hồi quy trước tối ưu chia 5 nhóm: 117 + 72 + 99 + 117 + 67 = 472; 22 skip chỉ ở nhóm M7. `collect.log` ghi 12 lỗi import Hypothesis; không xóa hoặc bỏ qua chúng trong cấu hình test/CI. `coverage_partial.json` chỉ phục vụ chẩn đoán. Phiên bản dependency Python môi trường hiện có không nhất thiết đúng pin của CI.

## 2. R3 — mutation M5

`scripts/mutation_m5.py` thay 8 vị trí logic BM (dấu discrepancy, điều kiện zero, dấu update, điều kiện tăng cấp, cấp lệch một, reset shift, quên discrepancy trước, dấu hệ số đầu ra). Biên dịch mutant trong namespace độc lập, không chỉnh file sản xuất. Dùng oracle `minimum_fit`, kiểm tra cấp nhỏ nhất, khớp mọi số hạng và hệ số khi duy nhất. Tập 363 prefix vét cạn trên {-1,0,1}, độ dài 1–5, cộng 100 prefix hữu tỷ seed 2305. Baseline đạt 463 ca; cả 8 mutant bị phát hiện, witness cụ thể trong `m5_mutation.json`. Hai lượt pytest mutation trước đó dừng vì timeout sau 7 biến thể; báo cáo hoàn chỉnh cuối dùng oracle trực tiếp, không giả định đã chạy pytest cho từng mutant. Còn phải chạy property-based tests và coverage toàn bộ theo R3.

## 3. R8 — tối ưu Fiduccia M6

Trước: dùng tích đa thức tổng quát cho bình phương. Sau: dùng tính đối xứng của tích, tính các phần tử đường chéo một lần và nhân đôi phần tử ngoài đường chéo. Đúng vì (sum a_i x^i)^2 = sum a_i^2 x^(2i) + 2 sum_{i<j} a_i a_j x^(i+j), sau đó rút gọn bằng cùng đa thức đặc trưng monic. Áp dụng cả Q và số học modulo (kể cả hợp số, mod 1), không chia. Giữ O(k^2 log n) phép toán, giảm số nhân của phần bình phương; không đổi API, không thêm thư viện lõi.

Benchmark chạy thực tế bằng `scripts/benchmark_m6_optimization.py`: seed 2026, n=10^18, q=10^9+7; 5 lượt mỗi bản Fiduccia, 3 lượt ma trận, giá trị trước/sau/ma trận bằng nhau từng ca. Lưu từng lần đo, trung vị, Q1, Q3, IQR, profiler trước/sau tại `m6_optimization.json`, cấu hình máy `environment.txt` (Linux x86_64, Python 3.13.5, AMD EPYC 9V74, quota 4 CPU, 4 GiB RAM). Đo trong cùng môi trường, không suy rộng cho tất cả máy/đầu vào. Profiler trước ở k=100 xác định poly_mul và poly_reduce là điểm nóng; sau cải tiến poly_squaremod thay phần nhân tổng quát. CSV lịch sử giữ nguyên và frontend ghi rõ là số liệu trước tối ưu. Không tự kết luận đạt toàn bộ N2/R8 từ 4 mẫu đo; phạm vi n=10^18, k=2,10,50,100.

| k | Trước, median (s) | Sau, median (s) | IQR sau (s) | Ma trận, median (s) | Tăng tốc so với trước | So với ma trận |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0.000187 | 0.000157 | 0.000020 | 0.000159 | 1.20x | 1.02x |
| 10 | 0.001290 | 0.000994 | 0.000119 | 0.005973 | 1.30x | 6.01x |
| 50 | 0.025688 | 0.017097 | 0.001423 | 0.592794 | 1.50x | 34.67x |
| 100 | 0.080471 | 0.065496 | 0.015430 | 4.770426 | 1.23x | 72.83x |

## 4. Căn cứ học thuật và phạm vi chưa nghiệm thu

Nguồn: Giáo trình Toán rời rạc VJU (TS. Phạm Văn Khánh), mục 2.3.3, 2.4–2.7, 3.5, Phụ lục B; Bộ đề BTL, Đề tài 11 trang 27–29, yêu cầu chung M2/M3/M5/M6 và R3/R8/R9 trang 4–6. Mục lục và yêu cầu chung đã có trong nguồn dự án, nhưng nguyên văn phần chi tiết Đề tài 11 không truy xuất được trong môi trường hiện tại (tệp PDF/DOCX gốc không có trong filesystem lượt này; tìm kiếm chỉ trả hồ sơ bàn giao). Do đó không tự lập tiêu chí F/T/N theo suy đoán. Các mốc 500 OEIS, ≥100 chứng minh Lean, k≤100/n≤10^18 và ngưỡng benchmark được sử dụng từ handoff và code hiện có; cần xác minh theo nguyên văn đề. Học thuật còn cần: đối chiếu F/T/N, chứng minh/độ phức tạp, cận dưới, đối chứng thực nghiệm, báo cáo, quy trình PR review. Chưa công nhận N1, N2, N3, N4 đạt. N3: nguồn https://oeis.org/stripped.gz, giấy phép https://oeis.org/LICENSE, ghi ngày tải thật khi có snapshot; không dùng fixture làm dữ liệu OEIS thật. N4: phải chạy compiler thực và kiểm tra các giới hạn chứng chỉ đã ghi ở FULL_PROGRESS. Không dùng kết quả hữu hạn làm chứng minh.

## 5. Lệnh nghiệm thu local tiếp theo (PowerShell, từ repo root)

```powershell
cd backend
python -m pip install -e ".[dev]"
cd ..
python scripts/validate_integration.py --install-frontend
python scripts/mutation_m5.py
python scripts/benchmark_m6_optimization.py
```

Nếu lint có lỗi, xem log và sửa có kiểm soát, không tắt strict, không unsafe-fix. Khi hoàn thành, lưu `.int10_validation/<timestamp>/summary.json` cùng các log; không chồng patch lịch sử.

```powershell
# N3: tải dữ liệu thực, không tạo dữ liệu thay thế.
New-Item -ItemType Directory -Force datasets
Invoke-WebRequest https://oeis.org/stripped.gz -OutFile datasets/stripped.gz
python scripts/benchmark_m5_oeis.py datasets/stripped.gz --access-date (Get-Date -Format yyyy-MM-dd) --output docs/validation/m5_oeis.json

# N4: cài elan/Lean trước; dùng đúng pin v4.19.0 trong repo.
cd lean4
lake update
lake exe cache get
lake build
cd ..
python scripts/check_m7_lean.py
```

Commit `lean4/lake-manifest.json` sinh ra sau resolve dependency, không tự tạo manifest giả. Kiểm tra gate exit 0, 120/120 chứng chỉ và 22 ca Lean thật không skip, kiểm tra giả thiết và phạm vi theorem. Nếu gate không đạt, đọc JSON/log rồi sửa chứng chỉ trước release.

Browser E2E: sau npm ci/build đạt, mở hai terminal từ repo root:
```powershell
# Terminal 1
cd backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
# Terminal 2
cd frontend
npm run preview -- --host 127.0.0.1 --port 4173
```
Terminal 3 từ root:
```powershell
python -m pip install playwright
python -m playwright install chromium
python scripts/browser_e2e.py
```

Kịch bản kiểm tra solve và steps, tải JSON, M5 holdout và chuyển M4/M6, chặn chuyển khi sai, lỗi nhập. Chưa xác nhận các selector chạy hết do policy Chromium. Sau cùng push branch/PR để chạy CI thật, lấy log và review. Chưa tag v1.0 cho đến khi nghiệm thu đủ.

## 6. Thay đổi mã nguồn

- Sửa `backend/app/core/fast_compute/polymod.py`, `backend/app/core/fast_compute/fiduccia.py`: symmetric square.
- Thêm `backend/tests/test_m6_square_optimization.py`.
- Sửa `scripts/smoke_http.py`: không bắt buộc Lean luôn unavailable; nếu passed thì has_sorry=false. Không thay N4 gate.
- Thêm `scripts/mutation_m5.py`, `scripts/benchmark_m6_optimization.py`, `scripts/browser_e2e.py`.
- Sửa `frontend/src/PerformanceChart.tsx`: ghi rõ dữ liệu lịch sử trước tối ưu (không thay số liệu cũ).
- Thêm hồ sơ này và log thực tế. Không xóa test, thuật toán, lockfile, CI hoặc tài liệu cũ. Không đưa dependency, caches, temporary bundle, dataset không tải được, secret hay .git vào archive.

Commit summary: `feat(validation): add mutation checks and optimize Fiduccia squaring`

Description: `Add reproducible M5 mutation and M6 profiling benchmarks, optimize polynomial squaring, add browser E2E and record available acceptance evidence. OEIS, real Lean, full coverage, lint, build and remote CI remain pending.`
