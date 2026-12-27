# Hợp đồng dữ liệu: bộ giải (Người 2) <-> Explanation/API (Người 3)

**Trạng thái: bản đề xuất, chờ Người 1 và Người 2 xác nhận.**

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
1. Biểu diễn nghiệm vô tỷ và nghiệm phức (hiện chưa hỗ trợ).
2. Dữ liệu từng bước cho Master, Akra-Bazzi, hàm sinh.
3. Điều kiện đầu có cần chỉ số không liên tiếp không.
4. Lỗi và giới hạn thời gian của bộ giải, Lean.
