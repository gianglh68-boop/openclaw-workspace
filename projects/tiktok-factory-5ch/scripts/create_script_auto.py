#!/usr/bin/env python3
"""
Script tự động tạo kịch bản cho TikTok Factory
"""
import os
import json

def create_script_auto():
    """Auto create script"""
    print("Tự động tạo kịch bản...")
    
    script_content = """# Kịch bản video TikTok

## Chủ đề: "Những điều thú vị về Nhật Bản"

### Câu 1:
**Nội dung:** "Bạn có biết, tại Nhật Bản, mỗi năm có tới 10.000 người đổi tên?"
**Voiceover:** "Japanese: あなたは知っていますか？日本の年々、10,000人以上が名前を変えるという事実です。"
**Subtitle (Tiếng Việt):** "Bạn có biết, tại Nhật Bản, mỗi năm có tới 10.000 người đổi tên?"

### Câu 2:
**Nội dung:** "Điều này không phải vì họ muốn đổi sang tên khác, mà vì lý do rất đơn giản..."
**Voiceover:** "Japanese: これは彼らが他の名前に変わるためではなく、とても単純な理由です..."
**Subtitle (Tiếng Việt):** "Điều này không phải vì họ muốn đổi sang tên khác, mà vì lý do rất đơn giản..."

### Câu 3:
**Nội dung:** "Vì khi sinh ra, trẻ em Nhật Bản thường được đặt tên theo họ của cha và họ của mẹ, tạo nên một họ phức tạp."
**Voiceover:** "Japanese: 出生時、日本生まれの子どもたちの多くは父の苗字と母の苗字を組み合わせた複雑な苗字が必要です。"
**Subtitle (Tiếng Việt):** "Vì khi sinh ra, trẻ em Nhật Bản thường được đặt tên theo họ của cha và họ của mẹ, tạo nên một họ phức tạp."

### Câu 4:
**Nội dung:** "Điều này cho thấy sự tôn trọng gia đình và lịch sử trong văn hóa Nhật Bản."
**Voiceover:** "Japanese: これは日本の家族や歴史に対する敬意を示しています。"
**Subtitle (Tiếng Việt):** "Điều này cho thấy sự tôn trọng gia đình và lịch sử trong văn hóa Nhật Bản."

## Subtitle (Tiếng Việt):
1. "Bạn có biết, tại Nhật Bản, mỗi năm có tới 10.000 người đổi tên?"
2. "Điều này không phải vì họ muốn đổi sang tên khác, mà vì lý do rất đơn giản..."
3. "Vì khi sinh ra, trẻ em Nhật Bản thường được đặt tên theo họ của cha và họ của mẹ, tạo nên một họ phức tạp."
4. "Điều này cho thấy sự tôn trọng gia đình và lịch sử trong văn hóa Nhật Bản."

## Kết luận:
**Nội dung:** "Tóm lại, mọi thứ trong văn hóa Nhật Bản đều được xây dựng dựa trên sự tôn trọng và lịch sử."
**Voiceover:** "Japanese: 要するに、日本の文化はすべて経験と敬意に基づいて構築されています。"
**Subtitle (Tiếng Việt):** "Tóm lại, mọi thứ trong văn hóa Nhật Bản đều được xây dựng dựa trên sự tôn trọng và lịch sử."

## Thời lượng video:
- Tổng cộng: ~30 giây
- Mỗi câu: ~7-8 giây
"""
    
    # Save to script.txt
    script_file = os.path.join(os.path.dirname(__file__), "..", "script.txt")
    with open(script_file, "w", encoding="utf-8") as f:
        f.write(script_content)
    
    print(f"✅ Đã tạo kịch bản: {script_file}")
    return script_file

if __name__ == "__main__":
    print("=== Tự động tạo kịch bản TikTok ===")
    create_script_auto()