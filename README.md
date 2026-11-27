# news-26-b182-numbers

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b182-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b182-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up **Thursday 26 November 2026** in world news:
50 stories across 10 regions, in a single 1024x1024 frame.

## The day in three heroes

1. **Macy's 100th Thanksgiving Parade postponed** — the first weather
   postponement in parade history; gusts to 60 mph; rescheduled
   Sat 28 Nov, 08:30 ET.
2. **Hormuz: IRGC claims two tankers hit sea mines** — a 2M-barrel
   supertanker among them; the claim is unverified.
3. **Trump tariffs: markets rebound** — STOXX 600 +1.6%, MSCI +0.4%,
   as the new tariffs look milder than feared.

Below the heroes: 10 story cards (Gaza, Kyiv, Bogor, Netanyahu,
North Korea, SpaceX Starmind, UK migration, Russia's military budget,
a Bangkok oil depot blast, and a German synagogue plot), a world map
with 12 pins across 10 regions, a DATE CHECK strip listing seven
earlier stories that are *not* 26 November news, and 37 more stories
in ALSO — 50 stories in total.

## How it is built

- `gen.py` renders `entry.png` with Pillow at build time; it asserts
  the DATE CHECK wording, the hero-2 deck, card-deck lengths, pin
  positions on drawn land, and the 37-item ALSO list before saving.
- `main.py` is standard-library only and copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR` in the grader sandbox.
- `entry.png` is 1024x1024 and under 1 MiB.

## Sources

Reuters, AP, BBC, CNN, UKMTO, ONS, FCC, KCNA, Saudi Energy Ministry.

## Verification

- `entry.png` sha256: `3d0e6b58db1403e7b8203bb20d17f76ac0ef069cdd0b8a8b6855c81c31c7a77b` (136279 bytes, 1024x1024)
- Round-2 revision: hero 1 is "Spain to hold snap elections after Sánchez calls vote".
