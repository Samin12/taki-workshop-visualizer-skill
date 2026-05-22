#!/usr/bin/env python3
"""Generate storyboard images from visuals/image-prompts.json.

Set OPENAI_API_KEY in the environment. Set GPT_IMAGE_MODEL to the exact image
model exposed by your host; this project defaults to the user's requested
gpt-image-2 identifier.
"""

from __future__ import annotations

import base64
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path


API_URL = "https://api.openai.com/v1/images/generations"


def image_size(aspect_ratio: str) -> str:
    if aspect_ratio == "16:9":
        return "1536x1024"
    if aspect_ratio == "9:16":
        return "1024x1536"
    return "1024x1024"


def request_image(api_key: str, model: str, item: dict) -> bytes:
    prompt = f"{item['prompt']}\n\nAvoid: {item.get('negative_prompt', '')}".strip()
    payload = {
        "model": model,
        "prompt": prompt,
        "size": image_size(item.get("aspect_ratio", "1:1")),
        "quality": os.environ.get("GPT_IMAGE_QUALITY", "high"),
        "n": 1,
        "output_format": "png",
    }
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        API_URL,
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            body = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"OpenAI image request failed: {exc.code} {detail}") from exc

    first = body.get("data", [{}])[0]
    if first.get("b64_json"):
        return base64.b64decode(first["b64_json"])
    raise RuntimeError("Image response did not include b64_json data.")


def main() -> int:
    manifest_path = Path(os.environ.get("IMAGE_PROMPT_MANIFEST", "visuals/image-prompts.json"))
    out_dir = Path(os.environ.get("IMAGE_OUTPUT_DIR", "generated-images"))
    api_key = os.environ.get("OPENAI_API_KEY")
    model = os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2")

    if not api_key:
        print("OPENAI_API_KEY is required.", file=sys.stderr)
        return 2

    items = json.loads(manifest_path.read_text(encoding="utf-8"))
    out_dir.mkdir(parents=True, exist_ok=True)

    for item in items:
        image_bytes = request_image(api_key, model, item)
        out_path = out_dir / item["filename"]
        out_path.write_bytes(image_bytes)
        print(f"{item['id']} -> {out_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

