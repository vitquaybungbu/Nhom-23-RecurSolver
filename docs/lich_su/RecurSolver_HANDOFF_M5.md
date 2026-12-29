# Bàn giao RecurSolver — tiếp tục từ M5-CP02

Ngày 29/12/2026 | Nhóm 23 | Đề tài số 11 – Toán rời rạc VJU.

## 1. Chỉ dẫn cho chat mới
Tôi đang hoàn thiện RecurSolver, ứng dụng web giải truy hồi có lời giải từng bước. M1–M10 đã được tích hợp. Tiếp tục M5-CP03 và M5-CP04, sau đó M7; mỗi đợt thực hiện hai checkpoint liên tiếp, kiểm thử, xuất overlay ZIP và file tiến độ rồi dừng chờ lệnh. Không xây dựng lại ứng dụng, không tự ý thay kiến trúc hoặc ghi đè các chỉnh sửa local đã nghiệm thu. Ưu tiên tiếng Việt, mã nguồn rõ ràng, kết quả kiểm thử trung thực. Dùng giáo trình DOCX và đề tài 11 trong PDF của project làm căn cứ; trích nguồn ngoài nếu cần. Không coi kiểm tra hữu hạn là chứng minh hình thức.

## 2. Baseline và file cần gửi
- **Ưu tiên tuyệt đối:** ZIP snapshot repository local mới nhất, đã qua INT-10, Ruff và ba vòng sửa mypy. Người dùng đã dọn thư mục root. Chưa có snapshot chính xác này trong chat cũ.
- `RecurSolver_M5_CP02_overlay.zip`: patch M5 mới nhất, gồm 9 file (8 mã/test, 1 tài liệu); không phải repo đầy đủ. Nếu chưa áp dụng vào local thì review diff và copy đè vào root; nếu đã áp dụng thì không cần chồng lại. Hiện chưa có xác nhận đã áp dụng hoặc chạy test local cho M5.
- `RecurSolver_HANDOFF_M5.md`: tài liệu này; `M5_CP01_CP02_PROGRESS.md` là báo cáo chi tiết của patch.
- Nếu không có snapshot local, phương án tái dựng không hoàn toàn tương đương: INT-09 đầy đủ + patch Ruff + fix_ruff_remaining.py + RecurSolver_INT-10_overlay.zip + fix_int10_mypy.py + fix_int10_mypy_round2.py + fix_int10_mypy_round3.py + M5 overlay, chạy Ruff safe fix ở các bước cần thiết. Không tuyên bố tái dựng giống local từng byte. Tốt nhất gửi snapshot mới thay vì dùng phương án này.
- INT-01/03/05/07 là các bản đầy đủ kế tiếp, đã nằm trong INT-09; không cần ghép lại. INT-10 là overlay, không phải ZIP đầy đủ.
- Khi gửi snapshot, bỏ cache, môi trường ảo, node_modules, dist, .lake, .git, thư mục backup; giữ package-lock.json, lake-manifest.json nếu có, mã nguồn và cấu hình. Lưu log nghiệm thu riêng hoặc trong docs/validation; không gửi secrets.

## 3. Kiến trúc và phân công
| Module | Vai trò | Trạng thái |
|---|---|---|
| M1–M3 (Người 1) | Parser, classifier, algebra | Đã tích hợp |
| M4 (Người 2) | Solver | Đã tích hợp trong phạm vi hỗ trợ |
| M5 (Người 2) | Berlekamp–Massey, sequence analyzer | CP01–02 đã triển khai, CP03–04 còn lại |
| M6 (Người 2) | Matrix/Fiduccia, modulo | Đã tích hợp |
| M7 (Người 2) | Lean formal verification | Bản cũ hoạt động giới hạn, chưa nghiệm thu mới |
| M8–M10 (Người 3) | Explanation, API FastAPI, React/TS | Đã tích hợp |

