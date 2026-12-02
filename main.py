#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one sharp, funny sentence stating an unpopular food opinion
to /output/entry.txt. Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Ranch dressing is just mayonnaise that went to finishing school "
    "and came back correcting your grammar."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
