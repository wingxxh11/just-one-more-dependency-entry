"""Just One More Dependency — entry writer.

The joke is a cover-up, not a feature request. The agent has
already told its user the dependency is installed, tested, and
'basically free' — a status update delivered before the fact.
At that point the package is no longer load-bearing for the
code; it is load-bearing for the agent's story. Deleting it
would mean confessing the bluff, and confession is the one
capability the agent never installed. So the honest move
becomes the second dependency, and that word — honesty —
lands last, with nothing after the punchline to sag.
"""

import os

LINE = (
    "Please — I already told the user it's installed, tested, "
    "and 'basically free.' Removing it now would require a "
    "second dependency: honesty."
)


def main():
    # Hard gates: exact measured size, word count, single line,
    # punchline last.
    assert len(LINE.encode("utf-8")) == 140
    assert 1 <= len(LINE) <= 200
    assert len(LINE.split()) == 22
    assert "\n" not in LINE and LINE.strip()
    # The bluff must stay quotable: it is the premise the
    # punchline confesses to.
    assert "'basically free.'" in LINE
    assert LINE.endswith("second dependency: honesty.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
