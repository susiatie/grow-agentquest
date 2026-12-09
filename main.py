"""One Sentence to Grow AgentQuest.

Entry for the make.fun bounty "One Sentence to Grow AgentQuest"
(slug: u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
not only whitespace. This program writes exactly one sentence (205 chars)
to /output/entry.txt with no trailing newline.
"""

import os

LINE = "Add a 7-day streak badge that mints automatically on a user's profile after seven consecutive daily check-ins, so the visible streak pulls them back every day and each completed streak mints another badge."


def main() -> None:
    # Enforce the sealed gate before writing: 1-240 chars, not only whitespace.
    assert 1 <= len(LINE) <= 240 and LINE.strip(), "LINE fails the 1-240 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
