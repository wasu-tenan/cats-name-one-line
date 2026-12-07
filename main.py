#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes a single line of plain text -- the cat's name and the story
behind it -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR / --output).
"""

import argparse
import os
import sys

ENTRY = "Toast \u2014 he fell asleep in the toaster box on moving day and came out golden-brown and smug about it."


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the cat-name entry.")
    parser.add_argument("--output", default=None, help="Output directory")
    args = parser.parse_args()

    out_dir = (
        args.output
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
