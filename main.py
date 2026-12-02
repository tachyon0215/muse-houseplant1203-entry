#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Drama Queen Houseplant".
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = 'You watered the plastic plant twice this week; my lawyer says that counts as attempted replacement.'
TEXT = LINE + "\n"
MAX_CHARS = 140


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def complaint_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    return {
        "characters": len(body),
        "names_the_betrayal": "plastic plant" in body,
        "raises_to_accusation": "lawyer" in body,
        "twist_is_replacement": body.endswith("attempted replacement."),
    }

def main() -> None:
    validate(TEXT)
    profile = complaint_profile(TEXT)
    if not all(profile[key] for key in ("names_the_betrayal", "raises_to_accusation", "twist_is_replacement")):
        raise ValueError("complaint lost its betrayal, its accusation, or its replacement twist")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
