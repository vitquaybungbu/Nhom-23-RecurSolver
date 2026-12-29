# INT-10 — Rà soát baseline và các gate tích hợp

Ngày 29/12/2026. Bản nền chính thức là **checkout INT-09 đã sửa Ruff trên máy thành viên**. Không thay thế checkout này bằng ZIP INT-09 cũ. Bản bàn giao INT-10 là overlay tài liệu, script nghiệm thu và CI, không ghi đè bất kỳ file Python backend hoặc frontend hiện có. Không mở rộng M5/M7.

## Bằng chứng và trạng thái

| Gate | Kết quả | Nguồn |
|---|---|---|
| Full pytest | 634 passed, 1 warning, 70.85 s | Ảnh PowerShell do thành viên cung cấp 29/12; chưa nhận snapshot mã nguồn hoặc log đầy đủ |
| Ruff | All checks passed! | Cùng ảnh; 2 lỗi cuối đã tự sửa an toàn |
| Hồi quy sandbox | 380 passed, 27.57 s | INT-09 tái dựng + patch 7 file + script vá 46 lỗi; chưa có 177 sửa tự động trên máy thành viên; 12 file phụ thuộc Hypothesis chưa chạy |
| HTTP smoke | 11 lượt đúng kỳ vọng | Sandbox, Uvicorn thật |
| Node helper tests | 7 passed | Sandbox, không phải browser E2E |
| Coverage toàn lõi | Chưa xác minh | Full pytest kèm coverage không thu thập được vì thiếu Hypothesis trong sandbox |
| mypy | Chưa xác minh | Sandbox không có mypy |
| Frontend build | Chưa xác minh | Sandbox thiếu vite/client (TS2688); chưa cài npm dependencies, chưa có lockfile |
| CI thực tế / browser E2E | Chưa xác minh | Chưa chạy |
| Lean/N4 / mutation / hoàn thiện M5 | Chưa xác minh | Để giai đoạn tiếp theo; không phải kết quả của INT-10 |

Cảnh báo `StarletteDeprecationWarning` liên quan httpx/TestClient trong ảnh không làm test thất bại; không thay phiên bản dependency để che cảnh báo. Đường dẫn trong ảnh có Python315; CI đang dùng Python 3.11, nên kết quả hai môi trường không mặc nhiên tương đương.

## Chạy tự động trên checkout đã sửa

Từ root RecurSolver, dùng cùng Python/môi trường đã đạt 634 test:

```powershell
python scripts/validate_integration.py --install-frontend
```

Script chạy full pytest kèm branch coverage, tính tỷ lệ riêng M1–M7, Ruff, mypy, HTTP smoke, npm ci nếu đã có lockfile (nếu chưa có thì npm install), Node tests và production build. Nếu frontend đã được cài, có thể bỏ `--install-frontend`. Script không tự cài Python dependencies, không sửa lint, không xóa test, không thay đổi thuật toán. npm có thể tạo package-lock.json; commit lockfile sau khi cài thành công. Các bước chạy tiếp ngay cả khi một bước thất bại. Kết quả nằm tại `.int10_validation/<UTC timestamp>/summary.json`, kèm log từng bước và coverage.json nếu tạo thành công. Exit 0 chỉ khi các gate local đều đạt; exit 1 nếu có gate thất bại hoặc chưa sẵn sàng. Không bao gồm browser E2E, remote GitHub Actions, mutation, Lean hay N4.

Nếu thiếu Python dependencies, trong backend chạy `python -m pip install -e ".[dev]"` rồi quay lại root. Không dùng `--unsafe-fixes`. Không commit `.ruff_remaining_backup/` hoặc `.int10_validation/`.

## Branch coverage

`scripts/check_core_coverage.py` dùng tổng `covered_branches / num_branches` từ coverage.py JSON, chỉ tính các đường dẫn app/core/{parser,classifier,algebra,solvers,sequence,fast_compute,verification}. Không sử dụng tổng line/branch coverage. Ngưỡng 85% theo R3. Phải có báo cáo branch và đủ bảy nhóm module; mã 0 đạt, 1 dưới ngưỡng, 2 thiếu hoặc không hợp lệ. Đã thử các tình huống mô phỏng đúng 85%, 84%, thiếu module và chỉ có line coverage; lần lượt trả 0, 1, 2, 2. Đây là test công cụ, không phải số đo dự án. CI bổ sung coverage JSON và gate này; chưa chạy CI thật.

## Quyết định baseline

INT-09 được xác nhận về full pytest/Ruff trên máy thành viên; các gate chưa xong được chuyển sang INT-10, không được coi là đã đạt. INT-10 đã triển khai công cụ và hồ sơ nhưng chưa nghiệm thu toàn diện. Sau khi chạy script, xem `summary.json` và log lỗi để sửa từng vấn đề. Browser E2E và CI phải kiểm chứng riêng. M5/M7 vẫn giữ nguyên logic; không chồng ZIP patch cũ. Các yêu cầu học thuật còn lại gồm coverage R3, mutation R3, thực nghiệm/benchmark R8, CI R9, Lean/N4 và phạm vi M5/OEIS như hồ sơ trước.
