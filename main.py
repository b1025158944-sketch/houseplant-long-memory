#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes exactly one line -- the note a neglected houseplant leaves for
the person who forgot to water it -- to /output/entry.txt.

Fully deterministic: the line is a fixed string. Nothing is read from
the clock, the network, or the environment (beyond an optional output
directory override for local testing), so two runs produce
byte-identical output.
"""

import os

LINE = (
    "No rush at all, truly: three leaves down since you forgot "
    "Tuesday's watering, and I remember each one so you don't have to."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
