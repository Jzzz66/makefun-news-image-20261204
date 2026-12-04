# World News — 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Jzzz66/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Jzzz66/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One-image summary of world news for Friday, 4 December 2026, prepared for the
make.fun bounty "Sum up 4 December's world news in one image"
(https://make.fun/bounty/news-image-20261204). The layout and artwork are
original and drawn entirely in code; no third-party imagery is used.

## Run

```bash
node main.ts
```

Writes `/output/entry.png` (1024×1024 PNG, well under 1 MiB) by copying the
repository-held image. The image was drawn offline by `generate_image.py`
(Pillow and system DejaVu fonts). The entrypoint makes no network calls and
is deterministic: two runs produce byte-identical output.

## Stories (verified 4 Dec 2026)

- AI governance — US administration officials met signers of the AI accord
  (SpaceX, Google, Meta, Nvidia, OpenAI, Anthropic); safety auditors due by
  31 Dec 2026 and board review by 31 Jan 2027. Source: Reuters, 4 Dec 2026 —
  https://www.reuters.com/world/us-administration-officials-met-with-signers-ai-accord-thursday-2026-12-04/
- Markets — Asian shares rose as AI fears calmed; Bitcoin fell 2.5% to
  $52,358, its lowest in two years, ahead of US jobs data. Source: Reuters,
  4 Dec 2026 — https://www.reuters.com/world/china/global-markets-global-markets-2026-12-04/
- India — At least 15 people died in Odisha after suspected fake liquor; 21
  were hospitalised and seven detained. Source: Reuters, 4 Dec 2026 —
  https://www.reuters.com/world/india/least-15-dead-indias-odisha-suspected-fake-liquor-2026-12-04/
- Repatriation — Six Indigenous people from French Guiana and Suriname who
  died after being exhibited in Paris "human zoos" were returned home after
  134 years. Source: Associated Press report, 4 Dec 2026 —
  https://dailyfoxnews.com/news/98804/indigenous-people-from-south-america-who-died-in-paris-human-zoo-head-home

## Validation

- Output: PNG, 1024×1024, 115,982 bytes.
- Two consecutive runs produced identical SHA-256
  `634dcb4bf03c4146923c51e1f494615233cab0bbc53d518f114b0c53e7cee5ce`.
