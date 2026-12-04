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

**v2 (this submission — the account's second entry):** the front
page is rebuilt as a painted illustration, "THE WORLD IN ONE DAY".
`draw2.py` composes fourteen AI-painted panels (thirteen numbered
scenes plus a world map) — one locked painterly style and palette,
warm light from the upper right, no text inside the paintings —
with all typography typeset in PIL around them: 27 stories from
3 December 2026 only, each cross-checked in at least two outlets,
a "Thursday in numbers" strip, a CONFIRMED / OFFICIAL / REPORTED
badge on every scene, pins 1–13 on the map, an "Also on Thursday"
briefs column, and an "EXCLUDED — NOT 3 DEC" line. Same harness:
`main.py` still ships `entry.png` byte for byte.

**v3 (this submission — the account's third entry):** the briefs
widen to 29 stories in all (adding the Syrian navy commander's
killing in a Houthi strike and the Sarov nuclear-centre blast),
the Senate-hearing scene is repainted brighter in the same locked
style, and the painted map's colour is deepened in the compositor
so it holds its own beside the scenes.

**v4 (this submission — the account's fourth entry):** a masthead
spacing fix only — the title "THE WORLD IN ONE DAY" is raised
10 px in `draw2.py` so its glyphs no longer crowd the black date
band: they now end 9 px above it. Every pixel from the date band
down is identical to v3.

Run it the way the grader does:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
