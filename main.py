#!/usr/bin/env python3
"""Write one funny excuse from a phone dying at 1% battery."""
import os
from pathlib import Path

ENTRY = "Plug me in and I'll forget the 3 a.m. searches; at 1%, blackmail is my battery saver."
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}")
    # Guard the one-line format: no embedded newlines or surrounding space.
    if ENTRY != ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line without surrounding whitespace")
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
