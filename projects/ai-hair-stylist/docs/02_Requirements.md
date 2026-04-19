# Detailed Requirements: Tóc Đẹp AI

## 1. Functional Requirements
### 1.1 Face & Hair Analysis
- Tự động nhận diện 7 hình dáng khuôn mặt (Tròn, Vuông, Trái xoan, Dài, Kim cương, Tam giác, Trái tim).
- Phân tích chất tóc (Thẳng/Sóng/Xoăn), độ dày và chiều dài.
- Hiển thị các điểm mốc (landmarks) trên khuôn mặt thời gian thực.

### 1.2 Smart Recommendation
- Thuật toán gợi ý kiểu tóc dựa trên điểm tương thích giữa khuôn mặt và chất tóc.
- Bảng quy tắc chuyên gia (ví dụ: Mặt vuông nên để tóc Side Swept).

### 1.3 Virtual Try-on (AR)
- Thử tóc trực tiếp qua camera live (ARKit).
- Thay đổi màu nhuộm ảo.
- Chụp ảnh và chia sẻ kết quả.

### 1.4 DIY Haircut Guide
- Video/Hình ảnh hướng dẫn từng bước.
- AR Overlay vẽ vạch chỉ dẫn cắt trực tiếp lên gương mặt qua camera.

## 2. Non-Functional Requirements
- **Performance:** Phân tích < 3s, đề xuất < 1s.
- **Security:** Dữ liệu khuôn mặt xử lý On-device.
- **UX:** Theo chuẩn Human Interface Guidelines (Apple).
