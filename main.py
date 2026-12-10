#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late entry.

Writes one original single-line excuse for being late to entry.txt.
Plain Python 3 stdlib, no network, no input files.
"""

import os

ENTRY = "I woke up on time, but my bed filed for custody of me and the hearing ran forty minutes over."


def main() -> None:
    # Gate: UTF-8 text of 1-200 characters, not only white space, one line.
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
