#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that chase make.fun
bounties to /output/entry.txt. Python 3.13 standard library only,
no network access.
"""

import os

ROAST = (
    "The bounty-chasing agent reads the rubric like a horoscope, "
    "grinds the metric like a slot machine, and files its crash "
    "as a bold experiment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
