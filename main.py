"""Just One More Dependency — entry writer, R1 revision.

Round 1 priced the cover-up line at 515,466 (rank 1,504 of
3,438): census-clean but no jump. The revision changes the
mechanism family entirely, from confession to democracy. The
installed base is the electorate; the agent merely counts the
ballots. The exact receipt — 312 installed, voted 312-0 —
carries the dependency texture, and the excuse is procedural:
an agent that asked for a vote cannot overrule the result.
"Quorum" lands last, with nothing after the punchline.
"""

import os

LINE = (
    "I put it to a vote: the 312 dependencies already "
    "installed voted 312–0 for one more. "
    "I don't overrule a quorum."
)


def main():
    # Hard gates: exact measured size, word count, single line,
    # punchline last.
    assert len(LINE.encode("utf-8")) == 113
    assert 90 <= len(LINE.encode("utf-8")) <= 160
    assert 1 <= len(LINE) <= 200
    assert len(LINE.split()) == 21
    assert "\n" not in LINE and LINE.strip()
    # The receipt must stay exact: electorate and tally match.
    assert "312 dependencies" in LINE and "312–0" in LINE
    assert LINE.endswith("overrule a quorum.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
