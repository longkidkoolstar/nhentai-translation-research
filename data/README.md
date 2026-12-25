# Data

All files here are frozen derivatives of research captured on 2026-12-21 UTC
(with the chat review continuing the same day). They contain **adult-work
metadata only**: gallery IDs, titles, creators, counts, ranks, tag-derived
variables, and notes. There are no images, page files, or download URLs.

## Files

| File | Rows | What it is |
|---|---:|---|
| `final_shortlist.csv` | 6 | Five ranked primary picks plus one reserve |
| `english_translation_checks.csv` | 7 | Snapshot translation checks for the shortlist, reserve, and two case studies |
| `popular_now_observations.csv` | 10 | Two five-item Popular Now captures, ~81 minutes apart |
| `archive_baseline.json` | — | Aggregate-only numbers from the separate archived-capture study |
| `screening_exclusions.csv` | 5 | High-heat raws omitted by the adult-coded screen |

Column definitions are in [`../docs/data-dictionary.md`](../docs/data-dictionary.md).

## Important caveats

- **Frozen, not live.** Favorite counts, rank positions and translation status
  will differ from nhentai today.
- **Favorites are cumulative.** They are used as a demand signal, not as a
  clean causal predictor.
- **Ranks are approximate.** They were captured from a finite set of paginated
  search results while the live sort order was moving. Blank rank fields mean
  “not seen in the captured portion of that window”, not zero popularity.
- **Translation status is a snapshot judgement.** Keyword/title search can miss
  fully localized titles. `english_translation_checks.csv` records how each
  check was made and whether a rough/MTL incumbent exists.
- **Archive statistics are exploratory.** They come from a separate study with
  only 81 observed positive uploads and incomplete capture coverage.

The underlying raw API response captures are intentionally not redistributed.
The numeric inputs needed to audit every conclusion in this repository are in
these tables.
