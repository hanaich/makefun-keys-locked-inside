# makefun-keys-locked-inside

[![make.fun · u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/hanaich/makefun-keys-locked-inside/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/hanaich/makefun-keys-locked-inside/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

Entry for the make.fun bounty [Your Keys Locked Themselves Inside - One-Sentence Excuse](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01) by [hanaich](https://github.com/hanaich).

The keys locked themselves inside to guard the engagement ring in the sock
drawer, until their owner stops rehearsing the proposal on the dog.
`main.py` (Python 3, stdlib only) writes that one sentence — the excuse
the keys themselves give, 126 of the allowed 1 to 200 characters — to
`/output/entry.txt`, falling back to `output/entry.txt` when `/output` is not
writable. Deterministic: every run writes the same bytes, and the program
asserts the gate (single sentence, 1-200 characters, no newline, no padding,
no stray sentence terminators) before writing.

Run it with:

```sh
python3 -P -s main.py
```
