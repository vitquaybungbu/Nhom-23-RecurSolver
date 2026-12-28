# Tiến độ M4 — RecurSolver
Cập nhật: 29/12/2026 | Người 3 hỗ trợ tích hợp M4.

## Đã làm
- [x] CP01: ghép phần tìm nghiệm vô tỷ/phức (`quadratic.py`, `quadratic_roots.py`, `test_quadratic.py`). Test: 478/478 đạt (472 cũ + 6 mới).
- [x] CP02: chuẩn hóa căn thức trong `Quadratic`, dùng chung với `sqrt_rational`. Hỗ trợ căn 0, chính phương, căn âm; căn tương đương có cùng biểu diễn và hash. Thêm 5 test.
- Kiểm thử CP02: 11/11 test riêng, 483/483 test toàn backend đạt (2 cảnh báo thư viện).

- [x] CP03: giải truy hồi tuyến tính thuần nhất với nghiệm cùng một trường bậc hai; Fibonacci, nghiệm phức, nghiệm bội, điều kiện đầu hữu tỷ. Thêm 9 test.
- Kiểm thử CP03: 34/34 test liên quan, 492/492 toàn backend đạt (2 cảnh báo thư viện).

- [x] CP04: nối M4 với M8/M9; API trả công thức căn thức/phức, LaTeX, xuất Markdown/JSON; giữ định dạng hữu tỷ cũ. Thêm 17 test.
- Kiểm thử CP04: 52/52 test liên quan, 509/509 toàn backend đạt (2 cảnh báo thư viện).

- [x] CP05: mở rộng hàm sinh cho nghiệm vô tỷ/phức (cùng trường bậc hai), nghiệm bội, kể cả một số truy hồi không thuần nhất; thêm Sturm đếm/cô lập nghiệm thực bậc cao, kèm chẩn đoán API. Thêm 13 test, nhóm CP05 30/30 đạt.
- [x] CP06: nối Master/Akra–Bazzi vào API, lời giải, xuất file, xử lý lỗi; AUTO chọn Master hoặc Akra–Bazzi (khe hở logarit). Thêm 24 test, nhóm CP06 149/149 đạt.
- Tổng hồi quy CP05–06: **546/546 test đạt**, 37 test mới, 2 cảnh báo thư viện.

- [x] CP07 (M4.7): giải không thuần nhất với nghiệm đặc trưng vô tỷ/phức cùng trường bậc hai; hỗ trợ cộng hưởng, nghiệm bội và API/LaTeX/export. Thêm 10 test; 43/43 test liên quan và **556/556 test toàn backend đạt** (2 cảnh báo cũ).

- [x] CP08: tách nhân tử bậc hai trong đa thức bậc cao bằng Kronecker giới hạn; giải nhiều trường căn qua hệ hữu tỷ của các cặp liên hợp. Thêm 15 test; 68/68 test liên quan đạt.
- [x] CP09: đồng bộ hàm sinh với nhiều trường căn, nghiệm bội, vế phải và cực triệt tiêu; đối chiếu trực tiếp với CP08. Thêm 11 test; 41/41 test liên quan đạt.
- Hồi quy CP08–09: **582/582 test đạt**, thêm 26 test, 2 cảnh báo thư viện cũ.

- [x] CP10: nghiệm thu M4.1–M4.7, mở rộng check_solver đối chiếu đề bài gốc và các bước giải thuần nhất/không thuần nhất; thêm 20 test, 55/55 test liên quan đạt.
- Hồi quy CP10 trên bản ghép sạch: **602/602 test đạt**, 0 lỗi, 2 cảnh báo thư viện cũ. Hoàn thành 10/10 checkpoint M4 trong phạm vi hỗ trợ.

- Mốc lịch sử (ngoài phạm vi bản M1–M7): ghép M4 + M10: bù M1–M3 đã kiểm thử, thay MockSolver, nối lựa chọn hàm sinh vào solve/export, đồng bộ trạng thái Lean; giữ M5/M6/M7. Thêm 7 test bridge; **617/617 backend đạt**, 2 cảnh báo cũ; frontend build và smoke HTTP qua proxy đạt.

## Còn lại ngoài lộ trình M4
- [ ] Kiểm thử OEIS N3, mutation tự động, Lean thật/chứng minh mở rộng. M8–M10 và kiểm thử giao diện để sau.

## Ghi chú
- Sturm cô lập nghiệm thực trong khoảng hữu tỷ (low, high], cấp ≤ 30, độ rộng ≤ 10^-6; không thay cho nghiệm tường minh tổng quát.
- Master/Akra–Bazzi là kết quả Theta theo giả thiết định lý, không gắn kiểm chứng số học/Lean. Chi phí hỗ trợ tổng c*n^k*log(n)^p; chưa hỗ trợ chi phí mũ/chi phí bằng 0.
- M4.zip là overlay cho nền có M1–M3 + M8/M9; đã thêm bridge M10 và adapter API cũ. Ưu tiên dùng bản tổng hợp để chạy; không ghi đè frontend/module khác bừa bãi.
- CP08–09: xem `docs/M4_CP08_CP09.md` để ghép tiếp; nhân tử bất khả quy bậc ≥ 3 hoặc vượt giới hạn tìm nghiệm vẫn chưa có công thức tường minh (Sturm/phân thức vẫn dùng được khi đủ điều kiện).
## Mốc bàn giao M1–M7 (29/12/2026)
- [x] Tách riêng `recursolver_M1_M7.zip` từ lõi CP10; không ghép M8/M9/M10. Giữ nguyên mã M1–M7, loại phần API/trình bày/frontend và test tích hợp tương ứng.
- **391/391 test lõi đạt**, 0 lỗi, 1 cảnh báo deprecation từ plugin AnyIO/Pytest trong môi trường test. Ví dụ Fibonacci M5 → M6 và M4 cho a(20)=6765.
- Không sửa thuật toán M5/M6/M7. Chưa chạy Lean thật. Các mốc 602 và 617 test ở trên thuộc các bản ghép cũ, không phải số test của gói này.
- Dùng bản M1–M7 làm nền duy nhất ở chat mới; đọc PROGRESS.md, hoàn thiện M5 rồi M7. Tài liệu bàn giao CP10 nằm ở docs/lich_su/; chỉ dẫn ghép API cũ để tham khảo, không thực hiện lúc này.
