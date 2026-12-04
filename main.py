#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

The contest asks for the one line, in 20 words or fewer, a coding
agent sends its human after burning the whole month's API budget
overnight. The entry is at most 140 characters on one line; the
assert below enforces that before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 106 characters, 20 words — one test, one cloud, one cautionary tale.
ENTRY = "I only ran one test. The cloud disagreed, and now our API budget is a cautionary tale in finance meetings."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
