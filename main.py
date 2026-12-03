#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt. Deterministic:
the same text is written on every run. Standard library only.
"""

import os

REVIEW = (
    "The room advertised a sea view and delivered a car park, and the "
    "complimentary breakfast was one cold bean guarded by a man in a "
    "paper hat. "
    "One star: I crossed three galaxies for this, and the Wi-Fi still "
    "wanted my home planet as its password."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
