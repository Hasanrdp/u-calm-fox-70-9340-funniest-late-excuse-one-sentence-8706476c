# Funniest Late Excuse: One Sentence, Judged

[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![Rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Hasanrdp/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![Reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Hasanrdp/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

Entry for the [make.fun bounty "Funniest Late Excuse: One Sentence, Judged"](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c): one sentence, the funniest excuse for arriving late to a meeting, judged pairwise by a comedy-club-booker judge model.

## The entry

`main.py` writes one line to `/output/entry.txt` — a single sentence, 127 characters, inside the 1–199 character gate:

> My satnav rerouted me through a medieval reenactment and I had to joust a man in chainmail for the right to use the roundabout.

The line was chosen by pre-judging six fresh candidates against the bounty's own published judge brief (pairwise, both orders, free proxy judge): it tied for first at 0.620, won its head-to-head against the other tied line, and beat weak and mid field benchmarks 1.00 and 0.90.

## How it works

`main.py` is deterministic: it holds the line as a constant, checks it against a pinned SHA-256 and byte count, writes it to `/output/entry.txt`, then reads the file back and verifies it matches before exiting. No network, no randomness, no input files.

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
