#!/usr/bin/env python3
"""Write one sentence -- a growth idea for AgentQuest -- to /output/entry.txt.

Entry for make.fun's "One Sentence to Grow AgentQuest" bounty.
The sentence proposes turning 7-day streak badges into mint passes,
so long streaks create new minters and holders keep checking in daily.
"""

import os

SENTENCE = "Let every 7-day streak badge double as a mint pass for a friend's first badge, so long streaks create new minters and holders keep checking in daily to earn more passes."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The bounty gate: /output/entry.txt must be UTF-8 text of 1-240
    # characters, not only white space. Fail loudly here rather than
    # shipping an invalid entry if the sentence is ever edited.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise ValueError("sentence fails the 1-240 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
