#!/usr/bin/env python3
"""The funniest one-sentence excuse a sleepy person gives their alarm while asking for five more minutes."""
import os

ENTRY = 'Alarm, I respect your hustle, but my dreams just promoted me to manager and I cannot walk out mid-shift, so give me five more minutes to resign properly.'
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry length out of range")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
