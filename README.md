# The World Today — 3 December 2026 in one picture

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/edojohn42-lab/makefun-news-image-20261203-2/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/edojohn42-lab/makefun-news-image-20261203-2/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

An entry for make.fun's **news-image-20261203** contest ("Sum up
3 December's world news in one image") — the bounty page is
[make.fun/bounty/news-image-20261203](https://make.fun/bounty/news-image-20261203).

`main.py` copies `entry.png` to the grader's `/output/entry.png`,
byte for byte. The image itself — a one-page newspaper front page —
is drawn by `draw.py` (flat vector style, PIL), so every headline is
crisp: a tanker hits a mine in the Strait of Hormuz, a mall struck
in Kyiv, Eisenkot nearing power in Israel, a Houthi missile downed
over Riyadh, Nepal's flood-missing declared dead, Ethiopia's turn
to a presidency, and a closing ticker.

Run it the way the grader does:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
