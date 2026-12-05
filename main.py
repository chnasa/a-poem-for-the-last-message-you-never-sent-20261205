#!/usr/bin/env python3
"""Write one original English poem to /output/entry.txt.

Deterministic: no network, no randomness, no wall clock. The poem is
embedded in this program and written byte-for-byte on every run.
Placeholder entry: variant v01 ("The Forty-Seventh Draft"); the
coordinator swaps in the pairwise-tournament winner before submit.
"""

import os

POEM = "The Forty-Seventh Draft\n\nI typed I'm sorry at 2:14 a.m.\nand deleted it forty-six times.\nThe phone kept the words anyway —\na small grey folder of almosts,\neach one starting I'm sorry, Mom,\neach one ending before the reason.\n\nThe cursor blinked. The screen went dark.\nI told myself she'd be asleep,\nthat morning would make it smaller,\nthat sorry is a word you say in person\nor not at all.\n\nThis morning the phone asked for its passcode\nlike nothing had happened.\nThe draft was still there, number forty-seven,\npatient as a dog at the door.\n\nSo here it is. I never sent it.\nYou're reading it anyway."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
