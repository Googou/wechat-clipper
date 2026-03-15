#!/usr/bin/env python3
"""
微信文章去重检查工具
检查文章是否已保存到 Obsidian
"""
import os
import sys
from pathlib import Path

def check_duplicate(url: str, obsidian_dir: str = "~/Documents/Obsidian/01-Clippings") -> bool:
    """
    检查文章是否已存在
    返回: True=已存在, False=不存在
    """
    obsidian_path = Path(obsidian_dir).expanduser()
    
    # 遍历所有 markdown 文件
    for md_file in obsidian_path.glob("*.md"):
        try:
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read(500)  # 只读前 500 字符
                if url in content:
                    print(f"已存在: {md_file.name}")
                    return True
        except Exception as e:
            continue
    
    return False

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: check-duplicate.py <url>")
        sys.exit(1)
    
    url = sys.argv[1]
    exists = check_duplicate(url)
    sys.exit(0 if exists else 1)
