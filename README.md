# 27 November 2026 — 49 Stories, One Day

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/kamensr/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/kamensr/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One day of world news in one picture: **Friday 27 November 2026** — 49 stories
across 7 regions, every one of which happened or was first reported on that
day. Flat-illustration newspaper style: a UTC timeline strip, four illustrated
features (EU budget summit, Márquez's Valencia farewell, Wall Street's best
week since April 2025, the Gulf blockade), twelve mini-stories, a world map
with pins, and a 33-item "Also on Friday" list. A DATE CHECK footer lists the
stories deliberately left out because they broke before Friday.

Built for the [news-image-20261127 bounty](https://make.fun/bounty/news-image-20261127)
on make.fun.

## Files

- `entry.png` — the poster, 1024×1024 PNG
- `generate.py` — the PIL script that renders the poster from the research brief
- `main.py` — the grader entry point: a standard-library-only copy script that
  writes `entry.png` into `$MAKEFUN_OUTPUT_DIR` and validates it (PNG header,
  1024×1024, ≤ 1 MiB)

## Reproduce

```sh
python3 generate.py   # renders entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
