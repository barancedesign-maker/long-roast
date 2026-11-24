#!/usr/bin/env python3
"""The Long Roast: one satirical sentence about lawmakers who would
regulate AI, crypto or the internet but cannot convert a file to PDF."""

import os

SENTENCE = (
    "The committee subpoenaed the algorithm, cross-examined the cloud, and "
    "empaneled a bipartisan task force on the future of the internet \u2014 "
    "then adjourned early, unanimously defeated by a Word document that "
    "refused to become a PDF."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
