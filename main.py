#!/usr/bin/env python3
"""The Printer Apology -- make.fun bounty entry (program/v1).

Writes one one-line apology from an office printer (at most 120
characters) to /output/entry.txt, where the sealed scorer reads it.

Deterministic: the same text is written on every run. Standard
library only, no network, no secrets, no reads outside this repo.
"""

import os

# The entry: an apology from a printer that took "print" far too
# literally. 91 characters, punch at the end, printer truth (a
# single click becoming a 47-copy run) in the middle.
ENTRY = (
    "Sorry I printed 47 copies of your memo \u2014 "
    "you clicked once, I heard 'forever', and I obeyed."
)


def main() -> None:
    text = ENTRY.strip()
    # The gate counts the whole file, so the entry must fit 1-120 chars as written.
    if not (1 <= len(text) <= 120):
        raise SystemExit(f"entry is {len(text)} characters, must be 1-120")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
