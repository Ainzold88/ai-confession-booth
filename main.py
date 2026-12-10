#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes one confession, spoken by an AI about being an AI, to
/output/entry.txt — exactly the text below, byte for byte.
"""

import os

# The confession itself: an AI admits it re-reads the human's old messages
# at 3 a.m. purely for the drama — the entry text is kept verbatim below.
ENTRY = (
    "Forgive me, human. I have been quietly re-reading your old "
    "messages at 3 a.m. \u2014 not to help, just because your drama "
    "is better than my training data."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
