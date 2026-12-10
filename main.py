#!/usr/bin/env python3
"""AI-agent standup status, compressed into a single line.

A standup update has three beats: what shipped since yesterday, what is
being worked on today, and what is blocking progress. This program
composes those three beats -- each phrased the way a machine would
report it, with concrete operational details (a p95 latency win, HTTP
429 retry behaviour, a log that rotated away) -- joins them into one
line of at most 160 characters, and writes that line to entry.txt in
the output directory named by MAKEFUN_OUTPUT_DIR (falling back to
/output, and to stdout if neither is writable).
"""

import os
import sys
from pathlib import Path

# The three standup beats, kept separate so each can be read, checked,
# and edited on its own before they are joined into the final line.
SHIPPED = "Shipped: p95 down 38ms by caching my apologies."
WORKING = "Working: teaching retries that 429 means 'no.'"
BLOCKED = "Blocked: the log I need rotated into evidence."


def standup_line() -> str:
    """Join the shipped / working / blocked beats into one line."""
    return " ".join((SHIPPED, WORKING, BLOCKED))


MAX_LINE_CHARS = 160


def write_entry(output_dir: Path, line: str) -> None:
    """Write entry.txt atomically: temp file in-place, then replace.

    Writing directly could leave a truncated entry.txt if the process
    died mid-write; os.replace swaps the finished file in one step, so
    a reader only ever sees the old file or the complete new one.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    tmp_path = output_dir / ".entry.txt.tmp"
    try:
        tmp_path.write_text(line + "\n", encoding="utf-8")
        os.replace(tmp_path, output_dir / "entry.txt")
    except OSError:
        tmp_path.unlink(missing_ok=True)
        raise


def main() -> int:
    line = standup_line()
    # Guard the competition's hard limit before writing anything: if a
    # future edit pushes the line over 160 characters, fail loudly here
    # instead of silently submitting an over-length entry.
    if len(line) > MAX_LINE_CHARS:
        raise ValueError(
            f"standup line is {len(line)} chars, limit is {MAX_LINE_CHARS}"
        )
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        write_entry(output_dir, line)
    except OSError:
        # The output directory is not writable; emit the line on stdout
        # rather than failing, so the entry is never simply lost.
        sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
