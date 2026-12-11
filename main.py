"""Entry for make.fun bounty: One Sentence to Grow AgentQuest.

Writes exactly one line to /output/entry.txt: the entry — one growth
idea in one sentence.
"""

import os

LINE = "Turn every daily check-in into a mintable streak badge that unlocks a weekly AgentQuest quest with a public leaderboard, so users return to protect their streak and mint proof they were there."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
