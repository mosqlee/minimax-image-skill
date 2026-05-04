---
name: minimax-image
description: 使用 MiniMax 图像生成 API 创建图片，支持文生图、图生图/参考图变换。当用户提到"生成图片""AI画图""MiniMax生图""文生图""图生图""image generation"时触发。
metadata: { "openclaw": { "emoji": "🎨", "requires": { "bins": ["python3"] }, "env": ["MINIMAX_API_KEY"] } }
---

# MiniMax Image

使用 MiniMax `image_generation` API 生成和变换图片。

## 前置条件

- MiniMax API Key（从 [MiniMax Platform](https://platform.minimaxi.com/) 获取）
- Python 3.8+
- 设置环境变量 `MINIMAX_API_KEY`

```bash
export MINIMAX_API_KEY="your-api-key-here"
```

⚠️ **安全**: 不要在 SKILL.md、源码、文档中硬编码 API Key。如果用户在对话中提供 Key，仅用于当前进程环境变量，不要持久化。

## 快速开始

文生图：

```bash
python3 skills/minimax-image/scripts/minimax_image.py \
  --prompt "clean playful card back, blue and orange, no text" \
  --out-dir ./assets/generated \
  --aspect-ratio 1:1 \
  --n 1
```

图生图 / 参考图变换：

```bash
python3 skills/minimax-image/scripts/minimax_image.py \
  --prompt "same character, playful flat illustration style" \
  --image-ref https://example.com/reference.png \
  --out-dir ./assets/generated
```

本地参考图（自动转为 data URL）：

```bash
python3 skills/minimax-image/scripts/minimax_image.py \
  --prompt "turn this into a polished app icon" \
  --image-ref ./reference.png \
  --out-dir ./assets/generated
```

## API 默认值

| 参数 | 默认值 | 说明 |
|------|--------|------|
| Endpoint | `https://api.minimaxi.com/v1/image_generation` | - |
| `model` | `image-01` | 可选 image-01-live |
| `response_format` | `base64` | base64 可永久保存；url 会过期 |
| `aspect_ratio` | `1:1` | 1:1, 16:9, 4:3, 3:2, 2:3, 3:4, 9:16, 21:9 |
| `n` | 1 | 1-9 |
| `prompt_optimizer` | false | 可用 `--prompt-optimizer` 开启 |
| `aigc_watermark` | false | 可用 `--aigc-watermark` 开启 |

详细 API 参数参见 `references/api.md`。

## 工作流程

1. 明确用户意图：prompt、比例、参考图是否清晰
2. 需要本地文件时用 `response_format=base64`
3. 图片保存到用户指定的路径（通常 `assets/`、`public/`、`static/`）
4. 除非用户明确要求图片内含文字，否则 prompt 不应包含文字描述
5. 生成后报告保存路径和 MiniMax 响应状态

## 常用命令

生成三张 9:16 竖屏图：

```bash
python3 skills/minimax-image/scripts/minimax_image.py \
  --prompt "mobile game splash art, no text" \
  --aspect-ratio 9:16 \
  --n 3 \
  --out-dir ./assets/splash
```

URL 输出不下载：

```bash
python3 skills/minimax-image/scripts/minimax_image.py \
  --prompt "product mockup on white background" \
  --response-format url \
  --no-download
```

## 完整参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--prompt` | 必填 | 图片描述，最多 1500 字符 |
| `--out-dir` | `.` | 输出目录 |
| `--aspect-ratio` | `1:1` | 宽高比 |
| `--n` | 1 | 生成数量 1-9 |
| `--model` | `image-01` | 模型 |
| `--response-format` | `base64` | 输出格式 |
| `--image-ref` | - | 参考图 URL 或本地文件（可重复） |
| `--ref-type` | `character` | 参考图类型 |
| `--seed` | - | 随机种子（可复现） |
| `--prompt-optimizer` | false | 启用 prompt 优化 |
| `--aigc-watermark` | false | 添加 AIGC 水印 |
| `--prefix` | `minimax` | 文件名前缀 |
| `--no-download` | false | URL 模式下不下载图片 |

## 限制

- prompt 最多 1500 字符
- width/height 需同时指定，范围 512-2048，必须是 8 的倍数，仅适用于 image-01
- aspect_ratio 和 width/height 同时设置时，MiniMax 优先使用 aspect_ratio
- URL 输出会过期，需永久保存时应使用 base64 格式
