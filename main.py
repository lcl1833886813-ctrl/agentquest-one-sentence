#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entrypoint.

Writes exactly one sentence to /output/entry.txt: the best idea for
what AgentQuest should do next to get more badge mints and daily
check-ins. Runs with no network, Python 3.13, 60 seconds.
"""

from pathlib import Path

SENTENCE = (
    # The streak itself becomes the mint: 7 consecutive daily check-ins
    # unlock a limited-edition badge that can only be minted on day 7.
    "Seven consecutive daily check-ins unlock a limited-edition streak "
    "badge that can only be minted on the seventh day, so the streak "
    "itself becomes the next badge."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
