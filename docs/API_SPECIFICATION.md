# Hợp đồng dữ liệu: bộ giải (Người 2) <-> Explanation/API (Người 3)

**Trạng thái: hợp đồng triển khai đến INT-09, các phần lịch sử được bổ sung bên dưới.**

## 1. Hàm cần bàn giao
    solve(request) -> {"method": ..., "steps": [...], "verification": {...} (tùy chọn)}
Không giải được: ném `UnsupportedRecurrence` (backend/app/services/solver.py). Lớp bộ giải có `is_mock = False`.

`request`: recurrence (chuỗi), initial_conditions ({"0": "1"}, chỉ số liên tiếp), variable, index_start, method (SolveMethod, mặc định AUTO).

## 2. method
`LINEAR_HOMOGENEOUS` hoặc `LINEAR_NON_HOMOGENEOUS`.

## 3. steps: mỗi bước là {"kind", "data"}, mỗi kind đúng một lần
| kind | data |
|---|---|
| classification | order: int |
| characteristic_equation | coefficients: [c1..ck], c_k khác 0 |
| roots | roots: [{value, multiplicity}], tổng bội = order |
| homogeneous_solution | terms: [{root, constants: ["A","B"]}] |
| particular_solution (chỉ không thuần nhất) | expression: [term] |
| initial_system | equations: [{coefficients: {"A":"1"}, rhs}], đúng order phương trình |
| constants | values: {"A": "-1"} |
| final_formula | expression: [term] |

`term` = {coefficient, power, base} = coefficient * n^power * base^n.
Số hữu tỷ: chuỗi "p/q" hoặc int; KHÔNG dùng float. Tên hằng: một chữ hoa, có thể kèm số (A, B, A1).

## 4. Kiểm chứng
- Bộ giải: {"numeric": {"passed": bool, "terms_checked": int}} (công nhận khi >= 100 số hạng).
- M7: `verify(output) -> {"compiled": bool, "has_sorry": bool}`. Kết quả Lean do bộ giải khai sẽ bị bỏ qua.

## 5. Tự kiểm tra
Lưu {"request": ..., "output": ...} vào file JSON (mẫu trong docs/examples/), rồi trong `backend`:

    python check_solver.py ../docs/examples/homogeneous.json

## 6. Cần thống nhất
1. Biểu diễn nghiệm vô tỷ và nghiệm phức (đã bổ sung INT-04).
2. Dữ liệu từng bước cho Master, Akra-Bazzi (đã bổ sung INT-06; hàm sinh ở INT-05).
3. Điều kiện đầu có cần chỉ số không liên tiếp không.
4. Lỗi và giới hạn thời gian của bộ giải, Lean.


## INT-03 — Metadata bổ sung tương thích ngược

`classification.data` có thể chứa `sequence`, `variable`; `initial_system.data.equations[]` có thể chứa `index` thực. `final_formula.data` có thể chứa `start` (int, chỉ số đầu của công thức) và `exceptions` (object chỉ số dạng chuỗi -> số hữu tỷ dạng chuỗi). Các trường bắt buộc cũ vẫn giữ nguyên. M9 chuyển `start` và `exceptions` vào `SolutionStep.meta` của bước cuối dưới dạng chuỗi (`formula_start`, `exceptions` JSON). Công thức LaTeX và báo cáo export chứa phạm vi và ngoại lệ. Không dùng `formula` ASCII ngoài phạm vi `start`.

`GET /api/health` không đổi; solve/export/Lean dùng solver thật với `X-Mock: false` tại route solve/Lean. M7 cũ không xử lý cửa sổ đầu dịch hoặc ngoại lệ; API trả `unavailable` khi gặp chúng. Các phương pháp ngoài tuyến tính nghiệm hữu tỷ trả 422, chưa phải toàn bộ phạm vi M4.

## INT-04/05 — Giá trị chính xác và hàm sinh

Giá trị vô tỷ/phức ở các trường root/value, coefficient/base, hệ điều kiện đầu và constants có dạng `{"a":"1/2","b":"1/2","d":5}` biểu diễn a+b√d; d nguyên khác 0,1 và b khác 0. Dữ liệu do M4 chuẩn hóa; số hữu tỷ giữ nguyên kiểu chuỗi. Không dùng float. M8 render LaTeX và ASCII; public SolutionResult không đổi schema.

`method=GENERATING_FUNCTION` trong raw output và request. `classification` có thêm `nonhomogeneous` bool. Các bước bắt buộc tiếp theo:

| kind | data |
|---|---|
| generating_setup | start, coefficients (c1..ck) |
| generating_fraction | numerator, denominator (hệ số tăng dần theo bậc, denominator[0]=1) |
| partial_fractions (tùy chọn) | terms: [{base, power, coefficient}], mỗi số hạng A/(1-r*x)^j, j=power >=1 |
| generating_result | expression, closed_form, start, exceptions, numerator, denominator, reason |

