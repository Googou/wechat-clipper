# WeChat Article Clipper

微信文章自动剪藏到 Obsidian，支持 AI 摘要、去重检查、智能标签。

## 功能特性

- 🌐 **浏览器自动化**：通过 OpenClaw 浏览器读取微信文章
- 🔍 **智能去重**：自动检查文章是否已保存
- 🤖 **AI 摘要**：自动生成核心内容、工作流价值、相关度评分
- 🏷️ **自动标签**：基于内容提取关键词标签
- 📝 **格式化保存**：统一的 Markdown 格式，含 frontmatter
- 🧹 **文件名优化**：自动清理特殊字符、限制长度

## 使用场景

当用户发送微信文章链接时，自动触发此 skill：
1. 检测链接格式（`mp.weixin.qq.com`）
2. 去重检查
3. 浏览器打开并读取内容
4. AI 分析生成摘要
5. 保存到 Obsidian
6. 关闭标签页
7. 回复保存结果

## 触发条件

- 用户发送包含 `mp.weixin.qq.com` 的链接
- 用户明确要求"保存这篇文章"、"剪藏到 Obsidian"

## 配置要求

### 必需配置

1. **Obsidian 目录**：默认 `~/Documents/Obsidian/01-Clippings/`
2. **OpenClaw 浏览器**：需要启用 browser 工具
3. **AI 模型**：用于生成摘要和标签

### 可选配置

- **兴趣领域**：用于相关度评分（如：SKG、销售管理、AI工具）
- **标签规则**：自定义标签提取规则

## 工作流程

```
1. 检测微信链接
   ↓
2. 去重检查（scripts/check-duplicate.py）
   ↓ (如已存在则跳过)
3. browser.open(url)
   ↓
4. browser.snapshot() 读取内容
   ↓
5. AI 分析生成：
   - 核心内容摘要
   - 工作流价值
   - 相关度评分
   - 自动标签
   ↓
6. 文件名处理（scripts/sanitize-filename.py）
   ↓
7. 保存到 Obsidian（Markdown 格式）
   ↓
8. browser.close() 关闭标签页
   ↓
9. 回复保存结果
```

## 输出格式

```markdown
---
title: 文章标题
source: 原始链接
tags: [AI工具, Agent]
stage: 灵感
relevance: 高
saved: YYYY-MM-DD
---

## AI摘要
**核心内容**：...
**工作流价值**：...
**相关度**：高

---
<!-- 以下为原文全文 -->
正文内容...
```

## 依赖工具

- `browser` - OpenClaw 浏览器控制
- `obsidian-cli` - Obsidian 文件操作（保护双向链接）
- `exec` - 执行 Python 脚本

## 安装

```bash
skillhub install wechat-clipper
```

## 示例

**用户输入：**
```
https://mp.weixin.qq.com/s/JO3SWaESFQ6_cOBjDXbayw
```

**AI 响应：**
```
✅ 文章已保存到 Obsidian

标题：谷歌正式摊牌！Chrome 146 开启 AI 直连
相关度：高 — AI工具/浏览器自动化
保存位置：~/Documents/Obsidian/01-Clippings/谷歌正式摊牌Chrome146开启AI直连-2026-03-15.md
```

## 版本历史

- v1.0.0 (2026-03-15) - 初始版本
  - 基础剪藏功能
  - AI 摘要生成
  - 去重检查
  - 文件名优化

## 作者

AI Allen

## 许可

MIT
