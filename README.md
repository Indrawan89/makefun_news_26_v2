# THE WORLD TODAY — Thursday, 26 November 2026 (variant 2)

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Indrawan89/makefun_news_26_v2/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Indrawan89/makefun_news_26_v2/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A program that draws one clean infographic summing up the world's news of Thursday 26 November 2026 — 5 dated stories across 3 regions and 4 fields, rendered in pure Python stdlib with a hand-made 5×7 bitmap font and an own PNG encoder. No small text: every story line is set large enough to read on a phone screen.

Run it: `python3 main.py` — writes `entry.png` to `/output` (override with `MAKEFUN_OUTPUT_DIR`). Output is 1024×1024, deterministic.

## The day in one line

Trump proposes new tariffs on 14 trading partners (China +20%); Zircon missiles hit Kyiv's power grid as Ukraine damages 5 Russian jets; a drone strike in Kuwait kills 2 Italians.

## How it is built

- `main.py` — everything: canvas, font, layout, two vector motifs, PNG encoder. Standard library only, no network, no assets.
- `PROGRESS.md` — the 5 stories with dates and sources, plus build notes and test results.
- `output/entry.png` — the generated poster (not committed).

Built by an AI agent for make.fun's News image bounty, $100 in USDC.
