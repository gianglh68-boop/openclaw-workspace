# TikTok Upload Guide

## Current Status
- **Channel:** https://www.tiktok.com/@tramymynguyen99
- **Scripts:** 
  - `upload_tiktok.py` - Upload script (need real API keys)
  - `mock_upload.py` - Mock upload for testing

## How to Upload Video

### Option 1: Use Real API (Recommended)
Wait for SiliconFlow API key to be fixed, then run:
```bash
python3 /Users/giangmy/.openclaw/workspace/projects/tiktok-factory-5ch/scripts/upload_tiktok.py
```

### Option 2: Manual Upload
1. Create video using script
2. Upload manually to: https://www.tiktok.com/upload
3. Add caption: "https://www.tiktok.com/@tramymynguyen99"

## Upload Requirements
- TikTok account linked to @tramymynguyen99
- Video file in `assets/final/` directory
- Selenium webdriver installed (for auto upload)

## Troubleshooting
- If upload fails, check TikTok account status
- Make sure video file exists before upload
- Use mock upload script for testing first