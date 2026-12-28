# RecurSolver — M1 đến M7

Bản lõi Python độc lập dành cho việc hoàn thiện M5 và M7. M1–M4 sau CP10,
M5–M7 hiện có; không chứa M8 (trình bày), M9 (web API), M10 (frontend).
Không cần chạy server hay cài Node.js.

## Chạy kiểm thử

Yêu cầu Python 3.11 trở lên. Mở terminal tại thư mục đã giải nén:

```powershell
cd backend
python -m pip install -r requirements.txt
python -m pytest -q
```

Các thư viện trong requirements.txt dùng cho test. Mã lõi dùng thư viện chuẩn.
Lean 4 là tùy chọn riêng cho M7; cần cài Lean thật để kiểm chứng chứng minh.

## Cấu trúc

| Module | Thư mục trong backend/app/core/ |
| --- | --- |
| M1 | parser |
| M2 | classifier |
| M3 | algebra |
| M4 | solvers, quadratic trong algebra |
| M5 | sequence |
| M6 | fast_compute |
| M7 | verification |

Các hàm chính xem trong từng module. Ví dụ từ thư mục backend:

```python
from app.core.sequence import analyze_sequence
from app.core.fast_compute import nth_term_fiduccia
from app.core.classifier.classifier import classify_source
from app.core.solvers.linear import solve_linear

inferred = analyze_sequence([0, 1, 1, 2, 3, 5, 8, 13])
coeffs, init = inferred.to_m6()
print(inferred.to_dict())
print(nth_term_fiduccia(coeffs, init, 20))
solution = solve_linear(classify_source("a(n)=a(n-1)+a(n-2),a(0)=0,a(1)=1"))
print(solution.status, solution.value(20))
```

## Bàn giao

- PROGRESS.md: tiến độ đúng phạm vi gói này.
- tien_do_M4.md: lịch sử CP01–CP10 và mốc tách riêng.
- tom_tat_M5_M7.md: prompt chuyển chat.
- docs/lich_su/: tài liệu nguồn của Người 2 và CP05–CP10, giữ làm tham chiếu lịch sử.
  Các chỉ dẫn tích hợp API trong tài liệu cũ **không áp dụng** cho gói này.
- backend/benchmarks/, lean_proofs/, lean4/: giữ dữ liệu benchmark và mã Lean hiện có.
  Tệp Lean có sẵn không đồng nghĩa tất cả đã được chạy/kiểm chứng trong lần tách này.

Không dùng bản ghép M8–M10 hoặc M4.zip overlay để ghi đè vào gói này.
