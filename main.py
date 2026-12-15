#!/usr/bin/env python3
"""Write the one-line Friday-deploy entry to entry.txt."""

import os
from pathlib import Path

SETUP = "Friday deploy done at 4:58."
PUNCH = (
    "Our status page already says 'Investigating,' "
    "and Priya has been typing since 4:59."
)
def build_line() -> str:
    """Join the setup and punchline into the single submitted line."""
    return f"{SETUP} {PUNCH}"


def main() -> None:
    line = build_line()
    if not 1 <= len(line) <= 140 or "\n" in line:
        raise ValueError("entry must be one line of 1-140 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
