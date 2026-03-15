#!/usr/bin/env python3
"""
使用 obsidian-cli 创建笔记
"""
import sys
import subprocess
import os

def create_note(title: str, content: str, vault_path: str = "~/Documents/Obsidian") -> bool:
    """
    使用 obsidian-cli 创建笔记
    """
    try:
        # 构建文件路径
        filename = f"{title}.md"
        
        # 使用 obsidian-cli 创建
        result = subprocess.run(
            ["obsidian-cli", "create", filename, "-c", content, "-v", os.path.expanduser(vault_path)],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print(f"✅ 创建成功: {filename}")
            return True
        else:
            print(f"❌ 创建失败: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: create-note.py <title> <content>")
        sys.exit(1)
    
    title = sys.argv[1]
    content = sys.argv[2]
    success = create_note(title, content)
    sys.exit(0 if success else 1)
