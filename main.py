#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Funniest One-Line Excuse for Hitting Snooze (make.fun).

Writes one sentence to /output/entry.txt: a sleepy person's excuse to
their alarm while asking for five more minutes of sleep.
"""

import os

LINE = (
    "Alarm, five more minutes, please — the cat is asleep on my feet, "
    "and legally that makes me furniture."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
