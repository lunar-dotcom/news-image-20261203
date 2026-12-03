# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/lunar-dotcom/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/lunar-dotcom/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun bounty [news-image-20261203](https://make.fun/bounty/news-image-20261203):
"Sum up 3 December's world news in one image". Re-entry v2 — our v1 ("Prime Ember")
ranked 5,213/6,539 in development, outside the paid zone; v2 closes the gap
with real content depth: drawn scenes, a world map and a day timeline on top
of the verified story count.

## The image

One 1024×1024 PNG summing up **Thursday 3 December 2026** in a newspaper
front-page composition:

- **Masthead + 3 leads** — Kim Jong Un heads home from China; the Epstein
  Files Transparency Act reaches Trump; India's Parliament clears the
  delimitation package (Rajya Sabha 177–65).
- **14 drawn scene vignettes** — programmatically drawn with PIL shapes
  (no AI image generator): Delhi parliament, rocket, cricket stadium, chess
  board, Gaza storm, Hormuz tanker, markets chart, nuclear reactor, Air
  India jet, drones over Kyiv, the gavel, migrant boats off Crete, a
  microchip, a space satellite — each labelled and tied to a story on the page.
- **World map** — a drawn world outline with 10 numbered markers
  (Washington, Caracas, London, Kyiv, Berlin, Gaza, Hormuz, Delhi, Beijing,
  Brasilia) plus region and field tallies.
- **50 dated stories** across regions and fields (politics, war, markets,
  science, sport, culture), each verified against reporting of 3 Dec 2026.
- **Day timeline** — 10 events along a 00:00–24:00 UTC strip.

## How it is built

`render.py` (Python 3 + Pillow, DejaVu fonts) draws `entry.png` from the
verified story list; see `SOURCES.md` for the source of every story.
`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, so both grader runs write identical bytes.
No network is used at grade time.

## Verify

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Check the output is a valid PNG, ≤1 MiB, ≤1024×1024, and byte-identical
across two runs.
