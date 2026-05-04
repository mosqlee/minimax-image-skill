# MiniMax Image API Reference

Source docs:

- Text-to-image: https://platform.minimaxi.com/docs/api-reference/image-generation-t2i
- Image-to-image: https://platform.minimaxi.com/docs/api-reference/image-generation-i2i

## Endpoint

`POST https://api.minimaxi.com/v1/image_generation`

Headers:

- `Authorization: Bearer $MINIMAX_API_KEY`
- `Content-Type: application/json`

## Text-To-Image Body

```json
{
  "model": "image-01",
  "prompt": "A clean playful app card back, no text",
  "aspect_ratio": "1:1",
  "response_format": "base64",
  "n": 1,
  "prompt_optimizer": false,
  "aigc_watermark": false
}
```

## Image-To-Image Body

```json
{
  "model": "image-01",
  "prompt": "Same subject in a flat illustration style",
  "aspect_ratio": "1:1",
  "subject_reference": [
    {
      "type": "character",
      "image_file": "https://example.com/reference.png"
    }
  ],
  "response_format": "base64",
  "n": 1
}
```

## Parameters

- `model`: `image-01` or `image-01-live`.
- `prompt`: required, max 1500 characters.
- `subject_reference`: image-to-image subject references. Common `type` value is `character`.
- `aspect_ratio`: `1:1`, `16:9`, `4:3`, `3:2`, `2:3`, `3:4`, `9:16`, `21:9`.
- `width` / `height`: both required if used; 512-2048; multiples of 8; `image-01` only.
- `response_format`: `url` or `base64`. URLs expire after 24 hours.
- `seed`: integer for reproducibility.
- `n`: 1-9.
- `prompt_optimizer`: boolean.
- `aigc_watermark`: boolean.

## Response Shape

Successful responses include:

```json
{
  "id": "...",
  "data": {
    "image_urls": ["..."],
    "image_base64": ["..."]
  },
  "metadata": {
    "failed_count": "0",
    "success_count": "1"
  },
  "base_resp": {
    "status_code": 0,
    "status_msg": "success"
  }
}
```

MiniMax examples show `image_urls` for URL responses. Base64 field names may vary; handle `image_base64`, `images`, `image`, and data-URL strings defensively.
