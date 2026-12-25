# nhentai Translation Research

**A frozen, metadata-only research snapshot: December 21, 2026 (UTC)**

**18+ only. No images, archives, download links, or credentials are included.**

This repository documents an exploratory attempt to answer one question:

> Which Japanese-only works on nhentai look most likely to reach the front page's
> **Popular Now** section if translated into English?

There is **no guaranteed pick**. nhentai does not publish the ranking formula, and
the page is a moving five-slot leaderboard. This repository records the evidence,
the hand-ranked shortlist, the method, and the corrections made during review.

## Final shortlist

Snapshot window: **2026-12-21 00:15–00:47 UTC**. Ranks are positions within
`language:japanese` searches. Favorite counts and ages are frozen at capture and
will not match the live site.

| # | Gallery | Artist | Pages | Favorites | Fav/day | JP raw rank (day / week / month) | English-side evidence |
|---:|---|---|---:|---:|---:|---|---|
| 1 | [707103](https://nhentai.net/g/707103/) — *Gachi Koi Bitch Gal … 2* | Ebi Hoppe | 74 | 1,003 | ~633 | #44 / #60 / — | First part has **50,889** English favorites; no matching English upload found for this part |
| 2 | [706293](https://nhentai.net/g/706293/) — *Jugyou Ryou wa Karada de Seikyuushimasu!* | POTATO BOMB (ONEDOO) | 64 | 2,894 | ~683 | #185 / **#4** / #49 | Artist English entries include **36.9k, 31.1k, 18.1k**; a rough/MTL English version exists ([706907](https://nhentai.net/g/706907/)) |
| 3 | [707214](https://nhentai.net/g/707214/) — *… “Attender”* | Oishiko | 160 | 2,249 | **~1,615** | **#4** / #12 / #87 | Artist's best English entry: **22.2k**; no English upload found |
| 4 | [707428](https://nhentai.net/g/707428/) — *Yakitori to Sex de Kanpai* | Kurokawa Otogi | 51 | 916 | ~1,205 | **#10** / #65 / — | Artist English entries include **45.4k, 24.7k, 19.4k**; no English upload found |
| 5 | [706886](https://nhentai.net/g/706886/) — *I WANT CHU* | Nicoby | 194 | 2,767 | ~1,223 | #28 / **#7** / #57 | Artist's best English entry: **8.8k**; no English upload found |

**Reserve:** [707088](https://nhentai.net/g/707088/) — Misaki (sandau) —
*Omae no Chinpo Kasette Itten no!!* — 50 pages, 1,260 favorites, ~762/day,
#35 today / #42 this week. No clear prior English track record.

The machine-readable version is [`data/final_shortlist.csv`](data/final_shortlist.csv).

## What the snapshot showed

- **All five live Popular Now entries were English uploads.** They held roughly
  **16k–55k favorites** at the first capture.
- At least **four of the five** had a direct Japanese raw counterpart that was
  already on the raw week or month charts. In those pairs, the English upload had
  roughly **6–15×** as many favorites as the raw. This is an exposure-adjusted
  observation, not proof of causation.
- The five slots are unusually sticky. A separate archive study estimated roughly
  **3.1 new entries per day** from about **185 new uploads per day**, and a median
  residency of about **42.5 hours**. That implies a low base rate (roughly 1–2%).
- In the same archive study, English uploads reached Popular Now at **4.93%**
  (66/1,340), versus **0.22%** (15/6,778) for other-language uploads: about **22×**.
  The archive sample is small and exploratory, but the direction is consistent
  with the live snapshot.
- Existence of an English upload is not a binary disqualifier. An established
  translator can beat a rough MTL release. See
  [`docs/quality-retranslations.md`](docs/quality-retranslations.md).

## Read this before using the shortlist

1. **It is a hand-ranked shortlist, not a trained prediction model.** No fixed
   weights were applied and no calibrated probability is claimed.
2. **The data is historical.** This is a frozen snapshot from 2026-12-21 UTC, not
   a live monitor. Ranking positions and translation status change quickly.
3. **Favorites are an outcome.** They are used here as evidence of demand, not as
   a clean predictor. A real model must avoid training on post-treatment features.
4. **Metadata only.** The repository contains no cover art, page images, archives,
   download URLs, or account credentials.
5. **Do your own rights and platform checks** before translating or uploading.

## Repository guide

| File | Purpose |
|---|---|
| [`REPORT.md`](REPORT.md) | Full findings, reasoning, corrections, and limitations |
| [`METHODOLOGY.md`](METHODOLOGY.md) | Data sources, queries, formulas, and ranking rubric |
| [`data/final_shortlist.csv`](data/final_shortlist.csv) | Final five plus reserve, with frozen metrics |
| [`data/popular_now_observations.csv`](data/popular_now_observations.csv) | Two live Popular Now observations showing turnover |
| [`data/english_translation_checks.csv`](data/english_translation_checks.csv) | English-translation checks and MTL distinction |
| [`data/archive_baseline.json`](data/archive_baseline.json) | Aggregate findings from the earlier archive study |
| [`data/screening_exclusions.csv`](data/screening_exclusions.csv) | Examples of high-heat raws excluded by the adult-content screen |
| [`data/README.md`](data/README.md) | Data provenance and caveats |
| [`docs/data-dictionary.md`](docs/data-dictionary.md) | Column definitions |
| [`docs/corrections.md`](docs/corrections.md) | Decision log and corrected mistakes |
| [`docs/quality-retranslations.md`](docs/quality-retranslations.md) | Why “English exists” is not always disqualifying |
| [`scripts/validate_data.py`](scripts/validate_data.py) | Stdlib-only consistency checks for the published tables |

## Reproduce the checks

Requires Python 3.10+; no third-party packages.

```bash
python scripts/validate_data.py
```

Example output:

```text
OK: 5 ranked picks + 1 reserve
OK: 2 Popular Now captures, 5 entries each
OK: favorite velocities and archive rates consistent
```

## Scope and disclaimer

This is unofficial adult-industry trend research, not affiliated with nhentai or
any publisher. It is not legal advice. Nothing here guarantees front-page
placement. See [`DISCLAIMER.md`](DISCLAIMER.md).

Released under the MIT License. Snapshot date: **2026-12-21 UTC**. Repository
published: **2026-12-25**.
