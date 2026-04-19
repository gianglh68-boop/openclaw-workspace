# Test Plan - AI Style Assistant / Tóc Đẹp AI

## Tổng quan

| Mục | Chi tiết |
|-----|----------|
| **Dự án** | AI Style Assistant / Tóc Đẹp AI |
| **Nền tảng** | iOS (iPhone/iPad) |
| **Ngôn ngữ** | Swift, SwiftUI/UIKit |
| **Ngày lập** | 2025-04-16 |
| **Phiên bản** | 1.0 |

---

## I. Test Scenarios - Tính năng AI Phân tích Khuôn mặt

### TC-FACE-001: Nhận diện hình dáng khuôn mặt

| ID | Test Case | Đầu vào | Kết quả mong đợi | Mức độ ưu tiên |
|----|-----------|---------|------------------|----------------|
| F001 | Nhận diện khuôn mặt tròn | Ảnh khuôn mặt tròn | Hệ thống trả về "Round" | High |
| F002 | Nhận diện khuôn mặt vuông | Ảnh khuôn mặt vuông | Hệ thống trả về "Square" | High |
| F003 | Nhận diện khuôn mặt trái xoan | Ảnh khuôn mặt trái xoan | Hệ thống trả về "Oval" | High |
| F004 | Nhận diện khuôn mặt dài | Ảnh khuôn mặt dài | Hệ thống trả về "Long" | High |
| F005 | Nhận diện khuôn mặt kim cương | Ảnh khuôn mặt kim cương | Hệ thống trả về "Diamond" | High |
| F006 | Nhận diện khuôn mặt tam giác | Ảnh khuôn mặt tam giác | Hệ thống trả về "Triangle" | Medium |
| F007 | Nhận diện khuôn mặt trái tim | Ảnh khuôn mặt trái tim | Hệ thống trả về "Heart" | Medium |
| F008 | Không nhận diện được khuôn mặt | Ảnh không có khuôn mặt | Hiển thị lỗi "Không phát hiện khuôn mặt" | High |
| F009 | Nhiều khuôn mặt trong ảnh | Ảnh có 2+ người | Phát hiện và cho phép chọn khuôn mặt | Medium |

### TC-FACE-002: Đo tỷ lệ khuôn mặt

| ID | Test Case | Đầu vào | Kết quả mong đợi | Mức độ ưu tiên |
|----|-----------|---------|------------------|----------------|
| F010 | Phân tích vùng trán | Ảnh chụp thẳng khuôn mặt | Trả về chỉ số % vùng trán | High |
| F011 | Phân tích vùng mũi/cằm | Ảnh chụp thẳng khuôn mặt | Trả về chỉ số % vùng mũi, cằm | High |
| F012 | Tính tỷ lệ vàng khuôn mặt | Dữ liệu các vùng | Tính và hiển thị tỷ lệ chuẩn | Medium |
| F013 | Ảnh chụp nghiêng | Ảnh profile 45 độ | Hệ thống yêu cầu ảnh thẳng | Medium |

### TC-FACE-003: Phân tích tình trạng tóc

| ID | Test Case | Đầu vào | Kết quả mong đợi | Mức độ ưu tiên |
|----|-----------|---------|------------------|----------------|
| F014 | Nhận diện tóc thẳng | Ảnh tóc thẳng | Trả về "Straight" | High |
| F015 | Nhận diện tóc lượn sóng | Ảnh tóc lượn sóng | Trả về "Wavy" | High |
| F016 | Nhận diện tóc xoăn | Ảnh tóc xoăn | Trả về "Curly" | High |
| F017 | Đánh giá độ dày tóc mỏng | Ảnh tóc mỏng | Trả về "Mỏng" | Medium |
| F018 | Đánh giá độ dày tóc trung bình | Ảnh tóc trung bình | Trả về "Trung bình" | Medium |
| F019 | Đánh giá độ dày tóc dày | Ảnh tóc dày | Trả về "Dày" | Medium |
| F020 | Xác định chiều dài tóc ngắn | Ảnh tóc ngắn | Trả về "Ngắn" | High |
| F021 | Xác định chiều dài tóc lỡ | Ảnh tóc lỡ | Trả về "Lỡ" | High |
| F022 | Xác định chiều dài tóc dài | Ảnh tóc dài | Trả về "Dài" | High |
| F023 | Nhận diện màu tóc cơ bản | Ảnh tóc màu | Phát hiện màu chính xác | Medium |
| F024 | Tóc bị che (mũ, khăn…) | Ảnh tóc bị che | Hiển thị cảnh báo tóc không đủ hiển thị | Medium |

### TC-FACE-004: Nguồn ảnh đầu vào

| ID | Test Case | Đầu vào | Kết quả mong đợi | Mức độ ưu tiên |
|----|-----------|---------|------------------|----------------|
| F025 | Chụp từ camera trước | Camera selfie | Phân tích thành công | High |
| F026 | Chụp từ camera sau | Camera chính | Phân tích thành công | High |
| F027 | Chọn ảnh từ thư viện | Ảnh PNG/JPEG | Phân tích thành công | High |
| F028 | Ảnh HEIC từ thư viện | Ảnh HEIC | Chuyển đổi và phân tích thành công | Medium |
| F029 | Ảnh độ phân giải thấp | Ảnh < 500px | Cảnh báo chất lượng ảnh không đủ | Medium |
| F030 | Ảnh quá tối | Ảnh thiếu sáng | Cảnh báo ánh sáng không đủ | Medium |
| F031 | Ảnh quá sáng | Ảnh cháy sáng | Cảnh báo quá phơi sáng | Medium |

---

## II. Test Scenarios - Tính năng AR Mô phỏng Tóc

