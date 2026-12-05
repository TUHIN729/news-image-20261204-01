# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/TUHIN729/news-image-20261204-01/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/TUHIN729/news-image-20261204-01/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

An illustrated front page summing up Friday 4 December 2026's world news in
one image: the blast at Russia's Sarov nuclear arms research centre, deadly
strikes on Kyiv, Edmundo González's return to Venezuela, the Houthi strike on
a Saudi base, the Haitian–Salvadoran breach of a gang stronghold, France
returning remains kept for 134 years, Kim Jong-un's state visit to Beijing,
the Nobel panel chief's ousting, and US jobs data — nine stories, each with a
hand-drawn scene.

## Entry

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` (1024×1024, PNG) into `/output/entry.png`. The image was drawn
offline with PIL; the shipped program needs no third-party packages and no
network, and its output is byte-for-byte identical on every run.

## Run locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
