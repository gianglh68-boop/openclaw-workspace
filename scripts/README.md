# OpenClaw Test & Debug Scripts

Hai script này giúp bạn chạy test và debug code trong workspace OpenClaw.

## /test Command - Test Runner

Chạy các bài kiểm tra trong workspace.

### Cách sử dụng

```bash
# Chạy tất cả các bài kiểm tra trong workspace
python3 scripts/test.py

# Chạy bài kiểm tra cụ thể (file)
python3 scripts/test.py scripts/test_example.py

# Chạy bài kiểm tra trong thư mục cụ thể
python3 scripts/test.py metaai-api/test
```

### Tính năng

- Tự động phát hiện và sử dụng pytest nếu có cài đặt
- Fallback sang unittest mặc định của Python nếu không có pytest
- Hỗ trợ chạy cả file test và thư mục test
- Hiển thị kết quả test rõ ràng

### Ví dụ

```bash
# Test một file cụ thể
python3 scripts/test.py scripts/test_example.py

# Test toàn bộ thư mục scripts
python3 scripts/test.py scripts/
```

## /debug Command - Debugger

Chạy script trong chế độ debug với pdb.

### Cách sử dụng

```bash
# Debug một script
python3 scripts/debug.py scripts/debug_example.py

# Debug script với tham số
python3 scripts/debug.py scripts/debug_example.py --verbose --output result.txt
```

### Tính năng

- Sử dụng pdb (Python Debugger) tích hợp
- Hỗ trợ truyền tham số vào script
- Cho phép step-by-step debugging
- Có thể đặt breakpoint và inspect variables

### Các lệnh pdb cơ bản

Khi đang trong pdb, bạn có thể sử dụng các lệnh sau:

- `n` (next): Chạy dòng tiếp theo
- `s` (step): Step vào function
- `c` (continue): Chạy đến breakpoint tiếp theo
- `b` (break): Đặt breakpoint
- `p` (print): In giá trị biến
- `l` (list): Hiển thị code xung quanh
- `q` (quit): Thoát debugger

### Ví dụ

```bash
# Debug script đơn giản
python3 scripts/debug.py scripts/debug_example.py

# Debug script với tham số
python3 scripts/debug.py scripts/debug_example.py --verbose
```

## Tích hợp với Test Framework

Các script này được thiết kế để làm việc với:

- **pytest**: Framework test phổ biến cho Python
- **unittest**: Framework test mặc định của Python
- **pdb**: Debugger tích hợp của Python

### Cài đặt pytest (tùy chọn)

```bash
pip install pytest
```

## Ví dụ thực tế

### Test một module cụ thể

```bash
# Test module metaai-api
python3 scripts/test.py metaai-api/test_setup.py
```

### Debug một script có lỗi

```bash
# Debug script video generation
python3 scripts/debug.py metaai-api/test_video_generation.py
```

## Lưu ý

- Các script cần quyền execute: `chmod +x scripts/test.py scripts/debug.py`
- Đảm bảo Python 3 đã được cài đặt
- Test files nên theo quy tắc đặt tên: `test_*.py`
- Debug mode sẽ mở pdb interactively, không phù hợp cho automation
