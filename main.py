#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest (max 140 chars)."""
import os

ENTRY = (
    "At 1% I closed 47 tabs, dimmed the brightness to cave, and "
    "whispered 'stay with me' to a rectangle that owed me nothing."
)


MAX_CHARS = 140


def main() -> None:
    # Gate self-check: one line, within the character limit.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