### TC-AR-001: Mô phỏng kiểu tóc cơ bản

| ID | Test Case | Đầu vào | Kết quả mong đợi | Mức độ ưu tiên |
|----|-----------|---------|------------------|----------------|
| AR001 | Mô phỏng kiểu tóc nam cơ bản | Ảnh khuôn mặt nam | Hiển thị kiểu tóc nam phù hợp | High |
| AR002 | Mô phỏng kiểu tóc nữ cơ bản | Ảnh khuôn mặt nữ | Hiển thị kiểu tóc nữ phù hợp | High |
| AR003 | Ánh xạ tóc theo khung mặt | Ảnh có khuôn mặt | Tóc "dín" đúng vị trí trên đầu | High |
| AR004 | Xử lý khi xoay đầu | Xoay đầu trái/phải | Tóc di chuyển theo chuyển động đầu | High |
| AR005 | Xử lý khi nghiêng đầu | Nghiêng đầu lên/xuống | Tóc điều chỉnh theo góc nhìn | High |

### TC-AR-002: Điều chỉnh và xem trước

| ID | Test Case | Đầu vào | Kết quả mong đợi | Mức độ ưu tiên |
|----|-----------|---------|------------------|----------------|
| AR006 | Phóng to kiểu tóc | Thao tác pinch zoom | Kiểu tóc phóng to đúng tỷ lệ | Medium |
| AR007 | Thu nhỏ kiểu tóc | Thao tác pinch zoom | Kiểu tóc thu nhỏ đúng tỷ lệ | Medium |
| AR008 | Xoay mô phỏng | Vuốt trái/phải | Xem kiểu tóc từ các góc khác nhau | High |
| AR009 | Lướt qua các kiểu tóc | Swipe carousel | Chuyển đổi kiểu tóc mượt mà | High |
| AR010 | Áp dụng bộ lọc chiều dài | Chọn filter "Ngắn" | Chỉ hiển thị tóc ngắn | Medium |
| AR011 | Áp dụng bộ lọc chất tóc | Chọn filter "Wavy" | Chỉ hiển thị tóc lượn sóng | Medium |
| AR012 | Áp dụng bộ lọc phong cách | Chọn filter "Hiện đại" | Chỉ hiển thị tóc hiện đại | Medium |

### TC-AR-003: Mô phỏng với camera live

| ID | Test Case | Đầu vào | Kết quả mong đợi | Mức độ ưu tiên |
|----|-----------|---------|------------------|----------------|
| AR013 | AR real-time với camera trước | Camera selfie | Tóc hiển thị đồng bộ với chuyển động | High |
| AR014 | Tracking khuôn mặt khi di chuyển | Di chuyển trong khung hình | Tóc theo sát khuôn mặt | High |
| AR015 | Tracking khi có nhiều người | 2+ người trong khung | Áp dụng cho người được chọn | Medium |
| AR016 | Tracking khi che một phần mặt | Che mắt/tay | Xử lý gracefully, không crash | Medium |

### TC-AR-004: Tính năng lưu và chia sẻ

| ID | Test Case | Đầu vào | Kết quả mong đợi | Mức độ ưu tiên |
|----|-----------|---------|------------------|----------------|
| AR017 | Chụp ảnh mô phỏng | Nhấn nút chụp | Lưu ảnh vào thư viện ứng dụng | High |
| AR018 | Lưu vào thư viện cá nhân | Nhấn "Lưu" | Ảnh xuất hiện trong My Styles | High |
| AR019 | Chia sẻ lên Instagram | Nhấn Share > Instagram | Mở Instagram với ảnh đính kèm | Medium |
| AR020 | Chia sẻ lên Facebook | Nhấn Share > Facebook | Mở Facebook share dialog | Medium |
| AR021 | Xuất ảnh độ phân giải cao | Nhấn "Lưu HD" | Ảnh được lưu với độ nét cao | Medium |
| AR022 | So sánh trước/sau | Nhấn "So sánh" | Hiển thị ảnh gốc và ảnh AR | Low |

---

## III. Test Categories Khác

### TC-NFR-001: Non-Functional Requirements

| ID | Test Case | Tiêu chí | Kết quả mong đợi |
|----|-----------|----------|------------------|
| NFR001 | Thời gian xử lý AI | < 3 giây | Phân tích khuôn mặt hoàn tất |
| NFR002 | Thời gian áp dụng AR | < 2 giây | Kiểu tóc xuất hiện trên mặt |
| NFR003 | FPS với AR | > 30 FPS | Camera AR mượt mà |
| NFR004 | Sử dụng RAM | < 500MB | Không gây crash do memory |
| NFR005 | Pin tiêu thụ | < 10%/15 phút | Không quá tốn pin |

### TC-SEC-001: Security & Privacy

| ID | Test Case | Mô tả | Kết quả mong đợi |
|----|-----------|-------|------------------|
| SEC001 | Quyền truy cập Camera | Lần đầu mở app | Hiển thị popup xin quyền |
| SEC002 | Quyền truy cập Thư viện | Khi chọn "Chọn ảnh" | Hiển thị popup xin quyền |
| SEC003 | Lưu trữ an toàn | Ảnh người dùng | Mã hóa data local |
| SEC004 | Xóa dữ liệu | Yêu cầu xóa account | Xóa toàn bộ ảnh và phân tích |

### TC-UI-001: UI/UX Testing

| ID | Test Case | Mô tả | Kết quả mong đợi |
|----|-----------|-------|------------------|
| UI001 | Dark mode | Bật chế độ tối | Giao diện điều chỉnh phù hợp |
| UI002 | Dynamic Type | Thay đổi font size | Text tự động resize |
| UI003 | iPhone SE | Test trên màn hình nhỏ | Layout không bị cắt |