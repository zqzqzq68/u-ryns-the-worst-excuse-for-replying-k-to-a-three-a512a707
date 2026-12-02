#!/usr/bin/env python3
"""One-line excuse for replying k to a three-paragraph message.

Writes the single excuse line to /output/entry.txt and prints it.
"""

import os

EXCUSE = "My therapist told me to set boundaries, so I read all three paragraphs twice, felt every single feeling, and replied 'k' \u2014 one letter, zero liability, total plausible deniability."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
