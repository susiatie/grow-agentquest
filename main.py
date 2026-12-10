"""One Sentence to Grow AgentQuest — make.fun bounty (revised entry).

Writes one sentence to /output/entry.txt.

Sealed gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 240 characters, not only whitespace. The judge rates ideas by how
concrete and plausible they are at moving AgentQuest: mints, badge
check-ins, daily streaks.

The sentence below is one concrete, plausible growth idea: a limited
badge that exists only while a 7-day check-in streak is alive, so the
badge itself — its disappearance included — becomes the reason to come
back tomorrow, and every kept streak quietly advertises the next one.
"""

from pathlib import Path

# 177 characters, inside the sealed 1-240 gate. One sentence, one idea.
LINE = "Give every 7-day check-in streak its own limited badge that disappears from the passport the day the streak breaks, so the badge itself becomes the reason to come back tomorrow."


def main() -> None:
    assert 1 <= len(LINE) <= 240 and LINE.strip(), "sealed gate: 1-240 chars"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8", newline="")
    print(LINE)


if __name__ == "__main__":
    main()
