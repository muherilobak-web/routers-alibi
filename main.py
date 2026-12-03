# The Router's Alibi — make.fun entry
# Writes one 112-character line (plus a trailing newline) to entry.txt.
# Output goes to $MAKEFUN_OUTPUT_DIR (fallback /output), never next to the script.

import os
import sys
from pathlib import Path

LINE = "Per clause 4 of my user agreement, I'm allowed one dramatic dropout a week, and your job interview made the cut."


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    data = (LINE + "\n").encode("utf-8")
    entry_path.write_bytes(data)
    os.chmod(entry_path, 0o644)
    # Read-back validation: the written file must match the expected line exactly.
    if entry_path.read_bytes() != data:
        sys.stderr.write("read-back mismatch: entry.txt does not match expected line\n")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
