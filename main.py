#!/usr/bin/env python3
"""Write the funniest one-line late excuse to entry.txt.

The joke: a parking-ticket apology delivered to Mom's urn, with the
speaker forced to confirm her forgiveness out loud.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — Dad made me stay while he apologized to Mom's urn "
    "for a parking ticket, then made me confirm out loud that she forgave him."
)


def main() -> None:
    # Honour the grader's output directory when it provides one.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
