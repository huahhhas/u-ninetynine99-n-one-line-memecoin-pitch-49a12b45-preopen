#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun bounty entry.

Writes a single funny, straight-faced pitch sentence for ExpiredMilkCoin,
a memecoin invented for this entry, to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "ExpiredMilkCoin ($XMILK): the only memecoin with a sell-by date "
    "in the past, and a roadmap in the future."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
