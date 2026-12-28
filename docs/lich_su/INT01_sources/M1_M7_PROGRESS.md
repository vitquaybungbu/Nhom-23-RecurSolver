# RecurSolver — Tiến độ tổng hợp M1–M7
Cập nhật 29/12/2026.

## Hiện trạng
| Module | Tình trạng |
| --- | --- |
| M1 | Parser, tokenizer, AST, validator; giữ nguyên bản CP10. |
| M2 | Phân loại truy hồi tuyến tính/chia để trị; giữ nguyên. |
| M3 | Đại số hữu tỷ, đa thức, GCD, square-free, căn thức; giữ nguyên. |
| M4 | CP01–CP10 đã nghiệm thu trong phạm vi hỗ trợ: phương trình đặc trưng, nghiệm hữu tỷ/vô tỷ/phức/đa trường căn, nghiệm bội, hệ số bất định, hàm sinh, Master/Akra–Bazzi. |
| M5 | Đã có Berlekamp–Massey, kiểm tra dữ liệu/mẫu, kết quả qua to_m6(); cần rà soát thiết kế và hoàn thiện. |
| M6 | Đã có lặp, ma trận, Fiduccia và benchmark; không sửa. |
| M7 | Đã có generator/runner Lean; nghiệm nguyên đơn/bội trong giới hạn. Cần hoàn thiện và xác minh Lean thật. |

## Phạm vi và test
- Bản lõi độc lập: tất cả mã Python chức năng M1–M7 giống từng byte bản CP10; không chứa M8/M9/M10, không có API/frontend. Giữ test lõi, bỏ test tích hợp; tách ca test lõi từ 6 tệp test hỗn hợp.
- Kiểm thử Python 3.12.16: **391/391 đạt**, 0 lỗi, 1 cảnh báo deprecation AnyIO/Pytest từ môi trường. 29 tệp test. M5 suy ra Fibonacci, M4 và M6 đều trả a(20)=6765.
- Chưa chạy Lean thật trong lần tách. Các kết quả 602/617 test của bản ghép cũ chỉ là lịch sử.
- M4 chưa có nghiệm tường minh tổng quát khi nhân tử bất khả quy bậc >=3 hoặc vượt giới hạn tách nghiệm. Sturm chỉ cô lập nghiệm thực; hàm sinh có thể còn phân thức. Master/Akra–Bazzi dùng giả thiết áp dụng. Numeric không phải chứng minh Lean.
- Các việc chung chưa nghiệm thu: N3/OEIS, mutation tự động, xác minh Lean mở rộng.

## Tiếp theo
1. Rà soát M5 theo thiết kế, lập checkpoint, kiểm thử và ghi tiến độ riêng.
2. Sau khi nghiệm thu M5, tiếp tục M7 tương tự.
3. Chưa ghép M8–M10. Mỗi checkpoint chỉ 1–2 chức năng, chạy test, cập nhật nhật ký và hỏi trước khi làm tiếp.

Xem tien_do_M4.md, tom_tat_M5_M7.md, README.md và docs/lich_su/ (chỉ tham khảo lịch sử, không thực hiện hướng dẫn ghép API).
