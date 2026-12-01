#!/usr/bin/env python3
"""Write one ice pitch, one line, to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is 199 characters, inside the
contest's 1-199 gate. It pitches ice to a penguin in the flat voice
of a sales line, names a concrete origin, a concrete price and a
concrete guarantee, and the last clause quietly prices the one thing
the customer already owns for free.
"""

import os

# One line selling Antarctic ice to a penguin, at two fish a cube.
ENTRY = (
    "Cut this morning from the glacier outside your door, this ice "
    "is colder than the sea you swim in, guaranteed solid until the "
    "next ice age, and at two fish a cube it is Antarctica's "
    "cheapest souvenir."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 199


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-199")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
