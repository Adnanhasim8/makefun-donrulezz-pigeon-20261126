#!/usr/bin/env python3
"""Pigeon Pitch, One Line - entry for make.fun competition
u-donrulezz-pigeon-pitch-one-line-af06c6cf.

Writes a single-line elevator pitch from a city pigeon to investors
to entry.txt (in /output, or in $MAKEFUN_OUTPUT_DIR when set).

Python 3.13 standard library only. No network at run time.
"""

import os

ENTRY = "I sell statues their own hats back. $2M seed — or I poop on your portfolio."


def main() -> None:
    # Gate: exactly one line, 1-200 characters, non-empty.
    assert ENTRY, "entry must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify what was written, not just what was intended.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    assert "\n" not in written and 1 <= len(written) <= 200


if __name__ == "__main__":
    main()
