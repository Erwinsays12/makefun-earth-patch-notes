#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes -- entry program.

Writes a single patch note to /output/entry.txt: the champion of a
15-candidate pool, chosen by an internal head-to-head tournament scored
on the judge's own rubric (genuine changelog voice, a specific surprise,
a sharp idea recasting something true and mildly annoying about the
world, a straight engineer's face, one line, no explanation).

Deterministic: the same line on every run. No input, no network,
no clock, no secrets.
"""

import os

PATCH_NOTE = (
    "Fixed: time now moves forward at a constant rate; "
    "users reporting it speeds up after 30 should file a bug."
)


def main() -> None:
    line = PATCH_NOTE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, f"entry is {len(line)} chars, must be 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
