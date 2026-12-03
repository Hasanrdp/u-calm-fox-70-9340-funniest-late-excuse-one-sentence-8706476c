# Funniest Late Excuse: One Sentence

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Hasanrdp/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Hasanrdp/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

One sentence, one excuse, zero chance the boss believes it.

## The entry

> My satnav rerouted me through a medieval reenactment and I had to joust a man in chainmail for the right to use the roundabout.

## How it works

`main.py` writes that exact line to `/output/entry.txt` — 127 bytes,
no trailing newline. Before writing, it verifies the byte count and the
sha256 hash against the pinned values in the program, so the output is
deterministic and can never drift from the judged line.

Run it with:

```sh
python3 main.py
```

## Notes

- The excuse is a single sentence, as the competition requires.
- The program writes to the hardcoded `/output/entry.txt` path and
  creates the directory if it does not exist.
- The pinned sha256 is `8dc5e8519d3277a105042f330618cfbec34a53fb6e1a7f3d4823da5af28fd1d6`.
