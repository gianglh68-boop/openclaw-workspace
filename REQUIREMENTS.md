# AI Style Assistant / Tóc Đẹp AI - Yêu cầu dự án

## 1. Giới thiệu

Đây là tài liệu yêu cầu ban đầu cho ứng dụng di động iOS "AI Style Assistant" (tên tiếng Việt: Tóc Đẹp AI). Ứng dụng này sẽ sử dụng trí tuệ nhân tạo để phân tích khuôn mặt và tình trạng tóc của người dùng, từ đó đề xuất các kiểu tóc phù hợp và cung cấp hướng dẫn cắt/tạo kiểu chi tiết.

## 2. Mục tiêu

*   Cung cấp trải nghiệm cá nhân hóa cho người dùng trong việc lựa chọn và tạo kiểu tóc.
*   Đơn giản hóa quy trình tự cắt/tạo kiểu tóc tại nhà với hướng dẫn trực quan.
*   Tạo ra một cộng đồng chia sẻ các kiểu tóc và trải nghiệm làm đẹp.

## 3. Các tính năng chính (Core Features)

### 3.1. Phân tích khuôn mặt và tóc bằng AI (AI-powered Face & Hair Analysis)
*   **Nhận diện hình dáng khuôn mặt:**
    *   Xác định chính xác các hình dáng khuôn mặt phổ biến: Tròn (Round), Vuông (Square), Trái xoan (Oval), Dài (Long), Kim cương (Diamond), Tam giác (Triangle), Trái tim (Heart).
    *   Sử dụng hình ảnh chụp từ camera hoặc ảnh có sẵn trong thư viện.
*   **Đo tỷ lệ khuôn mặt:**
    *   Phân tích các vùng trán, mũi, cằm để đưa ra các chỉ số về tỷ lệ.
*   **Phân tích tình trạng tóc:**
    *   Nhận diện chất tóc: Thẳng (Straight), Lượn sóng (Wavy), Xoăn (Curly).
    *   Đánh giá độ dày của tóc: Mỏng, Trung bình, Dày.
    *   Xác định chiều dài tóc (ngắn, lỡ, dài).
    *   Nhận diện màu sắc tóc cơ bản.

### 3.2. Đề xuất kiểu tóc thông minh (Smart Haircut Recommendation)
*   **Gợi ý cá nhân hóa:** Dựa trên kết quả phân tích khuôn mặt và tóc, AI sẽ đề xuất các kiểu tóc nam/nữ phù hợp nhất.
*   **Bộ lọc kiểu tóc:** Cho phép người dùng lọc kiểu tóc theo: Chiều dài, chất tóc, màu sắc, phong cách (cổ điển, hiện đại, cá tính...). 
*   **Mô phỏng kiểu tóc (Virtual Try-on):** 
    *   Sử dụng công nghệ AR/AI để mô phỏng các kiểu tóc được đề xuất trực tiếp trên khuôn mặt của người dùng (qua ảnh tĩnh hoặc camera live).
    *   Người dùng có thể xoay, phóng to/thu nhỏ để xem các góc độ khác nhau.

### 3.3. Hướng dẫn cắt và tạo kiểu tóc (DIY Haircut & Styling Guide)
*   **Hướng dẫn từng bước (Step-by-step Tutorials):**
    *   Cung cấp các video hoặc chuỗi hình ảnh kèm mô tả chi tiết cho từng thao tác cắt/tạo kiểu.
    *   Phân chia rõ ràng các phần: Cắt hai bên (sides), phần gáy (nape), phần đỉnh (top), tinh chỉnh (trimming), tạo kiểu (styling).
*   **Danh sách dụng cụ:** Đề xuất các dụng cụ cần thiết cho từng kiểu tóc.
*   **Lời khuyên:** Cung cấp các mẹo và lưu ý khi tự cắt/tạo kiểu tóc.

### 3.4. Quản lý và Chia sẻ (Management & Sharing)
*   **Lưu kiểu tóc yêu thích:** Người dùng có thể lưu lại các kiểu tóc đã thử, kiểu tóc mong muốn.
*   **Thư viện cá nhân:** Quản lý các ảnh mô phỏng đã chụp.
*   **Chia sẻ mạng xã hội:** Dễ dàng chia sẻ kết quả mô phỏng hoặc kiểu tóc yêu thích lên các nền tảng mạng xã hội.

## 4. Công nghệ dự kiến

*   **AI/ML:**
    *   Computer Vision (OpenCV, Core ML, TensorFlow Lite).
    *   Mô hình Deep Learning cho nhận diện khuôn mặt và đặc điểm tóc.
    *   Generative AI cho tính năng mô phỏng kiểu tóc nâng cao (tạo ra kiểu tóc mới trên ảnh).
*   **Mobile Development:**
    *   Nền tảng: iOS (Swift, SwiftUI/UIKit).
    *   AR/VR: ARKit (cho Virtual Try-on).
*   **Backend (tùy chọn):** Để lưu trữ dữ liệu người dùng, thư viện kiểu tóc, mô hình AI (nếu cần xử lý phức tạp trên cloud).

## 5. Các yêu cầu phi chức năng (Non-Functional Requirements)

*   **Hiệu suất:** Ứng dụng phải nhanh, mượt mà, thời gian xử lý ảnh dưới X giây (cần định nghĩa cụ thể sau).
*   **Bảo mật:** Đảm bảo an toàn thông tin cá nhân và hình ảnh của người dùng.
*   **UI/UX:** Giao diện thân thiện, dễ sử dụng, hiện đại và trực quan.
*   **Khả năng mở rộng:** Dễ dàng bổ sung thêm kiểu tóc, tính năng mới trong tương lai.
*   **Khả năng tương thích:** Hỗ trợ các phiên bản iOS và thiết bị iPhone/iPad mới nhất.

## 6. Lộ trình phát triển sơ bộ

1.  **Giai đoạn 1 (MVP - Minimum Viable Product):** Tập trung vào phân tích khuôn mặt cơ bản, đề xuất kiểu tóc và thư viện ảnh tĩnh.
2.  **Giai đoạn 2:** Phát triển tính năng Virtual Try-on (AR/AI).
3.  **Giai đoạn 3:** Xây dựng tính năng hướng dẫn cắt/tạo kiểu chi tiết (video, AR overlay).
4.  **Giai đoạn 4:** Mở rộng thư viện, tính năng cộng đồng, cá nhân hóa sâu hơn.

