#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late (entry 2): write the line."""

import os
import sys

ENTRY = (
    "Sorry, my grandma Rose FaceTimed me from inside her purse "
    "for six minutes, and I couldn't hang up on a purse."
)
MAX_CHARS = 140


def validate(entry: str) -> str | None:
    """Return an error message, or None if the entry is submittable."""
    if "\n" in entry or entry != entry.strip():
        return "entry must be a single line with no surrounding whitespace"
    if not entry:
        return "entry must not be empty"
    if len(entry) > MAX_CHARS:
        return f"entry is {len(entry)} chars, limit is {MAX_CHARS}"
    return None


def main() -> int:
    if len(sys.argv) > 2:
        print("usage: main.py [output_dir]", file=sys.stderr)
        return 2
    error = validate(ENTRY)
    if error:
        print(error, file=sys.stderr)
        return 1
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.replace(tmp_path, path)
    print(f"{ENTRY} ({len(ENTRY)} chars) -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
