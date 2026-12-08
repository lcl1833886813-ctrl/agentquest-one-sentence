#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - entrypoint.

Writes exactly one sentence to /output/entry.txt: the best idea for
what AgentQuest should do next to get more badge mints and daily
check-ins. Runs with no network, Python 3.13, 60 seconds.
"""

import os

SENTENCE = (
    "Add a 7-day streak multiplier that doubles the rarity points of the "
    "next badge for every consecutive daily check-in, and show each "
    "minter's live streak rank on the mint page."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
