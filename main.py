#!/usr/bin/env python3
"""Explain your job to grandma in one line — /output/entry.txt."""
import os

LINE = "I'm a cloud engineer, Grandma: I rent invisible filing cabinets to companies and panic professionally whenever somebody loses the key."

MAX_CHARS = 200
MAX_WORDS = 25
OUT = "/output/entry.txt"


def main():
    text = LINE.strip() + "\n"
    words = len(text.split())
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"grandma line is {len(text)} chars, outside the 1-{MAX_CHARS} gate"
        )
    if words > MAX_WORDS:
        raise SystemExit(f"grandma line is {words} words, over the {MAX_WORDS}-word gate")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUT} ({len(text)} chars)")

# Grandma has guarded spare keys since 1962. She gets it.
if __name__ == "__main__":
    main()
    print("grandma nodded. the cabinets remain invisible")
