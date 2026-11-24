#!/usr/bin/env python3
"""The Long Roast: one satirical sentence about lawmakers who would
regulate AI, crypto or the internet but cannot convert a file to PDF."""

import os

SENTENCE = (
    "The lawmakers who want to regulate AI held a long hearing about the "
    "internet, and then discovered that none of them could convert their "
    "own report into a PDF."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
