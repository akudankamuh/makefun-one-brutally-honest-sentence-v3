#!/usr/bin/env python3
"""Print the one brutally honest sentence to stdout.

Reads sentence.txt next to this file and prints it exactly, one line.
No network, no randomness: the output is fully deterministic.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "sentence.txt")
    with open(path, "r", encoding="utf-8") as f:
        sentence = f.read().strip()
    sys.stdout.write(sentence + "\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "sentence.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(sentence + "\n")
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
