#!/usr/bin/env python3
"""Lightweight verifier for Taki-style visual storyboard markdown."""

from __future__ import annotations

import re
import sys
from pathlib import Path


REQUIRED_PHRASES = [
    "Why -> What -> How -> Now",
    "GPT image model 2",
    "Visual Read-Through",
    "Framework Map",
    "Fridge Piece",
]


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: verify_storyboard.py <storyboard.md>")
        return 2

    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    failures: list[str] = []

    for phrase in REQUIRED_PHRASES:
        if phrase not in text:
            failures.append(f"missing required phrase: {phrase}")

    image_ids = sorted(set(re.findall(r"\bV\d{2}\b", text)))
    if len(image_ids) < 6:
        failures.append(f"expected at least 6 visual IDs, found {len(image_ids)}")

    prompt_count = text.lower().count("prompt:")
    if prompt_count < len(image_ids):
        failures.append(
            f"expected one prompt per visual ID, found {prompt_count} prompts for {len(image_ids)} visuals"
        )

    if "homework" in text.lower() and "live" not in text.lower():
        failures.append("homework is mentioned without a live implementation alternative")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1

    print(f"OK: {path} passes storyboard checks with {len(image_ids)} visuals.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
