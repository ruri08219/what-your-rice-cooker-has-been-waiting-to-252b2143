#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the entry line to /output/entry.txt. Standard library only.
Deterministic: the same line every run.
"""

import os

ENTRY = (
    "Every Sunday you scrape my burnt bottom, sigh, and swear you'll learn "
    "\u2014 six years of promises, and I have still never met the rice."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
