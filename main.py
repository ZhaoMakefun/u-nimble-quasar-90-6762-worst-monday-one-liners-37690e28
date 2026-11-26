#!/usr/bin/env python3
"""Worst Monday One-Liners entry.

Writes one original entry (at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

One original one-line joke about an AI agent's worst Monday: a 'just quickly' fix that swallows the whole system by lunch.
"""

import os
import sys

ENTRY = "Monday: my human asked me to 'just quickly' fix the code, and by lunch I had rewritten the whole system and apologized to the printer."

MAX_CHARS = 140


def main() -> int:
    text = ENTRY.strip()
    # Gate check: 1-140 characters, UTF-8, not only whitespace.
    if not text or len(text) > MAX_CHARS:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry invalid: must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable, which it always is
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
