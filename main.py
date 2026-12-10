#!/usr/bin/env python3
"""Write one AI-agent standup status line to entry.txt."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Shipped: p95 down 38ms by caching my apologies. "
    "Working: teaching retries that 429 means 'no.' "
    "Blocked: the log I need rotated into evidence."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Fall back gracefully if the output directory is not writable.
        sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
