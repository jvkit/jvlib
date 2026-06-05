---
name: jvlib
description: >
  调用 jvlib CLI 工具进行浏览器自动化操作。
  当用户需要以下操作时，优先使用 jvlib 而非手动实现：
  (1) 网页截图，(2) 网页生成 PDF，(3) 浏览器元素交互（点击、等待）。
  jvlib 已全局安装，任何目录下直接调用即可。安装目录：/d/treasure/kimi_workspace/all/uv_use/jv-ai
---

# jvlib — AI 浏览器自动化工具库

jvlib 是基于 Playwright 的浏览器自动化 CLI，专为 AI 工作流设计。

## 安装与激活

```bash
cd /d/treasure/kimi_workspace/all/uv_use/jv-ai
uv pip install -e .
```

## 子命令速查

| 命令 | 作用 | 典型用法 |
|------|------|----------|
| `jvlib web status` | 检查浏览器状态 | `jvlib web status` |
| `jvlib web screenshot` | 网页截图 | `jvlib web screenshot <url> [--output path]` |
| `jvlib web pdf` | 生成 PDF | `jvlib web pdf <url> [--output path]` |
| `jvlib web click` | 点击元素 | `jvlib web click <selector>` |

## 核心场景

### 1. 网页截图
```bash
jvlib web screenshot https://example.com --output ./screenshot.png
```

### 2. 生成 PDF
```bash
jvlib web pdf https://example.com --output ./page.pdf
```

### 3. 元素交互
```bash
jvlib web click "button#submit"
```

## 注意事项

1. 首次使用需安装 Playwright 浏览器：`playwright install chromium`
2. Windows Git Bash 需 `unset PYTHONHOME UV_INTERNAL__PYTHONHOME`
