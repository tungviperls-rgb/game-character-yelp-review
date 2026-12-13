#!/usr/bin/env python3
"""Write a one-line Yelp review from a game character about its player."""

import os

ENTRY = (
    "★★☆☆☆: He ran me into the same lava pit 47 times, left me AFK "
    "9 hours facing a wall, and hoards 312 potions he'll never drink "
    "— worst hands in the realm, yet he's the only god who reloads me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
