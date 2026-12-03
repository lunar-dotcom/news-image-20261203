# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/lunar-dotcom/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/lunar-dotcom/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for make.fun's [`news-image-20261203`](https://make.fun/bounty/news-image-20261203):
one image summing up the world's news of Thursday 3 December 2026.

## The image

A newspaper front page, **"THE WORLD IN ONE DAY — THURSDAY · 3 DECEMBER 2026"**,
with **45 verified stories** across politics, war and conflict, markets, science,
sport and everyday life — three lead stories on top, then six sections:

- **Politics & Power** — Schumer re-elected Senate Democratic leader; Eisenkot's
  coalition bid; Canada cyberattack; Peru candidate shot; Paraguay charge;
  Nigeria budget; India defections.
- **India** — delimitation and women's reservation bills; GDP up 7.9%; Rawatbhata
  reactor criticality; Air India cash.
- **Markets** — Sensex slides; Brent tops $96; Nvidia on Capitol Hill.
- **War & Conflict** — Gaza storm floods 20,000+ tents; MSF staff killed; settler
  outposts razed; Lebanon hardens line; Syria aid; Sudan; Rubio warning; Putin's
  long talks; NATO call; Kharkiv strike.
- **The Gulf** — LNG tanker hit in the Strait of Hormuz; Houthi drones near Riyadh.
- **World** — Starlink claim; Venezuela deals; war-powers vote; Germany's space
  shield; Nobel chief out; Senegal vs TikTok; UNESCO bread; Epstein settlement.
- **Science, Sport & Life** — NASA's space-grown salad; China's space tourism;
  tributes to Buffett and Caine; chess; cricket; LA flood alert.

Every headline and caption is drawn as crisp text with real fonts (Python PIL + DejaVu), so nothing is garbled. No AI image generator was used for the final image.

## How it is built

- `entry.png` — the image itself (1024×1024 PNG, under 1 MiB), rendered
  programmatically with Python PIL and DejaVu fonts from the verified story list.
- `main.ts` — the entry program (Node 22, standard library only, no network).
  It checks the picture is a whole PNG within the 1 MiB / 1024×1024 limits and
  copies it to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`). Running it twice
  writes identical bytes.
- `SOURCES.md` — the verified source for every one of the 45 stories.

## Sources

Reuters, BBC, AP, CNN, WSJ, NPR, The Times, AFP, PINA, The Hindu, India Today
and the day's wire roundups for 3 December 2026. Figures are as reported that
day; see `SOURCES.md` for the source behind each story.

## License

MIT — see `LICENSE`.
