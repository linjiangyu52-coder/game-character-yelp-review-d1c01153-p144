#!/usr/bin/env python3
"""One-line Yelp review, written by the merchant who remembers every reload.

The joke is save-scumming from the NPC's side of the counter: the player
steals, reloads to undo the consequences, then returns all smiles to work
the same shopkeeper for a better price -- and still haggles over trivia.
"""

import os
import sys

# Two frosty stars: the extra star is for at least reloading out of guilt.
LINE = (
    "★★☆☆☆ I'm the merchant he robs, reloads, then robs politely for the "
    "member discount. Sir, I remember every timeline, and in all of them "
    "you haggle over three feet of rope."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Fail loudly rather than submit a line the gate would refuse."""
    if not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    # The review format has to do some of the joking, so stars come first.
    if not line.startswith("★"):
        raise ValueError("entry must open with its star rating")


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