Nếu `closed_form=false`, expression rỗng không có nghĩa dãy bằng 0: kết quả là trích hệ số từ phân thức đã đối chiếu. Nếu `closed_form=true`, expression rỗng nghĩa dãy bằng 0 trong phạm vi công thức. Public result có metadata `closed_form` (chuỗi true/false), `generating_fraction` (JSON numerator/denominator/start), `generating_variable` (x hoặc z nếu biến chỉ số là x), `formula_start` và `exceptions`. LaTeX và export chứa phân thức hoặc công thức theo kết quả. Chọn phương pháp qua POST /api/recurrence/solve hoặc /export, không tạo route hàm sinh riêng.

Kiểm chứng số học của trường hợp không có closed form chỉ áp dụng cho phân thức, không phải công thức tường minh. Endpoint Lean trả unavailable cho hàm sinh và nghiệm đại số; M7 cũ giữ nguyên. Master/Akra–Bazzi đã nối ở INT-06 (xem dưới). `check_solver.py` được mở rộng ở INT-08 (xem bên dưới).


## INT-06/07 — Truy hồi chia để trị và frontend

Cùng route solve/export. `initial_conditions` có thể rỗng với truy hồi chia để trị; tuyến tính vẫn cần đủ cửa sổ. Ví dụ `{"recurrence":"T(n)=2*T(n/2)+n/log(n)","method":"AUTO","initial_conditions":{}}` chọn `AKRA_BAZZI`, trả `T(n) = Theta(n*log(log n))`. Chọn Master tường minh ở log gap trả 422 `MASTER_NOT_APPLICABLE`, reason `log_gap`.

Raw contract tiệm cận: `{method: MASTER_THEOREM|AKRA_BAZZI, steps:[{kind:"asymptotic_result",data:<SolutionResult do M4 sinh, không có verification>}]}`; `asymptotic_report` xác thực envelope, index bước và kết luận, chuyển sang M8 Report. Không đi qua collector tuyến tính. Public SolutionResult không thay đổi; steps giữ metadata điều kiện, offset, AUTO fallback. Ký hiệu chuẩn T(n) kèm ánh xạ tên/biến nếu cần. Các giả thiết không phải chứng nhận số học/Lean: numeric not_verified, 0 terms; endpoint Lean unavailable.

UI hiển thị điều kiện ở meta bước đầu, phạm vi/ngoại lệ và closed_form ở meta bước cuối; chọn method từ schema hiện có. M5 chuyển dữ liệu sang solve/compute với giới hạn đầu vào tương ứng, không thay thuật toán.

## INT-08/09 — Export và kiểm tra độc lập

`POST /api/recurrence/export?format=markdown|json|pdf` dùng cùng `RecurrenceRequest` với solve. PDF trả `application/pdf` và attachment `loi_giai.pdf`, công thức ở dạng mã LaTeX; cần Unicode TTF trên máy server. Lỗi thiếu font trả 503, `details.reason=PDF_FONT_UNAVAILABLE`.

JSON vẫn có `mock` và `report`, thêm `request` (request gốc đã validate) và `output` (raw solver contract, bỏ tuyên bố Lean). Có thể tải file và chạy `python check_solver.py file.json` từ backend: 0 đối chiếu số học đạt, 1 dữ liệu sai hoặc không khớp, 2 kết quả tiệm cận chưa được kiểm chứng độc lập. Đây là kiểm tra hữu hạn, không phải chứng minh.

Xem `docs/INT-08-09.md` để chạy HTTP smoke, hồi quy và các kiểm tra còn chờ môi trường.

## FULL — M5-CP01–04 và M7-CP01–06

Các mục INT ở trên là lịch sử, không phải giới hạn của adapter hiện tại.

- `POST /api/sequence/infer`: giữ `terms`; thêm `training_terms` tùy chọn (số nguyên nghiêm ngặt từ 1 đến N-1). Kết quả thêm `training_terms`, `holdout_passed`, `first_holdout_mismatch` (chỉ số 0-based); mặc định null nếu không tách tập. `terms_held_out_checked` khi không tách là kiểm tra hậu nghiệm; khi tách là số phép đối chiếu đến sai khác đầu tiên, kể cả lượt sai. `uniquely_determined` chỉ áp dụng cho truy hồi cấp nhỏ nhất khớp tập fit. Holdout sai vẫn HTTP 200 nhưng UI không chuyển sang M4/M6. Compute contract không đổi.
- `POST /api/verification/lean`: giữ request, response và `Verifier` protocol. Adapter mặc định `RequestLeanVerifier` gắn request gốc, không dùng lời khai Lean từ solver hoặc chứng nhận mock. Hỗ trợ sinh chứng chỉ hữu tỷ, nhóm liên hợp bậc hai và hàm sinh trong phạm vi M7; Mathlib/shared library cần cho các trường hợp tương ứng. Ngoại lệ miền, trường hợp ngoài phạm vi và môi trường thiếu Lean trả unavailable. Không mặc định coi chứng chỉ sinh được là đã được Lean chấp nhận. Xem `docs/M7_CP01_CP02.md`, `docs/M7_CP03_CP04.md`, `docs/M7_CP05_CP06.md`.
