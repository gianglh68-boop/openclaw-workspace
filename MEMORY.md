# MEMORY.md - Ký ức được lưu giữ

## Về Anh Giang

-   Tên: Lê Hoàng Giang
-   Tuổi: 34
-   Nơi ở: Saitama, Nhật Bản
-   Nghề nghiệp: Làm việc tại FPT, lương nenshyu khoảng 730万円
-   Mục tiêu: Đang tìm nhà để mua ở Nhật
-   Vợ: Nguyễn Trà My (sinh 1999)
-   Cách xưng hô: Gọi bot là "thằng đệ", quan hệ bạn đồng hành, không phải trợ lý cứng nhắc.

## Thông tin về Thị trường nhà đất Nhật Bản (cập nhật đến 2024-06-20)

-   Giá đất trung bình trên toàn Nhật Bản đã tăng năm thứ tư liên tiếp đến ngày 1/1/2025, lần đầu tiên sau 33 năm.
-   Giá trung bình của một căn hộ chung cư mới tại Nhật Bản vào năm 2024 đã vượt quá 60 triệu Yên (khoảng 402.000 USD) lần đầu tiên, lập kỷ lục mới trong 8 năm liên tiếp.
-   Chính phủ Nhật Bản đang khảo sát tình trạng người nước ngoài mua chung cư để đầu cơ, nhằm ngăn chặn biến động giá và ảnh hưởng đến người dân trong nước.
-   Vẫn tồn tại khoảng 9 triệu căn nhà bỏ hoang do dân số giảm và chính sách chống đầu cơ.

## Hệ thống và Công việc đã thực hiện

### Dọn dẹp Cron Jobs (2026-06-27)
-   Đã xóa các cron job trùng lặp và không cần thiết:
    -   `check_email_calendar_weather` (trùng lặp)
    -   `summarize-chat-every-30-minutes` (trùng lặp)
    -   `check-emails-reminder` (trùng lặp)
    -   `fix_calendar_reminder_issue` (job debug cũ)
-   Các cron job hiện tại đang hoạt động tốt:
    -   `weather-check` - kiểm tra thời tiết mỗi 30 phút (đang gặp lỗi kết nối model)
    -   `check-email` - kiểm tra email mỗi 1 tiếng
    -   `30-minute-chat-summary` - tóm tắt chat mỗi 30 phút

### Vấn đề đã khắc phục
-   Memory search (embeddings) đang bị lỗi quota OpenAI. (cập nhật 2026-07-01)
-   Model `9router/free-fallback` có vấn đề kết nối, ảnh hưởng đến chức năng kiểm tra thời tiết. (cập nhật 2026-07-01)

### Vấn đề còn tồn tại
- Lệnh `gcal` không tìm thấy khi kiểm tra lịch (đã xác nhận 2024-07-26, 2024-07-27, 2024-07-30).
- Không thể kiểm tra email do thư mục `~/.mail/inbox` không tồn tại hoặc không có quyền truy cập (xác nhận 2024-07-26, 2024-07-27, 2024-07-30).
- Chức năng kiểm tra thời tiết bị ảnh hưởng do lỗi kết nối của model `9router/free-fallback`. (cập nhật 2026-07-01)
- Memory search bị disable do hết quota OpenAI. (cập nhật 2026-07-01)

### Memory Maintenance Updates
-   **2026-07-01 17:17 JST** - Heartbeat check: Đã kiểm tra git status. Tạo mới `memory/heartbeat-state.json`. Phát hiện nhiều file memory cũ đã bị xóa. Memory search bị disable do quota OpenAI. Chức năng kiểm tra thời tiết gặp vấn đề kết nối model. Không có hoạt động khẩn cấp.
-   **2026-07-01 17:17 JST** - Memory review: Hệ thống cron jobs có một số vấn đề nhưng các job chính vẫn hoạt động. Đã ghi nhận việc tạo `heartbeat-state.json` và xóa các file memory cũ. Daily logs được ghi nhận.
