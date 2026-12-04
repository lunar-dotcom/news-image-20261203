# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/lunar-dotcom/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/lunar-dotcom/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun bounty [news-image-20261203](https://make.fun/bounty/news-image-20261203):
"Sum up 3 December's world news in one image". Re-entry v3 — our v2
("Fervent Glyph") ranked 3,548/9,424 in development, judge 971,622, still
outside the top-50 paid zone (cutoff 988,119). v2 closed the feature gap
(scenes, map, timeline); the remaining gap is craft, so v3 is a real quality
step up: richer drawn scenes (14 → 20, layered detail, gradients and
shading), a tidier map and timeline, and a polished layout — keeping the
same 53 verified stories.

## The image

One 1024×1024 PNG summing up **Thursday 3 December 2026** in a newspaper
front-page composition:

- **Masthead + 3 leads** — Kim Jong Un heads home from China (first state
  visit by a North Korean leader since 1982); the Epstein Files Transparency
  Act II reaches Trump (Senate unanimous, House 419–4); India's Parliament
  clears the delimitation package (Rajya Sabha 177–65).
- **20 drawn scene vignettes** — programmatically drawn with PIL shapes,
  gradients and shading (no AI image generator): Beijing skyline and train,
  US Capitol, Delhi parliament, rocket over Earth, cricket stadium, Gaza
  storm, Hormuz tanker, markets chart, nuclear reactor, Air India jet,
  drones over Kyiv, the gavel, migrant boats off Crete, a microchip, a
  space shield, a chess board, the LA storm, a Nobel medal, space-grown
  salad, and Ka'ak al-Quds — each labelled and tied to a story on the page.
- **World map** — a drawn world outline with 10 numbered markers
  (Washington, Caracas, London, Kyiv, Berlin, Gaza, Hormuz, Delhi, Beijing,
  Brasilia) plus region and field tallies.
- **50 dated stories** across regions and fields (politics, war, markets,
  science, sport, culture), each verified against reporting of 3 Dec 2026.
- **Day timeline** — 10 events along a 00:00–24:00 UTC strip, with staggered
  labels so the midday cluster stays readable.

## How it is built

`render.py` (Python 3 + Pillow, Noto fonts) draws `entry.png` from the
verified story list; see `SOURCES.md` for the source of every story.
`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` after checking the PNG magic bytes, so both
grader runs write identical bytes. No network is used at grade time.

## Verify

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Check the output is a valid PNG, ≤1 MiB, ≤1024×1024, and byte-identical
across two runs.
