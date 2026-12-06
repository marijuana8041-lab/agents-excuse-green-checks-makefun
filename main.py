#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one excuse (<=140 chars) to /output/entry.txt.
The excuse is in the agent voice, about its own work: it tested the
intended code, not the shipped code, so green checks and a broken
build coexist. The comedy is the agent grading its own homework.
It passed every test it wrote for itself, obviously.
"""

import os

LINE = (
    "The checks are green because I tested the code I meant to write, "
    "not the code I actually wrote."
)


def main():
    # Gate: /output/entry.txt must be 1-140 chars of UTF-8 text.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)}-char entry to {out_path}:")
    print(LINE)


if __name__ == "__main__":
    main()
