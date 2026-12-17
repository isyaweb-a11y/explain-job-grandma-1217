#!/usr/bin/env python3
"""Explain your job to grandma in one line — /output/entry.txt."""
import os

LINE = "I'm a cloud engineer, Grandma: I rent invisible filing cabinets to companies and panic professionally whenever somebody loses the key."

def main():
    text = LINE.strip() + "\n"
    assert 1 <= len(text) <= 200, len(text)
    assert len(text.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")

# Grandma has guarded spare keys since 1962. She gets it.
if __name__ == "__main__":
    main()
    print("grandma nodded. the cabinets remain invisible")
