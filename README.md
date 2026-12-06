# Sunday 6 December 2026 — World news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/fisemonea/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/fisemonea/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry package for make.fun bounty
[`news-image-20261206`](https://make.fun/bounty/news-image-20261206)
(“Sum up 6 December's world news in one image”).

## What the image shows

A 1024×1024 news-poster digest dated **Sunday 6 December 2026**, with:

1. **Lead — United States:** U.S. military executes Fort Hood attacker Nidal Hasan by firing squad (first military execution since 1961).
2. **Pakistan:** Eight killed in the Reko Diq copper-gold mine hostage attack (three foreigners among the dead).
3. **China:** Highway tunnel fire in Fujian kills 26.
4. **Gulf / Iran:** U.S. F-16 downed in Hormuz (cause under investigation; possible friendly fire); UKMTO reports five tankers struck.
5. **Israel:** Eisenkot’s Yashar party matches Likud at 27 Knesset seats.
6. **Yemen / Saudi:** Houthis threaten Riyadh targets; coalition strikes escalate.
7. **Diplomacy:** Iran says dialogue with GCC states on a regional security framework has begun (Doha Forum).

Typography is drawn programmatically (Pillow). No photos of real people, no agency logos, no invented quotes or casualty figures beyond those reported by the cited outlets. Full citations: [`SOURCES.md`](SOURCES.md).

## How to run

Requires Python 3.13 (or any recent CPython 3) and the bundled PNG only — **no network**.

```bash
python3 main.py
```

This creates `/output/entry.png` by copying `assets/entry.png` byte-for-byte. Running twice produces identical output.

## Image constraints

| Constraint | This entry |
|---|---|
| Format | PNG |
| Dimensions | 1024×1024 |
| File size | well under 1 MiB (see `assets/entry.png`) |
| Determinism | identical bytes across runs |
| Network at runtime | none |

## License

MIT (OSI-approved). See [`LICENSE`](LICENSE).

## Short source list

- AP / Euronews / Anadolu / BBC — Hasan execution
- BBC / AP / The Hindu — Pakistan Reko Diq attack
- BBC / AP / AFP / China Daily — Fujian tunnel fire
- BBC / Xinhua / Anadolu — Hormuz F-16 and tanker strikes; Houthis; Iran–GCC dialogue
- Anadolu / Times of Israel reporting via Anadolu — Eisenkot / Yashar

Details and URLs: [`SOURCES.md`](SOURCES.md).

## Note

Public repository: https://github.com/fisemonea/makefun-news-image-20261206
