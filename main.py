#!/usr/bin/env python3
"""The Router's Alibi — a one-line comedy entry for make.fun.

The program writes a single line, in the voice of a WiFi router
explaining why it dropped the connection at the worst possible moment,
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Python 3.13, standard library only. No arguments, no network,
deterministic, exits 0.
"""

import os
from pathlib import Path

# The entry line (112 characters, within the 140-character limit).
LINE = (
    "Per clause 4 of my user agreement, I'm allowed one dramatic "
    "dropout a week, and your job interview made the cut."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
