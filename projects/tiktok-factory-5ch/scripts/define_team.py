#!/usr/bin/env python3
"""
Script định nghĩa team cho TikTok Factory
"""
import os
import json

def define_team():
    """Define team configuration"""
    print("Định nghĩa team cho TikTok Factory...")
    
    # Team configuration
    team_config = {
        "team_name": "TikTok Factory Team",
        "roles": [
            {
                "name": "Scriptwriter",
                "purpose": "Tạo kịch bản video TikTok",
                "responsibilities": [
                    "Viết kịch bản có 4 câu hỏi",
                    "Voiceover tiếng Nhật",
                    "Subtitle tiếng Việt",
                    "Kết luận"
                ],
                "skills": ["Kịch bản", "Tiếng Nhật", "Tiếng Việt"]
            },
            {
                "name": "Sound Engineer",
                "purpose": "Tạo âm thanh cho video",
                "responsibilities": [
                    "Chuyển voiceover thành TTS",
                    "Thêm hiệu ứng âm thanh",
                    "Đảm bảo chất lượng âm thanh"
                ],
                "skills": ["TTS", "Âm thanh", "Tiếng Nhật"]
            },
            {
                "name": "Video Editor",
                "purpose": "Tạo video từ kịch bản",
                "responsibilities": [
                    "Chuyển kịch bản thành video",
                    "Thêm subtitle",
                    "Upload video lên TikTok"
                ],
                "skills": ["Video", "TikTok"]
            }
        ],
        "communication": {
            "protocol": "subagent://tiktok-factory/team",
            "channel": "Thread-bound session",
            "mode": "session với thread=true"
        }
    }
    
    # Save to file
    team_file = os.path.join(os.path.dirname(__file__), "..", "TEAM.md")
    with open(team_file, "w", encoding="utf-8") as f:
        f.write("# TikTok Factory Team Definition\n\n")
        f.write(f"## Overview\n{team_config['team_name']} sử dụng team sub agents để biên kịch video.\n\n")
        f.write("## Roles\n")
        for role in team_config['roles']:
            f.write(f"### {role['name']}\n")
            f.write(f"- **Purpose:** {role['purpose']}\n")
            f.write("- **Responsibilities:**\n")
            for resp in role['responsibilities']:
                f.write(f"  - {resp}\n")
            f.write("- **Skills:** " + ", ".join(role['skills']) + "\n\n")
    
    print("✅ Đã tạo file TEAM.md")
    return team_config

if __name__ == "__main__":
    print("=== Định nghĩa Team TikTok Factory ===")
    define_team()