#!/usr/bin/env python3
"""Santa's backup reindeer — one-line naming entry.

Writes the single entry line to /output/entry.txt by default,
or to the path given as argv[1] if provided. Pure standard library.
"""

import os
import sys

ENTRY = "Santa's backup reindeer? Redundolph."


def main() -> None:
    assert len(ENTRY) <= 160, f"entry too long: {len(ENTRY)} chars"
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
