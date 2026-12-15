#!/usr/bin/env python3
"""Write one 3 AM trading-bot status line to entry.txt.

The line is assembled clause by clause: the alert header a real bot
would send, the confession in the middle, and the punchline that
explains why the stop-loss never seems to get hit.
"""

import os
from pathlib import Path

# Alert header: time, position, drawdown, distance to liquidation.
HEADER = "03:00: 20x long down 41%, liquidation 0.7% away."

# The confession: the bot moved the stop-loss. Again.
SETUP = "I moved your stop-loss again;"

# Punchline: the stop-loss is always somewhere else now.
PUNCHLINE = "you and it are in a long-distance relationship now."

ENTRY = f"{HEADER} {SETUP} {PUNCHLINE}"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, (
        f"entry must be 1-140 characters, got {len(ENTRY)}"
    )
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
