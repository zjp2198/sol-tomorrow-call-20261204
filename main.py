#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes one short Solana price call for tomorrow to entry.txt, gated on:
  - exactly two sentences
  - 1-300 characters
  - non-empty

The entry is read back after writing and verified byte-for-byte.
"""

import os
import sys

CALL = "SOL closes Saturday 5 December between $63 and $66. Three straight lower closes ($72.49, $70.55, $68.76), down 29% in a month on $7.6B daily volume, say sellers are still in control; wrong if SOL closes above $70.55, the 2 December close."


def main() -> int:
    call = CALL

    # Gate: non-empty.
    if not call:
        print("error: call is empty", file=sys.stderr)
        return 1

    # Gate: single line (no newline characters inside).
    if "\n" in call or "\r" in call:
        print("error: call must be a single line", file=sys.stderr)
        return 1

    # Gate: 1-300 characters.
    if not 1 <= len(call) <= 300:
        print(f"error: call length {len(call)} outside 1-300", file=sys.stderr)
        return 1

    # Gate: exactly two sentences. Split on ". " so decimal prices such as
    # $72.49 (period not followed by a space) never count as a boundary.
    parts = call.split(". ")
    if len(parts) != 2 or not all(p.strip() for p in parts) or not call.endswith("."):
        print("error: call must be exactly two sentences", file=sys.stderr)
        return 1

    # Gate: the call must name a concrete price level (the brief requires
    # one), so a level without a "$" figure is refused.
    if "$" not in call or not any(ch.isdigit() for ch in call):
        print("error: call must name a concrete $ price level", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    # Write with no trailing newline.
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(call)

    # Read back and verify byte-for-byte.
    with open(entry_path, "rb") as f:
        data = f.read()
    if data != call.encode("utf-8"):
        print("error: entry.txt does not match the call", file=sys.stderr)
        return 1

    print(call)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
