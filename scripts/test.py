import os
import sys
import subprocess
import argparse

def run_tests(target=None):
    """
    Chạy các bài kiểm tra trong workspace.
    Nếu có target, chỉ chạy target đó. Nếu không, chạy tất cả các bài kiểm tra tìm thấy.
    """
    workspace_root = "/Users/giangmy/.openclaw/workspace"
    
    if target:
        test_path = os.path.abspath(target)
        if not os.path.exists(test_path):
            print(f"❌ Không tìm thấy file hoặc thư mục test: {target}")
            return
    else:
        test_path = workspace_root

    print(f"🚀 Đang chạy các bài kiểm tra tại: {test_path}")
    
    # Ưu tiên pytest nếu có cài đặt
    try:
        cmd = ["pytest", test_path]
        subprocess.run(cmd, check=True)
    except FileNotFoundError:
        # Nếu không có pytest, dùng unittest mặc định của python
        print("⚠️ Không tìm thấy pytest, đang sử dụng unittest...")
        if os.path.isfile(test_path):
            # Nếu là file, chạy trực tiếp
            cmd = [sys.executable, test_path]
        else:
            # Nếu là thư mục, dùng discover
            cmd = [sys.executable, "-m", "unittest", "discover", "-s", test_path, "-p", "test_*.py"]
        subprocess.run(cmd)
    except subprocess.CalledProcessError as e:
        print(f"❌ Các bài kiểm tra thất bại với mã lỗi: {e.returncode}")

def main():
    parser = argparse.ArgumentParser(description="OpenClaw Test Runner")
    parser.add_argument("target", nargs="?", help="Đường dẫn đến file hoặc thư mục test cụ thể")
    args = parser.parse_args()
    
    run_tests(args.target)

if __name__ == "__main__":
    main()
