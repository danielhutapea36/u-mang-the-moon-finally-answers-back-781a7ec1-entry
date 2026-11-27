#!/usr/bin/env python3
"""The Moon Finally Answers Back -- make.fun bounty entry.

Writes one original line, spoken by the Moon, to /output/entry.txt.
Deterministic, standard library only, no network, no model calls.
"""

import os
import sys

LINE = "I'm the Sun's group project — he takes the credit, I do the night shift, and somehow you're asking ME for a wish?"

MAX_CHARS = 240
OUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Reject anything that is not exactly one printable line of 1-240 chars."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        raise ValueError("entry must not contain control characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> int:
    text = validate(LINE)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and confirm the file holds exactly the validated line.
    with open(OUT_PATH, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("read-back mismatch: /output/entry.txt does not match the line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
