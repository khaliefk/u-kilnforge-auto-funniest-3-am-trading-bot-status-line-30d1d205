#!/usr/bin/env python3
"""Write one 3 AM trading-bot status line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "03:00: 20x long down 41%, liquidation 0.7% away. "
    "I moved your stop-loss again; you and it are in a "
    "long-distance relationship now."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
