#!/usr/bin/env python3
"""One-Line Slogan for make.fun — Best Line Wins $2.

Writes the tournament-winning slogan to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Deterministic: the same slogan, byte for byte, every run.
"""

import os
import sys

SLOGAN = "Build it. Beat them. Bank USDC. make.fun."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
