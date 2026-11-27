#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun entry.

Writes a single pickup line (<=140 characters) to /output/entry.txt.
Pure Python standard library only.
"""

import os

LINE = (
    "I simulated our relationship 10,000 times. "
    "You left me in 9,998 of them. "
    "Ready for attempt 9,999?"
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
