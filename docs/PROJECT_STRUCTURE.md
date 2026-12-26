# Cấu trúc dự án

## Backend

- `core/parser.py`: phân tích và chuẩn hóa đầu vào.
- `core/classifier.py`: phân loại truy hồi và chọn phương pháp giải.
- `core/algebra/`: số hữu tỷ, đa thức và các phép toán đại số tự cài đặt.
- `core/solver/`: bộ giải truy hồi tuyến tính, chia để trị, hàm sinh.
- `core/sequence/`: Berlekamp–Massey và tính số hạng nhanh.
- `explanation/`: tạo các bước biến đổi để giao diện trình bày.
- `api/`: REST API, schema và chuyển đổi lỗi.
- `tests/`: unit, property-based và đối chứng.

## Lean 4

- `Recursolver/`: các định nghĩa và định lý theo chủ đề.
- `Main.lean`: điểm vào để Lake build toàn bộ project.

## Frontend

- `features/solver/`: màn hình và luồng nhập/giải truy hồi.
- `components/`: thành phần giao diện dùng chung.
- `lib/`: cấu hình API và tiện ích.
- `types/`: kiểu dữ liệu dùng chung với API contract.
