#!/usr/bin/env python3
"""Write this entry's one line of advice to <output dir>/entry.txt.

entry.txt beside this script is the single source of truth for the line;
the program only reads it, checks it against the gate, and copies it out.
Output dir: $MAKEFUN_OUTPUT_DIR, else /output. Byte-identical every run.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 120


def load_line() -> str:
    """Read the line, dropping the source file's trailing newline."""
    with open(SOURCE, "rb") as fh:
        line = fh.read().decode("utf-8").strip()
    if not line or len(line) > MAX_CHARS:
        raise SystemExit("entry.txt must be 1-%d non-blank chars" % MAX_CHARS)
    return line


def main() -> int:
    line = load_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    print("wrote %s (%d chars, %d bytes)" % (path, len(line), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
