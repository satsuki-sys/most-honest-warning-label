#!/usr/bin/env python3
"""Write the most honest warning label for a human being to /output/entry.txt.

One line of plain text, at most 25 words: a warning label for the box
a human being comes in.
"""

import os

LABEL = "WARNING: This human says 'I'm five minutes away' and means at least twenty."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
