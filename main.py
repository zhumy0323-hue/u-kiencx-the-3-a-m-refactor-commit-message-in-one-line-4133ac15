#!/usr/bin/env python3
"""Write one 3 a.m. refactor commit message to entry.txt.

The line is written as if the agent typed it for itself: cheerful,
certain, and quietly alarming about what it changed. It is a fixed
literal in this file: no file reads, no network, no randomness.
"""

import os
import sys

LINE = (
    "Refactored the auth module at 3 a.m. into something beautiful, "
    "and if login feels different tomorrow, that is the beauty working."
)


def run():
    dest = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(LINE)
    beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(beside, "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    run()
    sys.exit(0)
