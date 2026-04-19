# DevOps & Infrastructure Plan: Tóc Đẹp AI

## 1. Infrastructure (Hạ tầng)

**Cloud Provider:** AWS (Amazon Web Services).

### 1.1 Môi trường (Environments)
- **Staging:** Bản sao của Production dùng cho QA/QC test tính năng mới và model AI mới.
    - **iOS App:** Phân phối qua TestFlight (External Testers group). Kết nối tới Staging API.
    - **Web CMS:** `staging.admin.tocdepai.com`. Sử dụng database riêng (RDS Staging).
- **Production:** Nơi người dùng cuối truy cập. Đảm bảo tính ổn định (High Availability).
    - **iOS App:** Phân phối chính thức trên App Store. Kết nối tới Production API.
    - **Web CMS:** `admin.tocdepai.com`. Dùng database chính (RDS Production).

### 1.2 Các thành phần chính
- **Backend Services:** Amazon EKS (Kubernetes) hoặc AWS App Runner.
- **AI Model Serving:** Amazon SageMaker (Cloud-based AI), Core ML (On-device AI).
- **Email Marketing (Scale lớn):** AWS SES (Simple Email Service).
    - Cấu hình Dedicated IP để đảm bảo Deliverability.
    - Tích hợp SES Send Statistics với CloudWatch để theo dõi Bounce/Complaint rate.
    - Sử dụng Configuration Sets để theo dõi hiệu quả các chiến dịch email marketing lớn.
- **License Management:** License Key Server (Sentinel hoặc giải pháp Custom trên EC2).
    - Quản lý license thiết bị phần cứng (nếu có) hoặc các gói subscription đặc biệt.
    - API tích hợp kiểm tra valid/expired license định kỳ.
- **Storage:** Amazon S3 (Ảnh người dùng, video hướng dẫn, model weights).
- **Database:** Amazon RDS (PostgreSQL), Redis (Cache).

## 2. AI Model Management & Cost Monitoring

- **Versioning:** DVC (Data Version Control) kết hợp với Git.
- **Registry:** MLflow để theo dõi hiệu suất (Accuracy, Latency) và đánh dấu bản sẵn sàng cho Production.
- **Cost Monitoring (GPU/AI):**
    - Sử dụng **AWS Cost Explorer** với Tagging (`Project: Tóc Đẹp AI`, `Component: AI-Inference`).
    - Thiết lập **AWS Budgets** cảnh báo khi chi phí GPU (SageMaker/EC2 P-instances) vượt ngưỡng 80% ngân sách tháng.
    - Định kỳ review các Spot Instances cho training để tối ưu hóa chi phí.
- **Deployment:** A/B Testing, Canary Deployment.

## 3. CI/CD Pipeline

**Orchestration:** GitHub Actions.

### 3.1 Backend & AI
1. Code Push (develop/main).
2. Lint & Unit Test.
3. Build Docker Image -> Amazon ECR.
4. Deploy to Staging.
5. Manual Approval -> Deploy to Production.

### 3.2 iOS App
1. Build (GitHub Actions + Fastlane).
2. Code Signing (Fastlane Match).
3. Test (XCTest).
4. Deploy to TestFlight (Staging).
5. Deploy to App Store (Production).

## 4. Monitoring & Security
- **Logging:** CloudWatch.
- **Monitoring:** Prometheus & Grafana.
- **Security:** SonarQube (quét lỗi code), mã hóa dữ liệu trên S3.
