# 📋 Product Roadmap

> **Tài liệu:** 01_Roadmap.md  
> **Cập nhật:** 16/04/2026  
> **Phiên bản:** 1.0  

---

## 🎯 Tổng quan

Roadmap này mô tả lộ trình phát triển sản phẩm từ giai đoạn MVP đến quy mô lớn với tệp dữ liệu 1 tỷ email khách hàng Nhật Bản.

---

## 🗓️ Timeline & Các Giai đoạn

### Phase 1: MVP Launch (Tháng 1-2)
| Cột mốc | Mô tả | Ngày dự kiến |
|---------|-------|--------------|
| 🏢 **Hợp đồng Spa đầu tiên** | Ký kết hợp đồng đối tác spa đầu tiên | T1/2026 |
| 🔧 MVP v1.0 | Phiên bản tối thiểu khả dụng | Cuối T2/2026 |

### Phase 2: Monetization (Tháng 3-4)
| Cột mốc | Mô tả | Ngày dự kiến |
|---------|-------|--------------|
| 💳 **Hệ thống nạp Credit** | Triển khai hệ thống thanh toán & nạp tiền | T3/2026 |
| 💰 Revenue v1.0 | Bắt đầu ghi nhận doanh thu | T4/2026 |

### Phase 3: Scale Up (Tháng 5-6)
| Cột mốc | Mô tả | Ngày dự kiến |
|---------|-------|--------------|
| 📊 **Marketing Big Data** | Tích hợp tệp 1 tỷ email khách hàng Nhật | T5/2026 |
| 🚀 Go-to-Market | Chiến dịch marketing quy mô lớn | T6/2026 |

---

## 📊 Risk Matrix (Ma trận Rủi ro)

| ID | Rủi ro | Mức độ | Xác suất | Kế hoạch giảm thiểu | Owner |
|----|--------|--------|----------|---------------------|-------|
| R01 | ⚠️ **Gian lận tài khoản** | 🔴 Cao | Trung bình | - Giới hạn số dư tối đa/credit<br>- Xác thực KYC cho giao dịch lớn<br>- Hệ thống phát hiện bất thường (anomaly detection)<br>- Rate limiting & IP tracking | Security |
| R02 | 💸 **Chi phí GPU server** | 🔴 Cao | Cao | - Auto-scaling theo demand<br>- Sử dụng spot instances<br>- Tối ưu model (quantization, distillation)<br>- Budget alerting | DevOps |
| R03 | 📉 Chất lượng dữ liệu email | 🟡 Trung bình | Cao | - Data validation pipeline<br>- Deduplication & cleansing<br>- Compliance check (opt-in) | Data |
| R04 | 🏛️ Tuân thủ PDP/JIS | 🟡 Trung bình | Trung bình | - Legal review hợp đồng<br>- Privacy by design<br>- Audit log đầy đủ | Legal |

### Risk Legend
- 🔴 **Cao:** Cần hành động ngay lập tức
- 🟡 **Trung bình:** Theo dõi chặt chẽ
- 🟢 **Thấp:** Theo dõi định kỳ

---

## 🎪 Marketing Big Data - Chi tiết

### Tệp dữ liệu 1 tỷ email khách hàng Nhật Bản

| Thông số | Chi tiết |
|----------|----------|
| **Quy mô** | ~1 tỷ email |
| **Phân khúc** | Khách hàng tiềm năng ngành làm đẹp/spa |
| **Nguồn** | Aggregated từ các nguồn hợp pháp (opt-in) |
| **Mục đích** | Personalization, targeted campaigns, lookalike audiences |

### Kế hoạch triển khai

```
Quarter 1          Quarter 2
─────────────────────────────────────────────────────────
   │                    │
   │  Data              │   AI/ML Pipeline
   │  Ingestion ───────►│   ┌─────────────┐
   │  & Cleansing       │   │ Segmentation│
   │                    │   │   Model     │
   │                    │   └──────┬──────┘
   │                    │          ▼
   │                    │   ┌─────────────┐
   │                    │   │ Personalized│
   │                    └──►│   Content   │
   │                        │  Generation │
   │                        └──────┬──────┘
   │                               ▼
   │                        ┌─────────────┐
   │                        │   Campaign  │
   │                        │   Execution │
   │                        └─────────────┘
```

### Key Milestones - Marketing Big Data

| STT | Cột mốc | Deadline | Status |
|-----|---------|----------|--------|
| 1 | Hoàn tất data ingestion | T5/2026 | ⏳ Planned |
| 2 | Xây dựng segmentation model | T5/2026 | ⏳ Planned |
| 3 | A/B test với batch nhỏ | T6/2026 | ⏳ Planned |
| 4 | Full-scale deployment | T6/2026 | ⏳ Planned |

---

## 💳 Hệ thống nạp Credit - Kiến trúc

```
┌─────────────────────────────────────────────────────────────┐
│                      CREDIT SYSTEM                          │
├─────────────────────────────────────────────────────────────┤
│  Payment Gateway          Credit Wallet        Transaction │
│  ┌──────────────┐         ┌─────────────┐      ┌──────────┐│
│  │ Credit Card  │◄──────► │    Core     │◄────►│  Audit   ││
│  │   (Stripe)   │         │   Engine    │      │   Log    ││
│  └──────────────┘         └──────┬──────┘      └──────────┘│
│  ┌──────────────┐               │                           │
│  │  Bank Trans. │◄──────────────┘                           │
│  │   (VietQR)   │                                           │
│  └──────────────┘                                           │
│  ┌──────────────┐                                            │
│  │  E-Wallet    │                                            │
│  │(PayPay/Line) │                                            │
│  └──────────────┘                                            │
└─────────────────────────────────────────────────────────────┘
```

### Các tính năng chính
- ✅ **Multi-payment support:** Credit card, bank transfer, e-wallet
- ✅ **Real-time balance update:** Credit có hiệu lực ngay sau thanh toán
- ✅ **Fraud detection:** Rule-based + ML-based detection
- ✅ **Refund capability:** Hoàn credit nếu lỗi hệ thống

---

## 🏢 Hợp đồng Spa đầu tiên - Checklist

- [ ] Tìm kiếm & tiếp cận spa tiềm năng (5-10 leads)
- [ ] Demo sản phẩm & thuyết trình giá trị
- [ ] Thương thảo hợp đồng (phí commission, thời hạn)
- [ ] Review pháp lý & ký kết
- [ ] Onboarding & training nhân viên spa
- [ ] Soft launch & thu thập feedback

---

## 📈 Key Metrics (KPIs)

| Chỉ số | Target Q1 | Target Q2 |
|--------|-----------|-----------|
| Số spa đối tác | 3 | 15 |
| Users đăng ký | 500 | 5,000 |
| Credit nạp ($) | $1,000 | $50,000 |
| Doanh thu | $500 | $25,000 |
| Churn rate | <10% | <5% |

---

## 📝 Notes

- Risk R01 (Gian lận) cần ưu tiên triển khai trước khi mở hệ thống nạp credit
- Risk R02 (GPU cost) cần set budget alert tại $500/tháng
- Phase Marketing Big Data cần đảm bảo compliance với Japanese Personal Information Protection Commission (PPC)

---

*Last updated: 2026-04-16*
