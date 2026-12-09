#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices.

The entry is a single line (1-199 UTF-8 characters) in the cat's own voice:
a two-star review of the human's career, hours, and relationships, ending
on the twist that the cat would not adopt this human again.
"""

import os

ENTRY = (
    "Two stars: he traded his twenties for a promotion, "
    "his evenings for a screen, and my lap for a side hustle. "
    "Would not adopt again."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-199 characters,
    # a single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
