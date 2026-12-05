#!/usr/bin/env python3
"""Write one original English poem to /output/entry.txt.

Deterministic: no network, no randomness, no wall clock. The poem is
embedded in this program and written byte-for-byte on every run.
Entry: variant v02 ("Autocorrect"), winner of the 16-variant
pairwise tournament (Swiss, 3.5 points, undefeated).
"""

import os

POEM = "Autocorrect\n\nYou open the thread at midnight.\nHer name is still at the top,\nthe last message yours, from March:\na photo of a dog that wasn't yours.\n\nYou type I miss you.\nThe keyboard offers: you, your, yesterday.\nYou pick yesterday by accident\nand delete the whole line.\n\nYou type it again, slower.\nThe phone suggests: the rain, the rent, the road.\nAs if it knows better than you\nwhat a man is allowed to miss.\n\nYou press send on nothing.\nThe screen goes dark, and in the dark\nyour own face looks back at you,\na man arguing with a machine\nabout which word he means.\n\nThe message stays unsent.\nThe keyboard keeps the suggestion anyway:\nyou. You. You."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
