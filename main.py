#!/usr/bin/env python3
"""Write the GPS one-liner entry to /output/entry.txt.

Reads entry.txt from this script's own directory and copies its exact
content to /output/entry.txt, creating /output if needed, then reads
the output back and fails loudly if it differs from the source.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(here, "entry.txt")
    with open(entry_path, "r", encoding="utf-8") as f:
        content = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(content)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != content:
        raise SystemExit("verification failed: /output/entry.txt differs from entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
