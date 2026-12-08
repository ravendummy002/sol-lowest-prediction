#!/usr/bin/env python3
"""Solana lowest-price call for the next 24 hours.

Writes one line to /output/entry.txt: a single specific lowest SOL price
in USD plus a short, concrete reason. No network, no inputs, no extra files.
"""

import os

ENTRY = (
    "SOL bottoms at $56.37 over the next 24 hours: the $58 floor gave way "
    "and the 19% seven-day slide is still hunting for buyers."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not (1 <= len(text) <= 180) or "\n" in text:
        raise ValueError("entry must be one line of 1-180 characters")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
