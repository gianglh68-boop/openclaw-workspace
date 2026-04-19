# System Architecture: Tóc Đẹp AI

## 1. High-Level Architecture

### 1.1 Hybrid AI Architecture
Hệ thống sử dụng kiến trúc **Hybrid AI** - kết hợp xử lý On-device (iPhone) và Cloud-based (Backend):

*   **Core ML (On-device):** Phân tích khuôn mặt/tóc cục bộ, trả kết quả ngay lập tức
*   **SDXL Cloud (Backend):** Xử lý Virtual Try-on nặng, tạo ảnh thử kiểu tóc chất lượng cao

### Data Flow:
1. **Input:** Camera/Thư viện ảnh -> iOS App.
2. **Analysis (Local):** Core ML phân tích khuôn mặt/tóc -> Gợi ý ngay lập tức.
3. **Simulation (Cloud):** Gửi Ảnh + Metadata lên AI Server -> Stable Diffusion xử lý "Virtual Try-on" -> Trả kết quả ảnh/video.
4. **Storage:** Lưu kết quả vào Supabase/S3.

### 1.2 Component Diagram
```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              CLIENT (iOS App)                               │
│  ┌─────────────────────────────────────────────────────────────────────────┐ │
│  │                     HYBRID AI ENGINE                                    │ │
│  │  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐              │ │
│  │  │  Core ML     │    │   ARKit      │    │   SDXL API   │              │ │
│  │  │  (On-device) │    │  (Local AR)  │    │   (Cloud)    │              │ │
│  │  └──────┬───────┘    └──────┬───────┘    └──────┬───────┘              │ │
│  └─────────┼───────────────────┼───────────────────┼──────────────────────┘ │
└────────────┼───────────────────┼───────────────────┼──────────────────────┘
             │                   │                   │
             │            ┌──────┴──────┐           │
             │            │             │           │
             ▼            ▼             ▼           ▼
        ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
        │   FASTAPI    │  │   BIG DATA   │  │   STORAGE    │
        │   BACKEND    │  │   LAYER      │  │              │
        └──────┬───────┘  └──────┬───────┘  └──────┬───────┘
               │                │                 │
               └────────────────┼─────────────────┘
                                │
        ┌───────────────────────┴───────────────────────┐
        │              SUPPORT SERVICES                   │
        │  ┌──────────┐ ┌──────────┐ ┌──────────┐        │
        │  │  Wallet  │ │  Fraud   │ │   CMS    │        │
        │  │  System  │ │ Detection│ │  Admin   │        │
        │  └──────────┘ └──────────┘ └──────────┘        │
        └───────────────────────────────────────────────
```

---

## 2. Tech Stack

### 2.1 Mobile Client (iOS)
| Layer | Technology | Purpose |
|-------|------------|---------|
| **Language** | Swift 6 | Modern Swift features, concurrency |
| **UI Framework** | SwiftUI (primary) + UIKit/Metal | Native iOS UI with Metal shaders |
| **Local AI** | Core ML + Vision Framework | Face landmarks, Hair segmentation |
| **AR/VR** | ARKit & RealityKit | Virtual Try-on, 3D hair guides |
| **Image Processing** | Core Image, Metal Performance Shaders | Real-time filters, segmentation |

### 2.2 Backend & AI Engine
| Layer | Technology | Purpose |
|-------|------------|---------|
| **API Framework** | FastAPI (Python) | High-performance async API |
| **Generative AI** | Stable Diffusion XL (SDXL) + ControlNet + IP-Adapter | Virtual try-on, hair generation |
| **Database** | Supabase (PostgreSQL) | Primary OLTP database |
| **Cache** | Redis | Session cache, rate limiting |
| **Message Queue** | Redis / RabbitMQ | Async task processing |

### 2.3 Big Data Infrastructure (1+ Billion Emails)
| Component | Technology | Purpose |
|-------------|------------|---------|
| **OLAP Database** | ClickHouse | High-performance analytics, email event storage |
| **Search Engine** | Elasticsearch | Full-text search, email indexing |
| **Data Pipeline** | Apache Kafka + Flink | Real-time data streaming |
| **Data Lake** | AWS S3 + Parquet | Cold storage, historical data |

---

## 3. Detail Modules

### 3.1 AI Face & Hair Analysis (On-device)
**Core ML Pipeline:**
```
Input Image → Vision API (Face Detection) → DeepLabV3 (Hair Segmentation)
                                                    ↓
                           ┌────────────────────────┼────────────────────────┐
                           ↓                        ↓                        ↓
                    Face Landmarks           Hair Mask              Face Geometry
                    (68 points)              (Binary Mask)          (Oval/Heart/Square/Round)
                           │                        │                        │
                           └────────────────────────┼────────────────────────┘
                                                    ↓
                                         Recommendation Engine
                                                    ↓
                                           [Suggested Hairstyles]
```

