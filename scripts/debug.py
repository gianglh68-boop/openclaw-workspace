import os
import sys
import argparse
import traceback
import subprocess

def run_debug(script_path, args=None):
    """
    Chạy script chỉ định trong chế độ debug (pdb) và in ra các thông tin hữu ích khi lỗi.
    """
    if not os.path.exists(script_path):
        print(f"❌ Không tìm thấy script: {script_path}")
        return

    print(f"🐞 Đang chạy debug cho: {script_path}")
    
    # Chuẩn bị lệnh chạy với pdb
    cmd = [sys.executable, "-m", "pdb", script_path]
    if args:
        cmd.extend(args)
    
    try:
        # Chạy script bằng pdb
        subprocess.run(cmd)
    except Exception as e:
        print(f"❌ Lỗi khi khởi động debug: {e}")
        traceback.print_exc()

def main():
    parser = argparse.ArgumentParser(description="OpenClaw Debugger")
    parser.add_argument("script", help="Đường dẫn đến script cần debug")
    parser.add_argument("args", nargs=argparse.REMAINDER, help="Các tham số truyền vào script")
    args = parser.parse_args()
    
    run_debug(args.script, args.args)

if __name__ == "__main__":
    main()
