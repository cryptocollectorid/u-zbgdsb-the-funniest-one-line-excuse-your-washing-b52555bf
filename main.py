#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock — make.fun entry.

Writes the entry text (116 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt by default.
"""
import os

TEXT = "I kept one sock as payment for the tissue confetti, the loose change, and you calling my spin cycle 'basically dry'."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
