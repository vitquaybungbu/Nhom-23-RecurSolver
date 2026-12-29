# RecurSolver — Bàn giao M4 (CP10)

## 1. Phạm vi chức năng

| Nhóm | Tình trạng nghiệm thu |
| --- | --- |
| M4.1–M4.3 | Phương trình đặc trưng: nghiệm hữu tỷ, nghiệm bội, nghiệm vô tỷ/phức và nhiều trường bậc hai |
| M4.4 | Master Theorem (các trường hợp áp dụng hợp lệ) |
| M4.5 | Akra–Bazzi, AUTO chuyển phương pháp khi có khe hở logarit |
| M4.6 | Hàm sinh hữu tỷ, phân thức đơn giản và công thức khi tách được các cực |
| M4.7 | Hệ số bất định: tổng P(n)*s^n với s hữu tỷ khác 0, cộng hưởng |

M4 trả lời giải thật, không phải mock. Với công thức dãy đã tìm được, kiểm tra tất cả điều kiện đầu và 100 số hạng tiếp theo bằng số học chính xác. Các phương pháp tiệm cận chỉ trả Theta có giả thiết áp dụng.

## 2. Ghép với dự án chung

Gói M4.zip là overlay tích lũy từ CP01–CP10, không phải toàn bộ dự án có thể chạy độc lập. Bản nền đã dùng là recursolver_ghep2.zip.

- Giải nén dự án nền; sao lưu trước khi ghép. Chép các tệp từ thư mục backend của overlay vào đúng đường dẫn backend tương ứng. Không xóa thư mục hoặc thay nguyên module của người khác.
- Với bản đã có CP09, chỉ cần chép `backend/check_solver.py` và `backend/tests/test_m4_acceptance.py` để lên CP10. Giữ các tệp CP01–CP09.
- Ghi chú tiến độ và các hướng dẫn ghép nằm ở thư mục docs. Nếu bản nền mới hơn có tệp trùng tên đã được chỉnh sửa, so sánh và hợp nhất thay vì ghi đè mù.
- Không ghi đè frontend, M5/M6/M7 hoặc lean_proofs. Gói có một số tệp nối M8/M9 cần thiết cho M4; chú ý hợp nhất với các thay đổi API khác.
- Không thêm dependency runtime mới cho M4. Cài dependency hiện có của dự án trước khi chạy test.

Trong thư mục backend:
```powershell
python -m pip install -r requirements.txt -r requirements-nguoi2.txt
python -m pytest tests/test_m4_acceptance.py tests/test_check_solver.py tests/test_quadratic_api.py tests/test_multiquadratic.py -q
python -m pytest -q
python check_solver.py ../docs/examples/homogeneous.json
python check_solver.py ../docs/examples/nonhomogeneous.json
```

## 3. Giao diện nối module

- `POST /api/recurrence/solve`: công thức, LaTeX, các bước giải, kết quả kiểm tra số học (đối với tuyến tính); AUTO, CHARACTERISTIC_EQUATION, UNDETERMINED_COEFFICIENTS, MASTER_THEOREM, AKRA_BAZZI theo dạng truy hồi.
- `POST /api/recurrence/generating-function`: phân thức, các bước, formula có thể null nếu chưa tách được mẫu. Numeric khi đó chỉ xác nhận phân thức.
- `POST /api/recurrence/export?format=markdown|json`: báo cáo không mock.
- `POST /api/verification/lean`: dùng cùng kết quả bộ giải, không tự nhận chứng minh Lean từ kiểm tra số học.
- `LinearSolver().solve(request)`: hợp đồng thô method/steps/verification. Số hữu tỷ là chuỗi; số bậc hai là object {"a":"p/q","b":"p/q","d":int}, với d đã chuẩn hóa. Hằng số theo thứ tự n^0, n^1, ... cho mỗi nghiệm bội.
- M5 tiếp tục dùng API phân tích dãy và đầu vào M6 hiện có; khi nhận bản ghép mới, rà soát infer -> compute -> solve riêng. M7 cần đối chiếu công thức và điều kiện đầu với request, hỗ trợ phân số/giới hạn Lean theo phạm vi thực tế.

CP10: checker kiểm tra hệ số từ M1/M2, phương pháp, nghiệm và bội, tên/cơ sở hằng số, hệ điều kiện đầu, nghiệm riêng, công thức cuối; không gọi lại solve_linear. Các ca đầu ra bị sửa có chủ đích bị từ chối.

## 4. Giới hạn phải giữ trong báo cáo

- Không phải bộ giải đại số tổng quát: nhân tử bất khả quy bậc >=3 hoặc vượt giới hạn tách nghiệm vẫn chưa có công thức tường minh. Sturm chỉ chẩn đoán khoảng nghiệm thực; hàm sinh có thể còn phân thức hữu tỷ.
- Master/Akra–Bazzi áp dụng với dạng chi phí được hỗ trợ và giả thiết định lý; không phải công thức tường minh hay chứng minh Lean.
- Kiểm tra số học 100 số hạng không phải chứng minh hình thức; checker không chứng minh Lean. Lean thật, chứng minh mở rộng và kiểm thử N3/OEIS 500 dãy, mutation tự động, frontend tích hợp là đầu việc kiểm thử chung/chuyên biệt chưa nghiệm thu ở CP10.
- CP10 chốt lộ trình M4 trong giới hạn trên; chưa tuyên bố toàn dự án hoặc M5/M7 đã hoàn thiện.

## 5. Kết quả nghiệm thu CP10 (29/12/2026)

- 55/55 test liên quan, 20 test mới. Hai mẫu JSON cũ đều qua checker.
- Ghép sạch overlay trên baseline recursolver_ghep2.zip: 602/602 test backend đạt trong Python 3.12.16, 2 cảnh báo deprecation AnyIO/Starlette. Không có test lỗi.
- Toàn bộ mã Python trong bản ghép khớp từng byte với mã đã kiểm thử; không thay nội bộ M5/M6/M7, không sửa frontend.
- Gói cuối: 44 tệp gồm mã, test và hướng dẫn.

## Bổ sung sau CP10 — bản ghép M10

Xem `docs/M4_M10_TICH_HOP.md` cho hướng dẫn phiên bản mới. M4.zip hiện gồm cả bridge M10; gói CP10 cũ (602 test) là mốc lịch sử. Bản tổng hợp cuối đạt 617 test.
