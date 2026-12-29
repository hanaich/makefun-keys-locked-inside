"""Your Keys Locked Themselves Inside: one-sentence excuse entry (make.fun).

Writes exactly one sentence (1-200 chars) to /output/entry.txt: the excuse
spoken by the keys themselves. Deterministic, stdlib only, no network.
"""

import os

# Final line, picked from 10 scored candidates (candidates.md): resentful
# keys contrast the spare's fake-rock luxury with their bowl of loose
# change, punchline on the single last word ("sofa"). 156 chars.
LINE = (
    "Your spare gets a fake rock, a garden view, and weekends off, while "
    "we sleep in a bowl of loose change, so tonight we locked ourselves "
    "in and took the sofa."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1, LINE
    assert "\n" not in LINE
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
