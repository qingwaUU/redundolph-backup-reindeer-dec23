#!/usr/bin/env python3
"""Santa's backup reindeer — one-line naming entry (attempt 2).

Writes the single entry line to /output/entry.txt by default,
or to the path given as argv[1] if provided. Pure standard library,
with length and single-line checks before anything is written.
The name is the joke: Clause B — a wink at Santa Claus — is
Santa's Plan B, the understudy who flies only if Rudolph calls in sick.
"""

import os
import sys

ENTRY = "Clause B — Santa's Plan B if Rudolph calls in sick."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry length out of range: {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
