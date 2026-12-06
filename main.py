#!/usr/bin/env python3
"""Hot Take (u-pucuys-hot-take-adf310bb): one line, one sentence.

Writes the entry to entry.txt inside MAKEFUN_OUTPUT_DIR.
Deterministic: the same line every run, stdlib only.
"""

import os

ENTRY = "Your AI agent didn't save you 10 hours, it moved them to 3am next Tuesday, when its code breaks in production."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
