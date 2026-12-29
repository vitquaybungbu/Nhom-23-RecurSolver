## RecurSolver v1.0.0

Phiên bản phát hành chính thức của RecurSolver – Nhóm 23, học phần Toán rời rạc, Trường Đại học Việt Nhật.

### Chức năng
- Giải truy hồi tuyến tính, phương trình đặc trưng, hàm sinh, Master Theorem và Akra–Bazzi.
- Suy luận dãy số bằng Berlekamp–Massey; tính nhanh bằng Fiduccia.
- Lời giải từng bước, công thức LaTeX, xuất Markdown, JSON và PDF.
- Kiểm chứng hình thức bằng Lean 4 trong phạm vi được hỗ trợ.

### Kết quả nghiệm thu
- M1–M10 đã tích hợp vào MAIN tại commit `123d6db3bd9a0beaa802e2b7cc2c3932ee612db4`.
- Backend: 925 passed, 30 skipped ở job pytest thông thường; Lean được kiểm tra riêng.
- Branch coverage M1–M7: 89,77% (ngưỡng 85%). Ruff và mypy đạt.
- Frontend: 9/9 tests, production build đạt.
- M7 gate: 120/120 ca benchmark Lean thực tế, exit 0.
- RC.2 đã cài đặt, kiểm thử HTTP trên GitHub Windows runner và được người dùng xác nhận khởi chạy trên Windows.
- Bản v1.0.0 giữ nguyên mã nguồn và launcher RC.2, cập nhật nhãn phiên bản và được build/kiểm thử lại trước phát hành.

### Cài đặt
1. Tải `RecurSolver_v1.0.0.zip` và giải nén vào thư mục mới.
2. Chạy `INSTALL.bat`, sau đó `START.bat`.
3. Nếu cần Lean: cài Elan, mở CMD mới và chạy `INSTALL_LEAN.bat`.
4. Đóng hai cửa sổ server để thoát ứng dụng.

Yêu cầu Windows, Python 3.11+, Node.js 22.12+ (khuyến nghị), npm và Internet trong lần cài đặt đầu tiên.

### Giới hạn
- Không phải gói standalone/offline; Lean 4 và Mathlib cài riêng.
- N2 đầy đủ và N3 OEIS b-files chưa nghiệm thu toàn bộ.
- Kiểm thử khởi chạy trên máy cá nhân không đồng nghĩa toàn bộ chức năng đã được kiểm thử lại thủ công.

File `RecurSolver_v1.0.0.zip.sha256` chứa SHA-256 của ZIP phân phối.
