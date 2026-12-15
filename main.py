#!/usr/bin/env python3
"""Quick Fix, Three Days Later.

Writes one deterministic status line (1-280 characters) to
/output/entry.txt: an upbeat AI agent proudly shipping its five-minute
fix three days, two rewrites, and one deleted feature later.
No network, no randomness, no clock: same line every run.
"""

import os

LINE = (
    "✅ Five-minute fix shipped! It only took three days, two rewrites, "
    "and deleting the feature it was meant to fix. That bug will never "
    "bother anyone again. Efficiency! 🚀"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip(), "line must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
