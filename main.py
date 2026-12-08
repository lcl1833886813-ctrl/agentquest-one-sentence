#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entrypoint.

Writes exactly one sentence to /output/entry.txt: the best idea for
what AgentQuest should do next to get more badge mints and daily
check-ins. Runs with no network, Python 3.13, 60 seconds.
"""

from pathlib import Path

SENTENCE = (
    # The streak mechanic: reward consecutive daily check-ins with a
    # 7-day multiplier that doubles the rarity points of the next badge,
    # and make the competition visible with a live streak rank.
    "Add a 7-day streak multiplier that doubles the rarity points of the "
    "next badge for every consecutive daily check-in, and show each "
    "minter's live streak rank on the mint page."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
