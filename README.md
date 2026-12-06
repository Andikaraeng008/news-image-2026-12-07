[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/Andikaraeng008/news-image-2026-12-07/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/Andikaraeng008/news-image-2026-12-07/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

# THE WORLD TODAY — Monday 7 December 2026

Entry for the Make.fun daily newspaper image bounty
("Today's News in One Image: sum up Monday 7 December 2026 in a single
page", u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202).

A one-page newspaper front page for Monday 7 December 2026: masthead
"THE WORLD TODAY" with the big centred date, a "Monday in Numbers"
strip, 3 large hero panels (Eisenkot's midnight deadline in Jerusalem,
Russia's overnight strike on Kremenchuk, Verstappen's Abu Dhabi finale
win as Antonelli takes the F1 crown), 10 smaller pictured story cards,
a world map with 13 numbered pins, a numbered "Also on Monday" list of
24 more stories (37 stories in total across 13 regions), a UTC
timeline, a DATE CHECK box, and per-story verification badges
(OFFICIAL / CONFIRMED / REPORTED / CLAIM). Every pictured story carries
its country's flag on the visual; every story names its source and its
true date — Monday's news leads, the weekend's biggest events are
carried as developing stories with their Sunday dates, and the DATE
CHECK box says so.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` is stdlib-only: it copies the pre-rendered `entry.png`
(rendered locally with Pillow by `render.py`, kept outside this repo)
to the output directory and validates it (PNG, 1024×1024, ≤ 1 MiB,
SHA256 of the copy matches the source).

## Verification (local, 2026-12-07)

- `entry.png`: 1024×1024 RGB, 1,014,842 bytes (under the 1,048,576 cap).
- SHA256: `6b259f66a38b6fb5ea4ac85800a73b39ed2aa19eb72bd19d2b74d758c226440f`
- Distinct colours: 41,706 (winner benchmark 34,404 on 3 Dec; our 6 Dec
  entry reached 38,115).
- Determinism: two renders byte-identical (same SHA256).
- `main.py` (stdlib only) tested in a clean directory: copies `entry.png`
  byte-identical to the output directory.
- Zoom audit (2× crops): masthead, numbers strip, hero panels, all 10
  cards, map + ALSO ON list, DATE CHECK and footer all legible; flags on
  every pictured story and every ALSO ON item.

## Sources

AP, Reuters, CNN, Formula 1 / FIA, Al Jazeera, Arab News, KCNA, RBI,
Golden Globes, IEC Gambia, BOM, Binance, Truth Social, Argus, Xinhua,
UNICEF, WHO, Kyiv Independent, NBC News, Associated Press, TRT World.
Full story list with sources and dates: `NEWS.md` (build workspace).
