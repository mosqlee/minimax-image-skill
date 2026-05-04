---
name: minimax-image
description: Use when Hermes needs to create raster image assets with MiniMax image generation, including text-to-image, image-to-image/subject-reference generation, downloading generated URLs, saving base64 image outputs, or preparing MiniMax image prompts and API calls.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [Image-Generation, MiniMax, Text-to-Image, Image-to-Image, AI-Art]
    related_skills: []
---

# MiniMax Image

Generate and transform images with MiniMax's `image_generation` API.

## Overview

Use MiniMax's `image_generation` API for text-to-image and image-to-image workflows. Never hard-code API keys in files; read credentials from `MINIMAX_API_KEY`.

## Prerequisites

- MiniMax API key set as `MINIMAX_API_KEY` environment variable
- Python 3.8+ for the helper script
- Get your API key from [MiniMax Platform](https://platform.minimaxi.com/)

## Quick Start

Use the bundled helper for reliable calls and file saving:

```bash
python3 ~/.hermes/skills/minimax-image/scripts/minimax_image.py \
  --prompt "clean playful card back, blue and orange, no text" \
  --out-dir ./assets/generated \
  --aspect-ratio 1:1 \
  --n 1
```

For image-to-image / subject reference:

```bash
python3 ~/.hermes/skills/minimax-image/scripts/minimax_image.py \
  --prompt "same character, playful flat illustration style" \
  --image-ref https://example.com/reference.png \
  --out-dir ./assets/generated
```

Local references are accepted by the helper and converted to a data URL:

```bash
python3 ~/.hermes/skills/minimax-image/scripts/minimax_image.py \
  --prompt "turn this into a polished app icon" \
  --image-ref ./reference.png \
  --out-dir ./assets/generated
```

## Required Environment

Set the key before running generation:

```bash
export MINIMAX_API_KEY="your-api-key-here"
```

**Security Note**: Do not place secrets in `SKILL.md`, source files, committed files, or project documentation. If the user provides a key in chat, use it only for the current process environment and do not persist it.

## API Defaults

- Endpoint: `https://api.minimaxi.com/v1/image_generation`
- Model: `image-01`
- Response format: `base64` by default so assets can be saved permanently
- Aspect ratio: `1:1` by default
- `n`: 1 by default, valid range 1-9
- `prompt_optimizer`: opt-in via `--prompt-optimizer`
- `aigc_watermark`: off by default

For parameter details, read `references/api.md`.

## Workflow

1. Clarify output intent only if the prompt, aspect ratio, or reference image is ambiguous.
2. Use `response_format=base64` when the user needs local project assets.
3. Save generated files under the requested project path, usually `assets/`, `public/`, or `static/`.
4. Keep prompts free of text inside images unless the user explicitly needs lettering.
5. After generation, report saved paths and any MiniMax `base_resp` or failed count.

## Common Commands

Generate three 9:16 images:

```bash
python3 ~/.hermes/skills/minimax-image/scripts/minimax_image.py \
  --prompt "mobile game splash art, no text" \
  --aspect-ratio 9:16 \
  --n 3 \
  --out-dir ./assets/splash
```

Use URL output without downloading:

```bash
python3 ~/.hermes/skills/minimax-image/scripts/minimax_image.py \
  --prompt "product mockup on white background" \
  --response-format url \
  --no-download
```

## Parameters Reference

| Parameter | Default | Description |
|-----------|---------|-------------|
| `--prompt` | required | Image prompt (max 1500 characters) |
| `--out-dir` | `.` | Output directory for saved images |
| `--aspect-ratio` | `1:1` | Aspect ratio (1:1, 16:9, 4:3, 3:2, 2:3, 3:4, 9:16, 21:9) |
| `--n` | 1 | Number of images (1-9) |
| `--model` | `image-01` | Model to use (image-01, image-01-live) |
| `--response-format` | `base64` | Output format (base64, url) |
| `--image-ref` | - | Reference image URL or local file (repeatable) |
| `--ref-type` | `character` | Subject reference type |
| `--seed` | - | Seed for reproducibility |
| `--prompt-optimizer` | false | Enable prompt optimization |
| `--aigc-watermark` | false | Add AIGC watermark |
| `--prefix` | `minimax` | Output filename prefix |
| `--no-download` | false | For URL responses, skip downloading |

## Constraints

- `prompt` maximum is 1500 characters.
- `width` and `height` must be provided together, 512-2048, multiples of 8, and only apply to `image-01`.
- If `aspect_ratio` is also set, MiniMax prioritizes `aspect_ratio`.
- URL outputs expire; download them if the asset must be retained.