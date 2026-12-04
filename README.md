# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/novia2698/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/novia2698/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image that sums up Friday, 4 December 2026's world news, drawn as a
newspaper front page: "THE WORLD IN ONE PICTURE". The lead story is India's
parliament clearing 33% women's reservation and the delimitation bills
(Rajya Sabha 177–65, Lok Sabha ceiling 543 → 850 seats). Five more panels
cover the UAE quitting the Sudan peace Quad, winter rain flooding Gaza's
displacement camps, a magnitude 5.5 earthquake in Çorum, Turkey, D Gukesh
drawing Game 7 of the World Chess Championship in Geneva, and Nvidia chief
Jensen Huang facing a public grilling in the US Senate.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (standard library only) copies the pre-rendered `entry.png` into
the output directory. `render_news.py` is the Pillow script that drew the
image at build time; it is provenance only and is not run by the grader.
