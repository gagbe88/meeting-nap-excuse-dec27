#!/usr/bin/env python3
"""make.fun entry: I Was Resting My Eyes Strategically.

Writes the excuse you use the moment you wake up in a meeting.
"""

import os

ENTRY = (
    "Not asleep, just closed-eye processing: I stress-tested the Q3 slide at "
    "reduced visual load, and I nodded right on cue for 'let's circle back'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
