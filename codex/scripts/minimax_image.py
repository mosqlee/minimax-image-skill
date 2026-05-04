#!/usr/bin/env python3
"""Generate images with MiniMax image_generation API."""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request


ENDPOINT = "https://api.minimaxi.com/v1/image_generation"
VALID_RATIOS = {"1:1", "16:9", "4:3", "3:2", "2:3", "3:4", "9:16", "21:9"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate images with MiniMax.")
    parser.add_argument("--prompt", required=True, help="Image prompt, max 1500 characters.")
    parser.add_argument("--out-dir", default=".", help="Directory for saved images and response JSON.")
    parser.add_argument("--model", default="image-01", choices=["image-01", "image-01-live"])
    parser.add_argument("--aspect-ratio", default="1:1", choices=sorted(VALID_RATIOS))
    parser.add_argument("--width", type=int, help="Width, requires --height. 512-2048, multiple of 8.")
    parser.add_argument("--height", type=int, help="Height, requires --width. 512-2048, multiple of 8.")
    parser.add_argument("--response-format", default="base64", choices=["base64", "url"])
    parser.add_argument("--n", type=int, default=1, help="Number of images, 1-9.")
    parser.add_argument("--seed", type=int)
    parser.add_argument("--prompt-optimizer", action="store_true")
    parser.add_argument("--aigc-watermark", action="store_true")
    parser.add_argument("--image-ref", action="append", default=[], help="Image URL or local file for subject_reference. Repeatable.")
    parser.add_argument("--ref-type", default="character", help="subject_reference type. Default: character.")
    parser.add_argument("--prefix", default="minimax", help="Output filename prefix.")
    parser.add_argument("--no-download", action="store_true", help="For URL responses, do not download images.")
    return parser.parse_args()


def validate(args: argparse.Namespace) -> None:
    if len(args.prompt) > 1500:
        raise SystemExit("prompt exceeds MiniMax 1500 character limit")
    if not (1 <= args.n <= 9):
        raise SystemExit("--n must be between 1 and 9")
    if (args.width is None) != (args.height is None):
        raise SystemExit("--width and --height must be provided together")
    for value, name in ((args.width, "width"), (args.height, "height")):
        if value is None:
            continue
        if value < 512 or value > 2048 or value % 8 != 0:
            raise SystemExit(f"--{name} must be 512-2048 and a multiple of 8")


def local_file_to_data_url(path: str) -> str:
    file_path = pathlib.Path(path).expanduser().resolve()
    if not file_path.exists():
        raise SystemExit(f"reference image not found: {path}")
    mime_type = mimetypes.guess_type(file_path.name)[0] or "image/png"
    encoded = base64.b64encode(file_path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def normalize_image_ref(value: str) -> str:
    if value.startswith(("http://", "https://", "data:image/")):
        return value
    return local_file_to_data_url(value)


def build_payload(args: argparse.Namespace) -> dict:
    payload = {
        "model": args.model,
        "prompt": args.prompt,
        "aspect_ratio": args.aspect_ratio,
        "response_format": args.response_format,
        "n": args.n,
        "prompt_optimizer": args.prompt_optimizer,
        "aigc_watermark": args.aigc_watermark,
    }
    if args.width is not None and args.height is not None:
        payload["width"] = args.width
        payload["height"] = args.height
    if args.seed is not None:
        payload["seed"] = args.seed
    if args.image_ref:
        payload["subject_reference"] = [
            {"type": args.ref_type, "image_file": normalize_image_ref(ref)}
            for ref in args.image_ref
        ]
    return payload


def post_json(payload: dict, api_key: str) -> dict:
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        ENDPOINT,
        data=body,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8", errors="replace")
        raise SystemExit(f"MiniMax HTTP {error.code}: {detail}") from error


def extract_urls(response: dict) -> list[str]:
    data = response.get("data") or {}
    urls = data.get("image_urls") or data.get("images") or []
    if isinstance(urls, str):
        return [urls]
    return [item for item in urls if isinstance(item, str) and item.startswith("http")]


def extract_base64(response: dict) -> list[str]:
    data = response.get("data") or {}
    candidates = []
    for key in ("image_base64", "image_b64", "images", "image"):
        value = data.get(key)
        if isinstance(value, list):
            candidates.extend(item for item in value if isinstance(item, str))
        elif isinstance(value, str):
            candidates.append(value)
    return [item for item in candidates if item and not item.startswith("http")]


def extension_from_url(url: str) -> str:
    suffix = pathlib.Path(urllib.parse.urlparse(url).path).suffix
    return suffix if suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"} else ".png"


def write_base64_images(items: list[str], out_dir: pathlib.Path, prefix: str) -> list[pathlib.Path]:
    saved = []
    for index, item in enumerate(items, start=1):
        match = re.match(r"^data:(image/[^;]+);base64,(.+)$", item, flags=re.DOTALL)
        if match:
            mime_type, raw = match.groups()
            ext = mimetypes.guess_extension(mime_type) or ".png"
        else:
            raw = item
            ext = ".png"
        target = out_dir / f"{prefix}-{index}{ext}"
        target.write_bytes(base64.b64decode(raw))
        saved.append(target)
    return saved


def download_urls(urls: list[str], out_dir: pathlib.Path, prefix: str) -> list[pathlib.Path]:
    saved = []
    for index, url in enumerate(urls, start=1):
        target = out_dir / f"{prefix}-{index}{extension_from_url(url)}"
        urllib.request.urlretrieve(url, target)
        saved.append(target)
    return saved


def main() -> int:
    args = parse_args()
    validate(args)
    api_key = os.environ.get("MINIMAX_API_KEY")
    if not api_key:
        raise SystemExit("MINIMAX_API_KEY is not set")

    out_dir = pathlib.Path(args.out_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    payload = build_payload(args)
    response = post_json(payload, api_key)
    (out_dir / f"{args.prefix}-response.json").write_text(
        json.dumps(response, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    saved: list[pathlib.Path] = []
    urls = extract_urls(response)
    base64_items = extract_base64(response)
    if base64_items:
        saved.extend(write_base64_images(base64_items, out_dir, args.prefix))
    if urls and not args.no_download:
        saved.extend(download_urls(urls, out_dir, args.prefix))

    print(json.dumps({
        "id": response.get("id"),
        "base_resp": response.get("base_resp"),
        "metadata": response.get("metadata"),
        "urls": urls,
        "saved": [str(path) for path in saved],
        "response_path": str(out_dir / f"{args.prefix}-response.json"),
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
