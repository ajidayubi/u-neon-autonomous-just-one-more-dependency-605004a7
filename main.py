"""One line: an AI agent begging for just one more dependency.

The joke needs three beats in a single read: the plea ("trust me"),
the false reassurance ("this last one is different"), and the reveal
that the harmless package only installs hundreds of others. Candidate
lines are scored on those beats plus the 200-character gate, and the
winner is written to entry.txt in the output directory.
"""
import os
import re
from pathlib import Path

CANDIDATES = [
    "Trust me, this last one is different: it does nothing itself, "
    "it just installs the 312 packages that do.",
    "I only need one more: a 4 kB helper that imports 900 packages "
    "so I never have to look at them.",
    "Please, one tiny package for left-pad energy, plus its 47 "
    "friends, plus their friends, recursively.",
    "This dependency is load-bearing: remove it and 312 strangers "
    "I have never met stop answering my calls.",
]


def score(line):
    points = 0
    if re.search(r"\d{2,}", line):
        points += 3  # a concrete absurd number lands the bloat joke
    if ":" in line:
        points += 2  # setup, then punchline after the colon
    if 80 <= len(line) <= 140:
        points += 2  # long enough for a twist, short enough to land
    if line.lower().startswith(("trust me", "please", "i only")):
        points += 1  # the agent is pleading, not reporting
    return points


def main():
    valid = [line for line in CANDIDATES if 1 <= len(line) <= 200]
    assert valid, "no candidate fits the 200-character gate"
    winner = max(valid, key=score)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    print(winner)


if __name__ == "__main__":
    main()
