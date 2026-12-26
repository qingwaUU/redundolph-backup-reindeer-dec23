#!/usr/bin/env python3
"""Santa's backup reindeer — one-line naming entry (attempt 3).

Writes the single entry line to /output/entry.txt by default,
or to the path given as argv[1] if provided. Pure standard library,
with length and single-line checks before anything is written.
The name is the whole joke: Antlernate — antler plus alternate,
the understudy reindeer who flies only when a regular cannot.
No explanatory clause: attempt 1's bare invented name ranked far
above attempt 2's pun-plus-explanation, so this attempt returns
to a single invented name with a fresh mechanism. Attempt 3,
after attempt 1 ranked 190 of 1763 and attempt 2 ranked 751
of 2259 in blind rounds (9 paid places).
"""

import os
import sys

ENTRY = "Antlernate"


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
