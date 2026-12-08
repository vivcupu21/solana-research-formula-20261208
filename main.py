#!/usr/bin/env python3
"""Write the Daily Solana Research Formula to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. The stored formula in formula/entry.txt is copied verbatim,
after a self-check against the competition gate: UTF-8 text of 1 to 600
characters, not only white space.
"""

import os
import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 600


def main() -> int:
    here = Path(__file__).resolve().parent
    stored = here / "formula" / "entry.txt"
    text = stored.read_text(encoding="utf-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"gate FAIL: entry is {len(text)} chars, must be "
              f"{MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate FAIL: entry is only white space", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch not in "\n\t" for ch in text):
        print("gate FAIL: entry contains control characters",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(text.encode("utf-8"))
    # Verify what landed on disk is byte-identical to the stored formula.
    written = out_path.read_bytes()
    if written != text.encode("utf-8"):
        print("gate FAIL: written output differs from stored entry",
              file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(text)} chars, "
          f"{len(written)} bytes, verified byte-identical)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
