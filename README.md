# MiniMax Image Skill

A multi-version skill for AI coding agents to generate images using MiniMax's image generation API.

## Overview

This skill enables AI agents (Codex, Claude Code, Hermes/OpenClaw) to generate and transform images using MiniMax's `image_generation` API. It supports:

- **Text-to-Image**: Generate images from text prompts
- **Image-to-Image**: Transform existing images with subject reference
- **Multiple outputs**: Generate up to 9 images per request
- **Various aspect ratios**: 1:1, 16:9, 4:3, 3:2, 2:3, 3:4, 9:16, 21:9
- **Base64 and URL output**: Save images locally or use temporary URLs

## Prerequisites

- MiniMax API key (get it from [MiniMax Platform](https://platform.minimaxi.com/))
- Python 3.8+ (for the helper script)
- Set `MINIMAX_API_KEY` environment variable

```bash
export MINIMAX_API_KEY="your-api-key-here"
```

## Installation

### For Codex (OpenAI Codex CLI)

Copy the `codex/` directory contents to your Codex skills directory:

```bash
cp -r codex/* ~/.codex/skills/minimax-image/
```

### For Claude Code

Copy the skill file to your project's `.claude/skills/` directory:

```bash
mkdir -p .claude/skills
cp claude-code/minimax-image.md .claude/skills/
```

### For Hermes/OpenClaw

Copy the `hermes/` directory contents to your Hermes skills directory:

```bash
cp -r hermes/* ~/.hermes/skills/minimax-image/
```

## Usage

### Quick Start

```bash
python3 ~/.codex/skills/minimax-image/scripts/minimax_image.py \
  --prompt "clean playful card back, blue and orange, no text" \
  --out-dir ./assets/generated \
  --aspect-ratio 1:1 \
  --n 1
```

### Image-to-Image (Subject Reference)

```bash
python3 ~/.codex/skills/minimax-image/scripts/minimax_image.py \
  --prompt "same character, playful flat illustration style" \
  --image-ref https://example.com/reference.png \
  --out-dir ./assets/generated
```

### Common Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `--prompt` | required | Image prompt (max 1500 characters) |
| `--out-dir` | `.` | Output directory for saved images |
| `--aspect-ratio` | `1:1` | Aspect ratio (1:1, 16:9, 4:3, 3:2, 2:3, 3:4, 9:16, 21:9) |
| `--n` | 1 | Number of images (1-9) |
| `--model` | `image-01` | Model to use (image-01, image-01-live) |
| `--response-format` | `base64` | Output format (base64, url) |
| `--image-ref` | - | Reference image URL or local file (repeatable) |
| `--seed` | - | Seed for reproducibility |
| `--prompt-optimizer` | false | Enable prompt optimization |
| `--prefix` | `minimax` | Output filename prefix |

## API Reference

See [references/api.md](references/api.md) for detailed API documentation.

## Project Structure

```
minimax-image-skill/
├── README.md
├── LICENSE
├── codex/                    # Codex CLI version
│   ├── SKILL.md
│   ├── scripts/
│   │   └── minimax_image.py
│   ├── references/
│   │   └── api.md
│   └── agents/
│       └── openai.yaml
├── claude-code/             # Claude Code version
│   └── minimax-image.md
└── hermes/                  # Hermes/OpenClaw version
    ├── SKILL.md
    ├── scripts/
    │   └── minimax_image.py
    └── references/
        └── api.md
```

## License

MIT License - see [LICENSE](LICENSE) for details.

## Links

- [MiniMax Platform](https://platform.minimaxi.com/)
- [MiniMax API Documentation](https://platform.minimaxi.com/docs/api-reference/image-generation-t2i)