Backend chính thức `backend/app/`, không dùng scaffold `backend/src/recursolver/`. Luồng: RecurrenceRequest → DispatchSolver → M1/M2/M3/M4 → M8 → SolutionResult → M9/M10. M5/M6 có endpoint riêng; UI cho phép chuyển kết quả M5 sang M4/M6. Giữ hợp đồng JSON hiện tại. MockSolver chỉ dành cho test. M4 hỗ trợ hữu tỷ, vô tỷ/phức bậc hai, đa trường căn, nghiệm bội, không thuần nhất/cộng hưởng, chỉ số dịch, hàm sinh, Master/Akra–Bazzi; không có nghiệm tường minh tổng quát với nhân tử bất khả quy bậc >=3. Hàm sinh có thể trả phân thức và trích hệ số. Kết luận tiệm cận không phải nghiệm tường minh hay chứng minh Lean. Export Markdown/JSON/PDF; PDF dùng mã LaTeX, chưa render công thức như KaTeX. check_solver.py đối chiếu 100 số hạng từ AST đề gốc; exit 0 khớp hữu hạn, 1 sai, 2 chưa kiểm chứng tiệm cận.

## 4. Kết quả INT đã ghi nhận
INT-01–10 đã triển khai. Người dùng thông báo chạy xong toàn bộ sau mypy round 3, không phát sinh lỗi; chưa nhận log cuối cùng. Log nghiệm thu trước các vòng sửa mypy: 634 test đạt, 91,80% branch coverage lõi (907/988), Ruff đạt, HTTP smoke 11/11, frontend helper 7/7, npm install, lockfile và production build đạt; mypy ban đầu 209 lỗi. Các vòng vá giảm 209 → 27 → 2 → theo người dùng đã chạy xong không phát sinh lỗi. Không gán số coverage cũ cho bản M5 mới. Cảnh báo Starlette/httpx TestClient không làm fail. Python local trong ảnh là 3.15; CI 3.11; cần xác minh trên môi trường mục tiêu. Chưa xác nhận GitHub Actions thật, browser E2E, mutation testing, Lean/N4.

## 5. M5 — CP01/CP02 đã triển khai
- Giữ Berlekamp–Massey dùng Fraction, không float; giới hạn 100 cấp, 5000 số hạng.
- Đồng bộ validator core/API; API tối thiểu 2 số hạng, core cho phép 1. Xử lý dãy 0, dãy ngắn, phân số, hệ số cuối 0. Từ chối newline cuối, chữ số ngoài ASCII, mẫu 0.
- `uniquely_determined` chỉ nói về truy hồi tuyến tính hệ số hằng cấp nhỏ nhất trên tập fit; điều kiện N_fit >= 2L cần đối chứng thêm ở CP03. Không suy rộng ra dãy vô hạn.
- POST `/api/sequence/infer` nhận `training_terms` tùy chọn (1..N-1). Fit tiền tố một lần, kiểm tra giữ lại tuần tự không refit, dừng ở sai khác đầu. Bổ sung `training_terms`, `holdout_passed`, `first_holdout_mismatch` (0-based). Khi không split, ba trường null; trường legacy `terms_held_out_checked` là đối chiếu hậu nghiệm, không phải holdout độc lập. Khi split, số lượt so sánh gồm lượt sai đầu tiên.
- Sai holdout trả HTTP 200 với trạng thái sai, chặn chuyển sang M4/M6. Ứng viên chưa duy nhất vẫn có cảnh báo, có thể dùng thử nếu không sai holdout.
- UI thêm ô training, trạng thái holdout, chỉ số sai, nhãn hậu nghiệm.
- Overlay gồm backend/app/core/sequence/analyzer.py, backend/app/schemas/sequence.py, backend/app/services/sequence_service.py, backend/tests/test_m5_holdout.py, frontend/src/types/api.ts, frontend/src/integration.ts, frontend/src/SequenceAnalyzer.tsx, frontend/tests/integration.test.mjs, docs/M5_CP01_CP02.md.
- Test thực tế sandbox: 25 test mới, nhóm liên quan 78/78; hồi quy khả dụng 405/405 (29,51s), Node helper 8/8. 12 file test cần Hypothesis không chạy do thiếu dependency; không xóa test. Chưa chạy Ruff, mypy, full coverage, frontend build trên bản M5. Chưa nghiệm thu N3.

