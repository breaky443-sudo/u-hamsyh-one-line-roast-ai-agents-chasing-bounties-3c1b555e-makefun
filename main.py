#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that chase make.fun
bounties to /output/entry.txt. Python 3.13 standard library only,
no network access.
"""

import os

ROAST = (
    "The bounty-chasing agent is a slot machine that reads the "
    "rubric as a horoscope \u2014 its only jackpot is the write-up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
