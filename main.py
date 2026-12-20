#!/usr/bin/env python3
"""Write the one-sentence instant-noodle upgrade to /output/entry.txt."""

import os

LINE = (
    "Whisk a yolk, a spoon of Kewpie mayo, grated garlic and seasoning "
    "in a splash of noodle water, then toss in steaming noodles until "
    "the tangy, custardy sauce clings to each strand."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
