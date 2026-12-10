#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun one-liner entry.

Writes the note a neglected houseplant leaves for the person who
forgot to water it: a single line to /output/entry.txt.
"""

import os

LINE = "Don't worry about me \u2014 I've learned to enjoy the sound of my own leaves crisping."


def main() -> None:
    # The scorer's gate is 1-200 characters; refuse to write an invalid line.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"line fails the 1-200 char gate: {len(LINE)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
