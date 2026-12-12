#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes exactly one line (at most 200 characters) to /output/entry.txt:
the specific confession that follows "it works on my machine".
"""

import os

MAX_LEN = 200

LINE = (
    "It works on my machine — I checked at 9:04; at 9:05 the client "
    "joined the demo, clicked the one button I'd called decorative, "
    "and billed themselves for it 400 times."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= MAX_LEN, f"entry is {len(line)} chars, must be 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "written entry does not match LINE"


if __name__ == "__main__":
    main()
