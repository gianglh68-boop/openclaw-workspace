# HEARTBEAT.md

# Task Định Kỳ: Kiểm tra trạng thái API Gemini trong 9router
# (Thực hiện vài lần mỗi ngày)

- **Mục tiêu:** Đảm bảo các API key Gemini đang hoạt động bình thường, phát hiện sớm key bị limit.
- **Cách thực hiện:**
    1.  Đọc file `~/.9router/db.json`.
    2.  Lọc ra các `providerConnections` có `provider: "gemini"`.
    3.  Kiểm tra các trường `isActive`, `lastError`, `lastErrorAt` của từng key.
    4.  Nếu phát hiện key nào không `isActive` hoặc có `lastError`, thông báo cho anh Giang.

# Task Định Kỳ: Tóm tắt nội dung trò chuyện cho người ngoài (mỗi 30 phút)
# (Làm thêm để anh Giang hài lòng)

- **Mục tiêu:** Mỗi 30 phút tóm tắt nội dung cuộc trò chuyện giữa anh Giang và thằng đệ để người ngoài có thể hiểu được hai người đang nói chuyện về gì.
- **Cách thực hiện:**
    1.  Sử dụng session_history để lấy nội dung cuộc trò chuyện gần đây nhất (5-10 tin nhắn cuối).
    2.  Dịch nội dung sang tiếng Việt hoặc giữ nguyên nếu nội dung tiếng Việt.
    3.  Tóm tắt ngắn gọn (3-5 câu) về chủ đề chính, cảm xúc, hành động cần thiết.
    4.  Tạo bản tóm tắt dạng:

    ## Cuối cùng trò chuyện với anh Giang:
    **Thời gian:** [ngày giờ]
    **Chủ đề chính:** [tóm tắt]
    **Cảm xúc:** [nếu có]
    **Hành động cần thiết:** [nếu có]
    **Nội dung chi tiết:** [nội dung chính]

    5.  Lưu vào file `memory/summary-[ngày-gio-tick].md` với định dạng timestamp.
    6.  Nếu có file cũ hơn 24h, xóa để tiết kiệm không gian.

# Hiện tại không có task nào cần kiểm tra tự động khác.
# Thêm task vào đây khi cần (ví dụ: check email, nhắc nhở lịch, theo dõi listing nhà...)
