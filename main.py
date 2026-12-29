"""Your Keys Locked Themselves Inside: one-sentence excuse entry (make.fun).

Writes exactly one sentence (1-200 chars) to /output/entry.txt: the excuse
spoken by the keys themselves. Deterministic, stdlib only, no network.
"""

import os

# Final v2 line, picked from 12 scored candidates (candidates-v2.md):
# the keys lock themselves in with the only responsible adult in the
# house after three dated fire hazards, punchline on the final phrase
# ("the smoke alarm"). 168 chars.
LINE = (
    "You left the oven on Tuesday, a candle burning Wednesday, and the "
    "iron on this morning, so we locked ourselves inside with the only "
    "adult in the house, the smoke alarm."
)


def main() -> None:
    # Gate: exactly one sentence, 1-200 UTF-8 chars, no newline, and no
    # padding spaces that would waste the character budget.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1, LINE
    assert "\n" not in LINE and LINE == LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = os.path.join("output", "entry.txt")
    with open(out, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
