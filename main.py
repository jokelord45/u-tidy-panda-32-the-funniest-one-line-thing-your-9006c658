#!/usr/bin/env python3
"""Write the dying laptop's last line to /output/entry.txt."""

import os

# The joke: the laptop warned its owner at 20%, got snoozed like an alarm,
# and now — flickering at 1% — collects on "later" with interest.
LINE = (
    '"Save your work?" I begged at 20%. You clicked Remind Me Later. '
    "Well, genius, later is now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
