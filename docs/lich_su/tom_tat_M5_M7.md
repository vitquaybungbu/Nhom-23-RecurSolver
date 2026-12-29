# Prompt chuyển sang chat mới — RecurSolver M5 và M7

Tôi là Người 3 của dự án **RecurSolver — đề tài số 11 Toán rời rạc**, hỗ trợ Người 2 hoàn thiện M5 và M7. Tôi gửi bản `recursolver_M1_M7.zip` và `tien_do_M4.md`. Chỉ làm M1–M7, **chưa ghép M8/M9/M10**. Không dùng hoặc chồng M4.zip hay bản ghép M10 lên bản này.

**Baseline:** M1–M3 đã có; M4 hoàn thành CP01–CP10 trong phạm vi hỗ trợ (nghiệm hữu tỷ/vô tỷ/phức/đa trường căn, nghiệm bội, không thuần nhất/cộng hưởng, hàm sinh, Master, Akra–Bazzi). Chưa có công thức tổng quát khi còn nhân tử bất khả quy bậc >=3/vượt giới hạn tách nghiệm. M6 giữ nguyên. Bản lõi độc lập đạt **391/391 test** (1 cảnh báo thư viện, 0 lỗi), Python 3.12.16. Chưa chạy Lean thật; không đánh đồng kiểm tra số học với chứng minh. Đọc PROGRESS.md và tài liệu lịch sử trong docs/lich_su/. Các số liệu 602/617 test thuộc bản tích hợp cũ, không áp dụng cho gói này.

**M5 trước:** đọc thiết kế/kế hoạch gốc, rà soát `backend/app/core/sequence/{validation,berlekamp_massey,analyzer}.py`, `tests/test_sequence_analyzer.py`, `tests/test_berlekamp_massey.py` (test nằm trong backend). Đã có kiểm tra dữ liệu, Berlekamp–Massey chính xác bằng Fraction, cấp tối đa 100, 5000 số hạng, kiểm tra khớp mẫu và chuyển M6 qua to_m6(). Đối chiếu M5.1...M5.x theo thiết kế: dãy 0/ngắn/phân số, dữ liệu kiểm tra giữ lại, ý nghĩa uniquely_determined đối với mô hình tuyến tính và dữ liệu hữu hạn, luồng kết quả đến M4/M6; tiêu chí N3/OEIS 500 dãy nếu nằm trong kế hoạch. Không khẳng định quy luật toàn dãy vô hạn từ hữu hạn mẫu. Chia checkpoint rồi mới sửa.

**M7 sau M5:** đọc `backend/app/core/verification/{lean_generator,lean_runner}.py`, `backend/tests/test_lean*.py`, `backend/benchmarks/lean_cases.lean`, `lean_proofs/nghiem_boi.lean`, `lean4/`. Hiện có sinh chứng minh nghiệm nguyên đơn/bội, hệ số và điều kiện đầu nguyên, giới hạn cấp <= 6; runner đã thử bằng lệnh giả. Bàn giao cũ ghi nhận 120 ca nghiệm đơn và 6 ca nghiệm bội đã chạy trên live Lean, nhưng lần tách này chưa xác minh lại bằng Lean thật. Cần rà soát khớp công thức/điều kiện đầu với dữ liệu M4, trường hợp chỉ số dịch/hữu tỷ, phạm vi vô tỷ/phức/không thuần nhất theo thiết kế; cài/chạy Lean thật nếu có thể. Chỉ kết luận chứng minh đạt khi Lean biên dịch thành công và không sorry. None/unavailable là chưa kiểm chứng, không phải sai hay đã chứng minh. Chưa ghép API.

**Cách làm:** giữ M1–M4/M6 ổn định; không sửa module ngoài phạm vi nếu chưa có lý do. 1–2 chức năng mỗi checkpoint; chạy test liên quan rồi toàn bộ test lõi. Luôn cập nhật ngắn `tien_do_M5.md` hoặc `tien_do_M7.md`. Sau mỗi checkpoint dừng và hỏi tôi có tiếp tục không. Khi xong, tách module riêng và bản tổng hợp M1–M7 cập nhật. Không thực hiện M8–M10 cho tới khi tôi yêu cầu.

**Việc đầu tiên:** giải nén, đọc tiến độ và kế hoạch/thiết kế gốc (nếu thiếu thì yêu cầu tôi gửi), chạy baseline ở thư mục backend:
```
python -m pip install -r requirements.txt
python -m pytest -q
```
Rà soát M5, liệt kê phần còn thiếu và đề xuất từng checkpoint. Chưa sửa M7 khi chưa đến lượt.