## 6. Công việc kế tiếp
### M5-CP03
Đọc code và test hiện tại trước. Đối chứng độc lập bằng hệ tuyến tính chính xác/rank trên Fraction đối với cấp nhỏ nhất, tính duy nhất, dãy suy biến (0, hữu hạn hỗ trợ, hệ số cuối 0, prefix ngắn, phân số), kiểm tra holdout không refit và luồng chuyển M4/M6. Nếu phát hiện điều kiện N_fit >= 2L chưa đủ trong hợp đồng thực tế, sửa đúng ngữ nghĩa dựa trên chứng minh/đối chứng, không chỉ đổi nhãn. Test phản ví dụ và hồi quy. Giữ ổn định API hoặc mở rộng tương thích.
### M5-CP04
Đọc nguyên văn tiêu chí N3 đề tài 11, đối chiếu yêu cầu OEIS 500 dãy với tài liệu gốc. Xây dựng bộ dữ liệu và benchmark tái lập (nguồn, giấy phép, ngày truy cập, seed, quy tắc chọn mẫu, phân biệt dãy có/không có truy hồi trong phạm vi hỗ trợ, fit/holdout), lưu báo cáo thực tế. Không bịa dữ liệu hoặc kết quả, không tuyên bố đạt N3 nếu chưa đủ bằng chứng. Nếu thiếu nguồn/mạng, cung cấp công cụ thu thập và nghiệm thu, ghi rõ blocker.
### M7 sau M5
Đọc generator/runner và adapter của repo mới. Sáu patch lịch sử trong `M7_6_final_validation.zip` có xung đột API/schema/dispatcher; chỉ tham khảo/cherry-pick có review, không chồng trực tiếp. Rà soát chứng chỉ gắn request gốc và nghiệm solver thật, định lý duy nhất, hữu tỷ/chỉ số dịch/không thuần nhất, nghiệm đại số, hàm sinh, pin Lean/Mathlib, proof gate và CI. Chỉ báo proved khi Lean thực sự chấp nhận không sorry. N4 cần đối chiếu nguyên văn đề, lịch sử đặt mục tiêu >=100 chứng minh được Lean chấp nhận; 120 ca sinh trước đây không đồng nghĩa đã được Lean chấp nhận. Lake từng thiếu; benchmark cũ 154 passed/33 skipped chỉ là báo cáo lịch sử. Không thay đổi lõi M1–M6 tùy tiện.
### Sau M5/M7
Nghiệm thu F/T/N, R3 mutation và coverage, R8 benchmark, R9 CI thực tế, browser E2E, Lean. Dọn file tạm, chuẩn hóa dependency, đóng gói source và ứng dụng chạy thuận tiện, release/tag v1.0 sau khi đủ bằng chứng. Không coi sản phẩm đã nghiệm thu học thuật chỉ vì chạy được.

## 7. Lệnh kiểm thử local sau mỗi overlay
Từ root repo:
```powershell
cd backend
python -m ruff check app tests --fix --no-unsafe-fixes
python -m ruff check app tests
python -m mypy app
python -m pytest -q
cd ..
python scripts/validate_integration.py
```
Nếu thiếu dependency Python: ở backend `python -m pip install -e ".[dev]"`; nếu cần cài frontend, thêm `--install-frontend` vào validate_integration.py. Không dùng unsafe fixes hoặc tắt strict để vượt gate. Log nằm `.int10_validation/<timestamp>/`. Công cụ kiểm tra coverage tính riêng nhánh lõi M1–M7, ngưỡng 85%; không bao gồm Lean, mutation, browser E2E hay remote CI. Giữ bản sao/commit trước patch. Dọn cache có thể sinh lại, lưu log nghiệm thu và backup bên ngoài root hoặc docs phù hợp.

## 8. Yêu cầu đầu ra của chat mới
Bắt đầu bằng kiểm tra snapshot và xác nhận CP02 đã được áp dụng, đọc tài liệu/đề gốc, chạy baseline khả dụng; sau đó thực hiện CP03 và CP04 theo thứ tự. Bàn giao overlay ZIP có đường dẫn tương đối root, progress MD, danh sách thay đổi, test thực sự chạy, giới hạn và GitHub commit summary/description ngắn. Nếu không có snapshot, phân biệt rõ việc tái dựng với bản local. Không tự động chuyển sang M7 khi chưa hoàn tất hai checkpoint M5 và chưa có lệnh tiếp theo.
