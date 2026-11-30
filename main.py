#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes exactly one line (<=120 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output). Python 3.13 stdlib only, no network, deterministic.
"""

import os
import sys

EXCUSE = (
    "My AI agent promised the draft by noon, then spent six hours "
    "apologising for the delay in perfect grammar."
)


def main() -> int:
    line = EXCUSE.strip()
    if not line or "\n" in line or "\r" in line or len(line) > 120:
        print("invalid excuse line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file must hold exactly the one line.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
