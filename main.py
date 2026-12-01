#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — entry 3.

Writes a single 169-character line defending mustard on watermelon to
/output/entry.txt. The defense argues from flavor logic: cold crunch
against a sharp, vinegary snap, then a tasteable sequence (sweet, then
heat) that ends with the reader reaching for a second slice before
deciding they like it.
"""

import os
import sys

ENTRY = (
    "Mustard on watermelon works because the cold crunch meets a sharp, "
    "vinegary snap \u2014 sweet, then heat, then you reach for a second "
    "slice before you've decided you like it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        print(f"entry must be 1-199 characters, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if text != text.strip() or "  " in text:
        print("entry has leading/trailing or double spaces", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Read it back: the gate scores exactly what is on disk, so the file
    # on disk must be byte-identical to the line this program defends.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        print("round-trip mismatch: file on disk differs from ENTRY",
              file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {OUTPUT_PATH} "
          f"({len(text.encode('utf-8'))} bytes, verified on disk)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
