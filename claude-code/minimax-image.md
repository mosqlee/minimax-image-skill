# MiniMax Image Generation Skill

Use this skill to generate and transform images with MiniMax's image generation API.

## Overview

MiniMax provides a powerful image generation API for text-to-image and image-to-image workflows. This skill provides a helper script for reliable API calls and file management.

## Prerequisites

- MiniMax API key (get it from [MiniMax Platform](https://platform.minimaxi.com/))
- Python 3.8+
- Set environment variable:

```bash
export MINIMAX_API_KEY="your-api-key-here"
```

## Installation

Copy this skill file to your project's `.claude/skills/` directory:

```bash
mkdir -p .claude/skills
cp minimax-image.md .claude/skills/
```

Download the helper script to a location of your choice (e.g., `~/.local/bin/` or project directory):

```bash
# Create directory if needed
mkdir -p ~/.local/bin

# Download from GitHub or copy from skill repository
curl -o ~/.local/bin/minimax_image.py https://raw.githubusercontent.com/YOUR_USERNAME/minimax-image-skill/main/codex/scripts/minimax_image.py
chmod +x ~/.local/bin/minimax_image.py
```

## Quick Start

Generate a single image:

```bash
python3 ~/.local/bin/minimax_image.py \
  --prompt "clean playful card back, blue and orange, no text" \
  --out-dir ./assets/generated \
  --aspect-ratio 1:1 \
  --n 1
```

## Image-to-Image (Subject Reference)

Transform an existing image:

```bash
python3 ~/.local/bin/minimax_image.py \
  --prompt "same character, playful flat illustration style" \
  --image-ref https://example.com/reference.png \
  --out-dir ./assets/generated
```

Use a local file as reference:

```bash
python3 ~/.local/bin/minimax_image.py \
  --prompt "turn this into a polished app icon" \
  --image-ref ./reference.png \
  --out-dir ./assets/generated
```

## Common Use Cases

Generate multiple images for a mobile game:

```bash
python3 ~/.local/bin/minimax_image.py \
  --prompt "mobile game splash art, no text" \
  --aspect-ratio 9:16 \
  --n 3 \
  --out-dir ./assets/splash
```

Generate with URL output (expires in 24 hours):

```bash
python3 ~/.local/bin/minimax_image.py \
  --prompt "product mockup on white background" \
  --response-format url \
  --no-download
```

Generate with reproducible seed:

```bash
python3 ~/.local/bin/minimax_image.py \
  --prompt "consistent character design" \
  --seed 12345 \
  --out-dir ./assets/characters
```

## Parameters Reference

| Parameter | Default | Description |
|-----------|---------|-------------|
| `--prompt` | required | Image prompt (max 1500 characters) |
| `--out-dir` | `.` | Output directory for saved images |
| `--aspect-ratio` | `1:1` | Options: 1:1, 16:9, 4:3, 3:2, 2:3, 3:4, 9:16, 21:9 |
| `--n` | 1 | Number of images (1-9) |
| `--model` | `image-01` | Model: image-01 or image-01-live |
| `--response-format` | `base64` | Output format: base64 or url |
| `--image-ref` | - | Reference image URL or local file (repeatable) |
| `--ref-type` | `character` | Subject reference type |
| `--seed` | - | Integer seed for reproducibility |
| `--prompt-optimizer` | false | Enable MiniMax prompt optimization |
| `--aigc-watermark` | false | Add AIGC watermark to images |
| `--prefix` | `minimax` | Output filename prefix |
| `--no-download` | false | For URL responses, skip downloading |

## Workflow Guidelines

1. **Clarify requirements**: Ask about prompt, aspect ratio, and reference image if unclear
2. **Save locally**: Use `base64` response format for permanent project assets
3. **Organize outputs**: Save to appropriate directories (`assets/`, `public/`, `static/`)
4. **Avoid text in images**: Keep prompts free of text unless explicitly needed
5. **Report results**: After generation, share saved file paths and any status messages

## Security

- Never hardcode API keys in files
- Never commit API keys to version control
- Use environment variables for credentials
- If user shares a key in chat, use it only for that session

## API Details

- Endpoint: `https://api.minimaxi.com/v1/image_generation`
- Model: `image-01` or `image-01-live`
- Prompt limit: 1500 characters
- URL expiration: 24 hours

## Constraints

- `width` and `height` must be provided together (512-2048, multiples of 8)
- If both `aspect_ratio` and dimensions are set, `aspect_ratio` takes priority
- URLs expire after 24 hours - download if you need permanent storage

## Troubleshooting

**"MINIMAX_API_KEY is not set"**
- Ensure the environment variable is set before running the script

**"prompt exceeds MiniMax 1500 character limit"**
- Shorten your prompt to 1500 characters or less

**"reference image not found"**
- Check that the local file path is correct
- For URLs, ensure they are publicly accessible

**HTTP 401/403 errors**
- Verify your API key is valid and has not expired
- Check your MiniMax account for any restrictions