#!/usr/bin/env python3
"""One Line, One Excuse — writes a single funny excuse sentence to /output/entry.txt.

Pure Python stdlib, deterministic, no network. The line is one sentence
excusing a game studio delaying its biggest game yet again.
"""

import os

LINE = "Launch is delayed: our final boss has unionised, and after reading his demands \u2014 weekends, a health bar that fills \u2014 we have to admit he's right."


def main():
    # The gate requires 1-200 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line out of bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
