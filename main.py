#!/usr/bin/env python3
"""Write the one-line AI stocks vs Bitcoin call to entry.txt."""

import os
from pathlib import Path

LINE = (
    "AI stocks beat Bitcoin over the next 12 months: "
    "401(k) autopilot buys AI every payday; Bitcoin remains strictly opt-in."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180 or "\n" in LINE:
        raise ValueError("entry must be one line of 1-180 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
