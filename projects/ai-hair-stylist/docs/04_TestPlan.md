# Test Plan: Tóc Đẹp AI

## 1. Mục tiêu kiểm thử
Đảm bảo ứng dụng "Tóc Đẹp AI" hoạt động ổn định, chính xác và an toàn, đặc biệt cho các tính năng AI và AR cốt lõi.

## 2. Phạm vi kiểm thử
- Functional Testing: AI Analysis, Recommendation, Virtual Try-on, DIY Guide, User Profile.
- Non-Functional Testing: Performance, Security, Usability.

## 3. Các kịch bản kiểm thử chính (Key Test Scenarios)

### 3.1. AI Phân tích khuôn mặt & tóc (TC-FACE)
*   **TC-FACE-001:** Nhận diện 7 hình dáng khuôn mặt chuẩn xác (Tròn, Vuông, Trái xoan, Dài, Kim cương, Tam giác, Trái tim).
    *   _Test Case:_ Chụp ảnh khuôn mặt với từng hình dáng khác nhau (ít nhất 5 ảnh mỗi loại).
    *   _Expected Result:_ Hệ thống nhận diện đúng hình dáng khuôn mặt với độ tin cậy >85%.
*   **TC-FACE-002:** Phân tích chất tóc (Thẳng, Sóng, Xoăn) và độ dày/mỏng.
    *   _Test Case:_ Chụp ảnh người có các loại tóc khác nhau (tóc thẳng mỏng, tóc xoăn dày, v.v.).
    *   _Expected Result:_ Hệ thống phân loại đúng chất tóc và độ dày.
*   **TC-FACE-003:** Xử lý ảnh đầu vào trong điều kiện bất lợi.
    *   _Test Case:_ Chụp ảnh thiếu sáng, quá sáng, mờ, chụp nghiêng, có phụ kiện (kính, mũ).
    *   _Expected Result:_ Hệ thống đưa ra cảnh báo hoặc vẫn xử lý được với độ chính xác chấp nhận được.

### 3.2. AR Mô phỏng kiểu tóc (TC-AR)
*   **TC-AR-001:** Áp dụng kiểu tóc ảo lên khuôn mặt qua camera live.
    *   _Test Case:_ Người dùng di chuyển đầu, xoay mặt trong chế độ AR Live.
    *   _Expected Result:_ Tóc ảo bám sát theo khuôn mặt, không bị lệch quá 5 pixel, FPS >= 15.
*   **TC-AR-002:** Thay đổi kích thước, vị trí, góc độ kiểu tóc ảo.
    *   _Test Case:_ Người dùng dùng cử chỉ để điều chỉnh kiểu tóc trên màn hình.
    *   _Expected Result:_ Kiểu tóc điều chỉnh mượt mà, đúng theo thao tác người dùng.
*   **TC-AR-003:** Thử nghiệm các màu nhuộm ảo.
    *   _Test Case:_ Áp dụng các màu nhuộm khác nhau lên kiểu tóc ảo.
    *   _Expected Result:_ Màu sắc thay đổi tự nhiên, không bị lem ra ngoài vùng tóc.
*   **TC-AR-004:** Chất lượng ảnh/video sau khi mô phỏng.
    *   _Test Case:_ Chụp ảnh/quay video kết quả Virtual Try-on.
    *   _Expected Result:_ Ảnh/video có độ phân giải cao, kiểu tóc hòa quyện tự nhiên với khuôn mặt.

### 3.3. Hiệu năng (NFR-PER)
*   **NFR-PER-001:** Thời gian phân tích khuôn mặt < 3 giây (trên iPhone 12+).
*   **NFR-PER-002:** Thời gian đề xuất kiểu tóc < 1 giây.
*   **NFR-PER-003:** FPS của chế độ AR Live >= 15fps.

### 3.4. Bảo mật & Quyền riêng tư (NFR-SEC)
*   **NFR-SEC-001:** Xử lý dữ liệu khuôn mặt On-device.
    *   _Test Case:_ Kiểm tra logs và network traffic khi phân tích ảnh.
    *   _Expected Result:_ Không có dữ liệu khuôn mặt thô được gửi lên server.
*   **NFR-SEC-002:** Yêu cầu quyền truy cập Camera/Photo Library rõ ràng.
    *   _Test Case:_ Lần đầu mở app, kiểm tra pop-up xin quyền.
    *   _Expected Result:_ Hiển thị thông báo giải thích lý do xin quyền.

### 3.5. Quản lý tài khoản & Thanh toán (TC-ACC)
*   **TC-ACC-001:** Đăng nhập qua SSO (LINE/Google).
    *   _Test Case:_ Đăng nhập lần đầu và các lần sau bằng tài khoản LINE/Google.
    *   _Expected Result:_ Đăng nhập thành công, đồng bộ đúng thông tin profile (tên, avatar).
*   **TC-ACC-002:** Kiểm soát đăng nhập đồng thời (Anti-multi-device).
    *   _Test Case:_ Đăng nhập tài khoản A trên máy 1, sau đó đăng nhập tài khoản A trên máy 2.
    *   _Expected Result:_ Máy 1 bị logout tự động hoặc hiển thị thông báo yêu cầu xác nhận ghi đè phiên đăng nhập.
*   **TC-ACC-003:** Khấu trừ Credit chính xác.
    *   _Test Case:_ Sử dụng tính năng cao cấp (ví dụ: Virtual Try-on Premium) tốn 10 credits. Kiểm tra số dư trước và sau khi dùng.
    *   _Expected Result:_ Số dư giảm đúng 10 credits, không bị trừ âm, không bị trừ trùng lặp khi nhấn nhanh nhiều lần.

### 3.6. Tính năng AI chuyên sâu (TC-AI-ADV)
*   **TC-AI-ADV-001:** Độ chính xác của tính năng "Check Hói".
    *   _Test Case:_ Chụp ảnh vùng trán/đỉnh đầu của người dùng (có hói và không hói ở các cấp độ Norwood khác nhau).
    *   _Expected Result:_ Nhận diện đúng vùng rụng tóc, phân loại cấp độ hói với sai số < 10% so với chuyên gia.
*   **TC-AI-ADV-002:** Ước tính thời gian cắt (Estimate thời gian cắt).
    *   _Test Case:_ Chọn một kiểu tóc phức tạp (ví dụ: Mullet layer) vs kiểu đơn giản (Buzz cut).
    *   _Expected Result:_ Hệ thống đưa ra thời gian ước tính hợp lý (ví dụ: 45p cho Mullet, 15p cho Buzz cut) dựa trên độ khó và lượng tóc cần xử lý.

### 3.7. Kiểm thử tải & Hệ thống Email (NFR-LOAD)
*   **NFR-LOAD-001:** Khả năng xử lý 1 tỷ email (Email System Scalability).
    *   _Test Case:_ Giả lập gửi/nhận và lưu trữ 1 tỷ bản ghi email thông báo/marketing trong DB.
    *   _Expected Result:_ Hệ thống không bị treo, truy vấn tìm kiếm email của user cụ thể trong 1 tỷ bản ghi vẫn đảm bảo latency < 500ms. Database được đánh index và phân mảnh (sharding) hợp lý.
