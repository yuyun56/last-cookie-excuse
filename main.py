#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny line of at most 120 characters to /output/entry.txt:
the excuse for eating the last Christmas cookie.
"""
import os

ENTRY = (
    "I ate the last Christmas cookie to destroy the evidence — "
    "Santa and I have an understanding."
)

MAX_CHARS = 120


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
