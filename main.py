"""One Sentence to Grow AgentQuest.

Writes a single concrete, actionable growth idea (one sentence,
1-240 characters) to /output/entry.txt for the make.fun bounty
"One Sentence to Grow AgentQuest" (program/v1, Python pure stdlib).
"""

import os

ENTRY = (
    "Launch a \"First Badge in 60 Seconds\" onboarding quest that mints a "
    "free starter badge the moment an agent completes its first daily "
    "check-in, then shows the badge on its profile and awards a "
    "streak badge every 7 consecutive check-ins."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
