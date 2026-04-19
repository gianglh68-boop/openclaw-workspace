# TikTok Factory Optimized Workflow (v2)

## 1. Phân cấp chất lượng (Content Tiering)
- **Tier 1 (Premium):** Kịch bản tâm huyết, ElevenLabs Voice, Runway Gen-3 Video. (Dành cho video triệu view).
- **Tier 2 (Mass):** Tin tức hàng ngày, Edge-TTS (Free), Flux -> Luma/Kling Video. (Dành cho việc phủ kênh).

## 2. Quy trình sản xuất (Pipeline)
1. **Input:** RSS/X/Trending (Dùng Gemini Flash để xử lý cho rẻ).
2. **Scripting:** Viết kịch bản song ngữ Việt - Nhật (Subtitle & Voiceover).
3. **Visual Gen:** Flux.1 [schnell] tạo Storyboard -> Duyệt -> Luma/Kling render video.
4. **Assembly:** MoviePy ghép Audio (Edge-TTS/11Labs) + Video + Sub.
5. **Distribution:** Upload qua Proxy Nhật Bản (Saitama/Tokyo) để an toàn tài khoản.

## 3. Quản lý Assets & Môi trường Anti-Detect
- Local Storage: projects/tiktok-factory-5ch/assets/
- **Môi trường Anti-Detect:** Sử dụng AdsPower/Dolphin{anty}/GoLogin để tạo các profile trình duyệt độc lập.
- **Proxy:** Yêu cầu Proxy Nhật sạch (Residential/SOCKS5) gán riêng cho từng profile.

## 4. Fallback Strategy khi FAL API hết hạn
Nếu FAL API key hết tiền hoặc bị lock:
1. **SiliconFlow** sẽ được dùng làm fallback với model "tencent/hunyuan-video".
2. SiliconFlow key được lưu trong `config.json` với key name `SILICONFLOW_KEY`.
3. Script `siliconflow_test.py` được dùng để test hoạt động của API.

---
*Cập nhật: 2026-04-17 bởi Đệ AI.*