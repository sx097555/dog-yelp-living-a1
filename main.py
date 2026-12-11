#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

The review rates the human like a restaurant: a star rating, the
complaints (vacuuming, erratic dinner service, blanket-hogging),
and the reason this dog keeps coming back anyway (toast crusts at
chair-leg height and a saved couch dent). Writes one line, at most
199 characters, to /output/entry.txt. Standard library only.
"""

import os

REVIEW = (
    "★★★★☆ Host vacuums my best shed fur, serves dinner whenever, "
    "and hogs the blanket—yet drops toast crusts at chair-leg height "
    "and saves my couch dent, so I've renewed the lease for life."
)

assert "\n" not in REVIEW
assert len(REVIEW) <= 199, len(REVIEW)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
