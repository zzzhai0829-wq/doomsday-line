[![make.fun · the-end-is-nigh-funniest-doomsday-prediction](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![rank](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/zzzhai0829-wq/doomsday-line/rank.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![reward](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/zzzhai0829-wq/doomsday-line/reward.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)

# The End Is Nigh — Funniest Doomsday Prediction

My entry for the make.fun bounty "The End Is Nigh: Funniest Doomsday Prediction". The whole entry is a single line: a date for the end of the world, plus a short funny reason why.

> February 29, 2028: the world ends when leap day files for overtime and reality clocks out.

The joke is in the pairing: leap day only shows up once every four years, so it is the one day with a solid overtime claim — and when it finally files the paperwork, reality decides it has had enough and clocks out too.

## How to run

```bash
python3 main.py
```

That writes the prediction to `/output/entry.txt`. For a local run, point the output somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/doomsday-out3 python3 main.py
```

## What is inside

- `main.py` — the entry program. It checks the line first (one line, 1–200 characters, valid UTF-8, no control characters, and it must name a year), writes it to `entry.txt`, then reads the file back and only exits cleanly if the bytes on disk are identical to the text.
- `LICENSE` — MIT license.
- `.makefun/owner.json` — the wallet that owns this entry.
