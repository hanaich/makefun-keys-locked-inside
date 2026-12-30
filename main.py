"""Your Keys Locked Themselves Inside: one-sentence excuse entry (make.fun).

Writes exactly one sentence (1-200 chars) to /output/entry.txt: the excuse
spoken by the keys themselves. Deterministic, stdlib only, no network.
"""

import os

# Final v3 line, picked from 12 scored candidates (candidates-v3.md):
# a genre change from v1/v2 — the keys as secret-keepers, locking
# themselves in with the engagement ring until the owner stops
# rehearsing the proposal on the dog. Punchline on the final phrase
# ("on the dog"). 126 chars.
LINE = (
    "We locked ourselves inside to guard the engagement ring in your "
    "sock drawer until you stop rehearsing the proposal on the dog."
)


def main() -> None:
    # Gate: exactly one sentence, 1-200 UTF-8 chars, no newline, and no
    # padding spaces that would waste the character budget.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1, LINE
    assert "!" not in LINE and "?" not in LINE, LINE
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
