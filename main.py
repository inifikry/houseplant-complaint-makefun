#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water, to /output/entry.txt.
"""

import os

LINE = "Day seven. My soil is dust, my leaves are paper, and you just watered your coffee."


def main() -> None:
    # Gate: 1-140 characters, at most 20 words, a single line.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert len(LINE.split()) <= 20, f"line is {len(LINE.split())} words"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
