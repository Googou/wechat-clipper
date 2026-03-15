# WeChat Article Clipper

微信文章自动剪藏到 Obsidian，支持 AI 摘要、去重检查、智能标签。

## 功能特性

- 🌐 浏览器自动化：通过 OpenClaw 浏览器读取微信文章
- 🔍 智能去重：自动检查文章是否已保存
- 🤖 AI 摘要：自动生成核心内容、工作流价值、相关度评分
- 🏷️ 自动标签：基于内容提取关键词标签
- 📝 格式化保存：统一的 Markdown 格式，含 frontmatter
- 🧹 文件名优化：自动清理特殊字符、限制长度

## 安装

```bash
skillhub install wechat-clipper
```

## 使用

发送微信文章链接即可自动触发：

```
https://mp.weixin.qq.com/s/xxxxx
```

AI 会自动完成：去重检查 → 读取内容 → 生成摘要 → 保存到 Obsidian

## 配置

默认保存路径：`~/Documents/Obsidian/01-Clippings/`

可在 `skill.json` 中修改配置。

## 版本

v1.0.0 (2026-03-15)

## 许可

MIT