**Key Models:**
- **Vision Framework:** Face detection, landmarks
- **DeepLabV3:** Hair segmentation (trained on custom dataset)
- **MobileNetV3:** Face shape classification (4 classes)

### 3.2 Virtual Try-on (Hybrid)
**Cloud Pipeline (SDXL):**
```
User Photo + Target Style → IP-Adapter (Extract Hair Features)
                                    ↓
                           ControlNet (Canny + Depth Maps)
                                    ↓
                           SDXL Inpainting (Hair Region)
                                    ↓
                           Post-processing + Return Result
```

**Parameters:**
- **Guidance Scale:** 7-10
- **Steps:** 30-50 (DDIM)
- **ControlNet Strength:** 0.7-1.0

### 3.3 DIY Guide (AR Overlay)
**ARKit Integration:**
- `ARFaceAnchor` for face tracking
- Face mesh mapping for accurate positioning
- Step-by-step haircut instructions overlay

---

## 4. Big Data Design (1+ Billion Emails)

### 4.1 Data Flow Architecture
```
Email Events (Send/Open/Click) → Kafka → Flink Processing
                                          │
                    ┌─────────────────────┼─────────────────────┐
                    ↓                     ↓                     ↓
               ClickHouse           Elasticsearch            S3 (Cold)
            (Analytics DB)          (Search Index)       (Long-term Storage)
                    │                     │
                    └─────────────────────┘
                              ↓
                    Superset/Grafana Dashboards
```

### 4.2 ClickHouse Schema (Email Analytics)
```sql
CREATE TABLE email_events (
    event_id UUID,
    user_id UUID,
    email String,
    event_type Enum8('sent' = 1, 'delivered' = 2, 'opened' = 3, 'clicked' = 4, 'bounced' = 5, 'unsubscribed' = 6),
    template_id UInt32,
    campaign_id UInt32,
    timestamp DateTime64(3),
    geo_country LowCardinality(String),
    geo_city LowCardinality(String),
    device_type Enum8('mobile' = 1, 'desktop' = 2, 'tablet' = 3, 'other' = 0),
    client_type LowCardinality(String)
) ENGINE = MergeTree()
ORDER BY (timestamp, user_id)
PARTITION BY toYYYYMM(timestamp)
TTL toDateTime(timestamp) + INTERVAL 2 YEAR;
```

### 4.3 Elasticsearch Design
**Indices:**
- `email-content-{yyyy.mm}`: Email content indexing for search
- `user-profiles`: User metadata for segmentation
- `campaign-stats`: Aggregated campaign metrics

**Key Mappings:**
```json
{
  "email-content": {
    "properties": {
      "subject": { "type": "text", "analyzer": "standard" },
      "body": { "type": "text", "store": false },
      "sent_at": { "type": "date" },
      "user_id": { "type": "keyword" },
      "tags": { "type": "keyword" }
    }
  }
}
```

---

## 5. Wallet System (Excluding Credit)

### 5.1 Wallet Architecture
```
┌─────────────────────────────────────────────────────────────┐
│                     WALLET SYSTEM                           │
├───────────────────┬───────────────────┬─────────────────────┤
│   TRANSACTION     │   BALANCE         │   CURRENCY          │
│   ENGINE          │   MANAGER         │   ADAPTER           │
└─────────┬─────────┴─────────┬─────────┴──────────┬──────────┘
          │                   │                    │
          ▼                   ▼                    ▼
   ┌─────────────┐     ┌─────────────┐      ┌─────────────┐
   │ PostgreSql  │     │   Redis     │      │   External  │
   │ (Ledger)    │     │   (Cache)   │      │   APIs      │
   └─────────────┘     └─────────────┘      └─────────────┘
```

### 5.2 Core Entities
1. **Wallets:** Mỗi User ID gắn với một hoặc nhiều Wallet (VND, Point, Coupon).
2. **Ledger (Sổ cái):** Ghi nhận mọi giao dịch theo nguyên tắc `Double Entry`.
3. **Transaction Types:** `DEPOSIT`, `WITHDRAW`, `PAYMENT`, `REFUND`, `REWARD`.

### 5.3 Database Schema (PostgreSQL)
```sql
CREATE TABLE wallets (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL,
    currency_code VARCHAR(10) NOT NULL,
    balance DECIMAL(20, 2) DEFAULT 0,
    status VARCHAR(20) DEFAULT 'active', -- active, frozen, closed
    updated_at TIMESTAMP WITH TIME ZONE
);

CREATE TABLE ledger_entries (
    id UUID PRIMARY KEY,
    wallet_id UUID REFERENCES wallets(id),
    transaction_id UUID NOT NULL,
    amount DECIMAL(20, 2) NOT NULL, -- positive for credit, negative for debit
    type VARCHAR(50) NOT NULL,
    reference_id UUID,
    metadata JSONB,
    created_at TIMESTAMP WITH TIME ZONE
);
```

---

## 6. Fraud & Security Logic

