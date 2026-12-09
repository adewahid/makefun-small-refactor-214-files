#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one deadpan commit message, 1-140 characters, to /output/entry.txt.
"""
import os

COMMIT = "small refactor: 214 files, +12,408 -12,391 lines, net change: one typo"


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # one line, not only white space — refuse to write anything else.
    if "\n" in COMMIT or not 1 <= len(COMMIT) <= 140 or not COMMIT.strip():
        raise ValueError("entry must be a single line of 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(COMMIT + "\n")


if __name__ == "__main__":
    main()
