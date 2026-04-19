# TikTok Factory 5CH - TikTok Video Auto-Generator

## 📋 Giới thiệu
Dự án tự động tạo video TikTok từ ảnh, thêm subtitle, voiceover và upload lên TikTok.

## 🔑 Cấu hình API Keys

### Bước 1: Cập nhật SiliconFlow API Key
Mở file `config.json` trong thư mục này, thay `test-key` bằng SiliconFlow API key thật của anh Giang:

```json
{
  "FAL_KEY": "9140868c-8358-427d-8e73-c931f483b225:def1246b0bb577ebc8e1ad7eb335c26c",
  "SILICONFLOW_KEY": "sk-zcfgxkizlhtjhcvjlceumqfjicopyybactzzfjkozdoxsodn"
}
```

**Lưu ý:** SiliconFlow key nên có `sk-` prefix.

### Bước 2: Test API keys
Sau khi cung cấp key thật, chạy script test:

```bash
cd scripts
python3 create_test_video.py
```

### Bước 3: Tạo video tự động
Sau khi API keys hoạt động, chạy script tạo video:

```bash
python3 create_video.py
```

## 📁 Cấu trúc thư mục
```
tiktok-factory-5ch/
├── assets/           # Thư mục chứa assets video
│   ├── raw/          # Video thô
│   ├── final/        # Video đã xử lý
│   └── audio/        # Audio
├── scripts/          # Scripts xử lý
├── config.json       # API keys
└── README.md         # File này
```

## 🚀 Workflow
1. Generate image from prompt
2. Convert to video
3. Add subtitle + voiceover
4. Upload to TikTok

## 📝 Notes
- SiliconFlow key dùng để tạo video với model "tencent/hunyuan-video"
- FAL API dùng khi SiliconFlow không khả dụng
- Đợi anh Giang cung cấp key thật để test API hoạt động