### 6.1 Session & Access Security
*   **Session Limit:**
    - Giới hạn tối đa 3 thiết bị active cùng lúc cho một tài khoản.
    - Token (JWT) có thời hạn ngắn (30 phút) + Refresh Token.
    - Khi login thiết bị mới, gửi OTP hoặc cảnh báo email.
*   **Rate Limiting:**
    - Giới hạn 100 requests/phút cho User API.
    - Giới hạn 5 requests AI Try-on/phút.

### 6.2 Geo-monitoring & Fraud Detection
*   **Geo-Fencing:** Phát hiện "impossible travel" (Ví dụ: login tại Hà Nội và Tokyo cách nhau 30 phút).
*   **Device Fingerprinting:** Theo dõi Hardware ID, OS Version để phát hiện spam accounts.
*   **Wallet Fraud:**
    - Ngưỡng giao dịch bất thường (ví dụ: giao dịch > 10M VND cần duyệt).
    - Phát hiện nạp/rút tiền liên tục (Chống rửa tiền/gian lận thẻ).

---

## 7. Web CMS Admin Dashboard

### 7.1 Admin Functions
*   **User Management:** Quản lý thông tin user, khóa account, xem lịch sử try-on.
*   **AI Model Management:** Quản lý các version của SDXL/Core ML models, tham số generation.
*   **Big Data Analytics:** Xem dashboard thống kê email (Open Rate, Click Rate từ ClickHouse).
*   **Wallet Admin:** Kiểm tra lịch sử giao dịch, xử lý refund thủ công.
*   **Content CMS:** Quản lý danh mục kiểu tóc, bài viết hướng dẫn DIY.

### 7.2 CMS Tech Stack
*   **Frontend:** Next.js 14 (App Router).
*   **UI Library:** Shadcn UI + Tailwind CSS.
*   **Charts:** Recharts (vẽ biểu đồ từ ClickHouse data).
*   **Authentication:** NextAuth.js (Role-based: Super Admin, Moderator, Accountant).


---

## 9. Localization Strategy

### 9.1 Objective
Đảm bảo ứng dụng hỗ trợ đa ngôn ngữ (Tiếng Việt, Tiếng Anh, Tiếng Nhật) một cách linh hoạt. Tách biệt hoàn toàn nội dung hiển thị (UI Text) khỏi mã nguồn (Source Code) để việc thêm hoặc sửa đổi ngôn ngữ không đòi hỏi can thiệp vào Logic UI.

### 9.2 Implementation (iOS)
Hệ thống sử dụng các cơ chế tiêu chuẩn của Apple để quản lý tài nguyên ngôn ngữ:

*   **`Localizable.strings`:** Lưu trữ các cặp Key-Value cho văn bản tĩnh.
*   **`Localizable.stringsdict`:** Xử lý các trường hợp số nhiều (Pluralization) và các quy tắc ngôn ngữ phức tạp.
*   **Asset Catalogs:** Localize hình ảnh hoặc icon đặc thù cho từng quốc gia (nếu có).

### 9.3 Quy tắc phát triển (Development Rules)
1.  **Cấm Hardcode:** Tuyệt đối không viết trực tiếp chuỗi văn bản (String Literals) vào các View SwiftUI hoặc Logic code.
2.  **Sử dụng Key:** Tất cả các thành phần UI (Button, Label, Title, Alert, Notification) phải truy xuất thông qua Key.
    *   *SwiftUI:* `Text("home_screen_title")` hoặc `Text(LocalizedStringKey("home_screen_title"))`.
    *   *Logic:* `String(localized: "error_network_unavailable")`.
3.  **Cấu trúc Key (Naming Convention):** Sử dụng namespacing để dễ quản lý:
    *   `Common.[Action]` (Ví dụ: `Common.ok`, `Common.cancel`)
    *   `ScreenName.[Element]` (Ví dụ: `Home.welcome_message`, `Profile.edit_button`)
    *   `Error.[Code]` (Ví dụ: `Error.auth_failed`)

### 9.4 Workflow thêm ngôn ngữ mới
Để thêm một ngôn ngữ mới (ví dụ: Tiếng Pháp - `fr`):
1.  Thêm ngôn ngữ vào Project Settings trong Xcode.
2.  Xcode tự động tạo thư mục `fr.lproj`.
3.  Dịch các file `Localizable.strings` sang tiếng Pháp.
4.  **Kết quả:** Giao diện tự động cập nhật theo ngôn ngữ hệ thống của người dùng mà không cần sửa bất kỳ dòng code SwiftUI nào.

---

## 10. Key Performance Metrics (KPIs)
*   **Core ML Speed:** < 200ms cho phân tích mặt.
*   **SDXL Response:** < 10s cho Virtual Try-on.
*   **Big Data Latency:** < 1s cho truy vấn ClickHouse trên 1 tỷ bản ghi.
*   **Availability:** 99.9% Up-time.
