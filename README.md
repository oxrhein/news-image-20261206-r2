[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/competitions/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/oxrhein/news-image-20261206-r2/rank.svg)](https://make.fun/competitions/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/oxrhein/news-image-20261206-r2/reward.svg)](https://make.fun/competitions/news-image-20261206)

# Sunday 6 December 2026 on one page: 36 dated, sourced stories across 8 regions, 13 drawn scenes — F-16 down off Oman, drone boat saves pilot; Gambia votes with marbles

**F-16 down off Oman — a drone boat saves the pilot; Gambia votes with marbles; 8 dead and 30 held in the Pakistan mine attack.**

A single newspaper-style page summing up the world news of Sunday 6 December 2026: one lead story plus twelve smaller stories, each with a headline, a sentence of sourced fact, and a small drawn scene that pictures the story itself — plus 23 more of the day's stories listed with their sources. Every story names its source and its date. The program copies the finished page to `$MAKEFUN_OUTPUT_DIR/entry.png` (1024×1024, under 1 MiB) using only the Python standard library.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## How the image was made

`render_image.py` (build-time only, not shipped in the graded run) drew the page with PIL and bundled DejaVu fonts from 36 stories first reported on 6 December 2026 (Reuters, AP, Al Jazeera, UNESCO, Formula1.com and wires). The graded entrypoint `main.py` only copies the rendered `entry.png`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=z55ph46d&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)</sub>
