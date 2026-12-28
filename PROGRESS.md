# RecurSolver – Tổng hợp tiến độ Phần 03

**Cập nhật:** 29/12/2026  
**Gói:** `recursolver_03_consolidated_M10_b3.zip`

## Đã tích hợp và xác nhận
- **M5 – Phân tích dãy:** API `/api/sequence/infer` và giao diện `SequenceAnalyzer`.
- **M6 – Tính số hạng:** API `/api/sequence/compute`, hỗ trợ AUTO/Fiduccia và benchmark.
- **M7 – Lean integration:** đã nối API và giao diện `LeanPanel`; trạng thái `unavailable` được trả về khi Lean không sẵn sàng.
- **M10_b3 – Giao diện/đóng gói:** trang chủ và biểu đồ hiệu năng hoạt động; biểu đồ M6 hiển thị đủ 7 mẫu; các Công cụ và Export Markdown/JSON hoạt động theo xác nhận của người dùng.
- **Backend tests:** 311/311 passed, có 1 warning.
- **Frontend:** đã cài dependency bằng `npm.cmd install` và chạy được.
- **TypeScript:** bỏ khai báo `maxOrder` không sử dụng trong `frontend/src/PerformanceChart.tsx`.

## Giới hạn đã biết
- Nghiệm tổng quát vẫn dùng **Mock Solver**, chưa phải kết quả từ solver thực.
- **Lean 4 chưa được xác minh bằng kiểm chứng thực tế**; không tuyên bố đã chứng minh hình thức.
- PDF export chưa được xác nhận/hoàn thiện.
- Các phần M1–M4 và tích hợp Master Theorem/Akra–Bazzi thuộc phạm vi công việc khác, chưa đánh dấu hoàn thành trong bản tổng hợp này.

## Việc tiếp theo
1. Thay Mock Solver bằng solver truy hồi thực, giữ nguyên API/schema và giao diện đang hoạt động.
2. Cài đặt/chạy Lean 4 thật, xác minh file sinh ra, chạy kiểm chứng và xử lý rõ các trạng thái `verified`, `failed`, `unavailable`.
3. Sau đó kiểm tra lại toàn bộ backend tests, frontend production build và smoke test.
4. Tách phần M1–M4/Master/Akra–Bazzi thành đầu việc tích hợp riêng, không ghi đè các phần M5–M10 đang ổn định.

## Quy tắc bảo toàn
- Giữ nguyên các module và test có trong gói tổng hợp Phần 03.
- Không xóa hoặc viết lại các phần đang hoạt động nếu chưa có lỗi tái hiện được.
- Không coi Mock Solver hoặc trạng thái Lean unavailable là kiểm chứng thành công.
