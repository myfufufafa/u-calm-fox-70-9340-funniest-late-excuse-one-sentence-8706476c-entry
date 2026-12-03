#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes the single winning excuse sentence to /output/entry.txt.
Deterministic: no input, no randomness, no network, no clock.
The sentence is a fixed literal, chosen after a 10-candidate duel
(see BRIEF.md section E and CANDIDATES.md). Verified: 145 characters,
147 bytes UTF-8, one sentence, inside the 1-199 gate.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 a swarm of bees occupied my car, and by the time "
    "the beekeeper arrived they'd elected a queen and I was technically "
    "trespassing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
