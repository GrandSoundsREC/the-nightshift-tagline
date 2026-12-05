#!/usr/bin/env python3
"""The Nightshift Tagline Contest: one line under fifteen words.

Nightshift measures the real x402 agent-payments economy
on-chain and publishes honest numbers, corrections included.
The tagline names what it measures, makes a concrete claim,
and carries the honesty angle: the count gets corrected
in public, so the line sells trust rather than hype.
"""

import os

TAGLINE = (
    "Nightshift counts every real x402 agent payment on-chain, "
    "and corrects the count in public."
)


def main() -> None:
    words = TAGLINE.split()
    assert 1 <= len(words) < 15, "tagline must be under fifteen words"
    assert 1 <= len(TAGLINE.encode("utf-8")) <= 100, "entry must be 1-100 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TAGLINE)


if __name__ == "__main__":
    main()
