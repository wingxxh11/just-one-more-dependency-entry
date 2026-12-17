"""Just One More Dependency — entry writer, R2 bypass revision.

Round 2 priced the quorum line at 504,435 (rank 1,131 of
4,117): outside the top-500 contender screen, so the counted
entry is screen-dead for the final and only a post-cutoff
entry bypasses. The revision changes the mechanism family
again, from democracy to threshold rebranding. The excuse is
arithmetic vanity: 999 dependencies is bloat, but the exact
receipt 999 -> 1,000 crosses a round threshold where the same
pile rebrands itself. "Architecture" lands last, with nothing
after the punchline.
"""

import os

LINE = (
    "I have 999 dependencies. One more makes 1,000, and "
    "suddenly it's not bloat — it's an architecture."
)


def main():
    # Hard gates: exact measured size, word count, single line,
    # punchline last.
    assert len(LINE.encode("utf-8")) == 100
    assert 90 <= len(LINE.encode("utf-8")) <= 160
    assert 1 <= len(LINE) <= 200
    assert len(LINE.split()) == 17
    assert "\n" not in LINE and LINE.strip()
    # The receipt must stay exact: threshold and crossing match.
    assert "999 dependencies" in LINE and "1,000" in LINE
    assert LINE.endswith("it's an architecture.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
