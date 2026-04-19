# CODING_RULES.md - Quy Tắc Phát Triển "Tóc Đẹp AI"

Dành cho toàn bộ đội ngũ phát triển (bao gồm AI Agents và Human Developers).

## 1. Single Source of Truth (SSOT)
*   **Không hard-code:** Tuyệt đối không để các giá trị cấu hình, chuỗi văn bản, màu sắc, hoặc thông số kỹ thuật rải rác trong code.
*   **Quản lý tập trung:** Sử dụng các file `Constants`, `Config` hoặc `.env`. Mọi thay đổi về thông số chỉ được thực hiện tại một nơi duy nhất.

## 2. Modular Design
*   **Atomic Logic:** Chia nhỏ logic thành các hàm (Utility functions) hoặc Component độc lập. Một hàm chỉ nên làm một việc và làm thật tốt (Single Responsibility).
*   **Reusability:** Nếu một đoạn logic xuất hiện từ 2 lần trở lên, phải được trích xuất thành Helper hoặc Hook dùng chung.

## 3. Consistency (Tính Nhất Quán)
*   **Style Guide:** Tuân thủ tuyệt đối quy tắc đặt tên (camelCase cho biến, PascalCase cho Components, SCREAMING_SNAKE_CASE cho hằng số).
*   **UI/UX:** Mọi màn hình phải kế thừa cùng một bộ CSS variables, Spacing (Ma concept) và Corner Radius (6px) đã định nghĩa trong Design System.

## 4. Dry Run & Verification
*   **Phân tích trước khi code:** Luôn dành 5-10 phút để đọc hiểu logic hiện tại trước khi thêm mới, tránh xung đột module.
*   **Self-Debug:** Sau khi hoàn thành, phải liệt kê:
    *   **Impact Analysis:** Những phần nào bị ảnh hưởng?
    *   **Edge Cases:** Xử lý thế nào khi data null, mạng chậm hoặc lỗi API?

## 5. Context-Aware Prompting (Dành cho AI)
*   Khi tạo Modal/Component mới: Phải tham khảo Base component hiện có để kế thừa Props và Style.
*   Sử dụng các hook đã định nghĩa sẵn (ví dụ: `useModal`, `useAuth`) thay vì viết logic đóng/mở riêng lẻ.

---
*Phê duyệt bởi: Anh Giang (Lê Hoàng Giang)*
*Thực thi bởi: Đệ & Team AI Stylist*
