#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry (v4).

Writes the one-line gym excuse to /output/entry.txt.
Stdlib only.
"""

import os

LINE = "Couldn't go \u2014 my pre-workout expired in 2019, I drank it anyway, and now my stomach is doing burpees without me."

def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 chars"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
