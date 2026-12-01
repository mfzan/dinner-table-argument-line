#!/usr/bin/env python3
"""Write one dinner-table argument line to /output/entry.txt.

The line is a single unpopular food opinion, plain UTF-8 text.
The program writes exactly that line and nothing else, then exits 0.
"""

import os

LINE = "Anyone who puts ketchup on a steak should be seated at the kids' table."


def main():
    if not 1 <= len(LINE) <= 180:
        raise SystemExit("entry line must be 1-180 characters")
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
