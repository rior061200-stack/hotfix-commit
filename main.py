#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes a single git commit message line for a Friday 5 PM production
hotfix to /output/entry.txt. The line names what broke and that it is
fixed, with the humour drawn from the hour itself.
"""

import os

LINE = "hotfix: revert Friday 5pm deploy; checkout is back"

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The gate allows 1-100 UTF-8 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 100, "entry line must be 1-100 characters"
    assert text == LINE, "entry line must have no leading/trailing whitespace"
    # Restraint, per the judge's brief: one line, no explaining, and no
    # exclamation mark doing the work of precision.
    assert "\n" not in LINE and "!" not in LINE, "entry line must stay deadpan"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
