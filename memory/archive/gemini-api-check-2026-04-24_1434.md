## Báo cáo kiểm tra API Gemini - 2026-04-24 14:34

### Tình trạng các API key Gemini:

**❌ Key có lỗi:**

1. **gemini_api_new_2** (priority 2)
   - errorCode: 403
   - lastError: "[403]: Your project has been denied access. Please contact support."
   - lastErrorAt: 2026-04-24T04:14:51.167Z

2. **gemini_api_new** (priority 3)
   - errorCode: 429
   - lastError: "[429]: You exceeded your current quota, please check your plan and billing details."
   - lastErrorAt: 2026-04-24T04:14:51.670Z

3. **gemini_api5** (priority 6)
   - errorCode: 429
   - lastError: "[429]: Resource has been exhausted (e.g. check quota)."
   - lastErrorAt: 2026-04-24T04:01:49.218Z

4. **gemini_api_3** (priority 7)
   - errorCode: 429
   - lastError: "[429]: Resource has been exhausted (e.g. check quota)."
   - lastErrorAt: 2026-04-24T04:01:46.426Z

5. **gemini_api_4** (priority 8)
   - errorCode: 429
   - lastError: "[429]: Resource has been exhausted (e.g. check quota)."
   - lastErrorAt: 2026-04-24T04:01:49.935Z

**⚠️ Key có errorCode nhưng không có lastError:**

6. **legiangleduc** (priority 1)
   - errorCode: 429
   - lastError: null
   - lastErrorAt: null

7. **lechanvaila** (priority 4)
   - errorCode: 429
   - lastError: null
   - lastErrorAt: null

8. **lesoniya30** (priority 5)
   - errorCode: 429
   - lastError: null
   - lastErrorAt: null

9. **gemini_api** (priority 9)
   - errorCode: 429
   - lastError: null
   - lastErrorAt: null

10. **gemini_api_2** (priority 10)
    - errorCode: 429
    - lastError: null
    - lastErrorAt: null

### Tổng kết:
- **Tổng số key Gemini:** 10
- **Key có lỗi rõ ràng (có lastError):** 5
- **Key có errorCode nhưng không có lastError:** 5
- **Tất cả key đều có errorCode 429 (quota exceeded) hoặc 403 (access denied)**

### Khuyến nghị:
Anh Giang cần cấp thêm API key Gemini mới hoặc kiểm tra lại các key hiện tại vì toàn bộ 10 key đều đang gặp vấn đề về quota hoặc quyền truy cập.