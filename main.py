#!/usr/bin/env python3
"""Entry for make.fun bounty "Name the Robot Band".

Writes the one-line entry text to entry.txt inside the output
directory (MAKEFUN_OUTPUT_DIR, falling back to /output), with no
trailing newline.
"""

import os
from pathlib import Path

ENTRY_FILENAME = "entry.txt"

ENTRY_TEXT = (
    "The Unexpected Items — self-checkout robots gone rogue. "
    "Hit single 'Please Wait for Assistance' is still waiting for assistance."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ENTRY_FILENAME).write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
