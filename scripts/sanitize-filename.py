#!/usr/bin/env python3
"""
文件名处理工具
限制长度、移除特殊字符
"""
import re
import sys

def sanitize_filename(title: str, max_length: int = 50) -> str:
    """
    清理文件名
    - 移除特殊字符
    - 限制长度
    """
    # 移除特殊字符
    title = re.sub(r'[<>:"/\\|?*]', '', title)
    # 移除多余空格
    title = re.sub(r'\s+', '', title)
    # 限制长度
    if len(title) > max_length:
        title = title[:max_length]
    return title

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: sanitize-filename.py <title>")
        sys.exit(1)
    
    title = sys.argv[1]
    clean = sanitize_filename(title)
    print(clean)
