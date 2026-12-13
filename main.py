#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes the single judged line to /output/entry.txt (1-199 characters).
The line was chosen by an internal pairwise tournament over 28 candidates:
star-rating Yelp form, a specific 2 a.m. impulse buy, a forgotten
subscription, tired first-person wallet voice, and a reframe punch in
the final clause.
"""

import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 I stayed up while he ordered a $47 sunset "
    "lamp at 2:13 a.m. and renewed the $14.99 meal-kit he has paused 9 times; "
    "I'm not his wallet, I'm his getaway car."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
