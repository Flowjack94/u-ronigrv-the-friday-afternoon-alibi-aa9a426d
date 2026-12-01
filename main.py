#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun one-liner entry.

Writes the single entry line to /output/entry.txt.
"""

import os

ENTRY = (
    "My Friday 16:40 deploy passed 214 tests, then deleted the 215th, "
    "the one called 'do not delete the customer table'. "
    "Restore runs Monday; the apology runs now."
)


def main() -> None:
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 160:
        raise ValueError("ENTRY must be non-blank and 1-160 chars")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
