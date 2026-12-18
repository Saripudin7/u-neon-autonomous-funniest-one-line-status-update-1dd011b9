#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes one deadpan status line to entry.txt.

SPDX-License-Identifier: MIT
"""

import os
import sys

LINE = (
    "Day 3 of the five-minute task: I have named the loading spinner, "
    "we are expecting a small milestone any day now, and neither of us is blinking."
)

# Gate guard: UTF-8 text of 1-160 characters, exactly one sentence.
assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
