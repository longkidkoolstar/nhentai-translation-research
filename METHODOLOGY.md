# Methodology

**Scope:** A frozen, metadata-only snapshot taken 2026-12-21 between roughly
00:15 and 00:47 UTC. This is a research note, not a production predictor.

## 1. Sources

### Live public API

The observations were made against `https://nhentai.net/api/v2/`:

| Call | Fields used |
|---|---|
| `GET /galleries/popular` | The live five-item Popular Now list: `id`, titles, `num_pages`, `num_favorites`, `tag_ids` |
| `GET /search?query=language:japanese&sort=popular-today&page=N` | Japanese-language raw ranking, daily window |
| `GET /search?query=language:japanese&sort=popular-week&page=N` | Japanese-language raw ranking, weekly window |
| `GET /search?query=language:japanese&sort=popular-month&page=N` | Japanese-language raw ranking, monthly window |
| `GET /galleries/{id}?include=tags` | `upload_date`, full named tags, `num_pages`, `num_favorites`, titles, category, artist/group tags |
| `GET /search?query=language:english ...` | Checks for existing English uploads and prior English performance by artist or series |

The API is documented at `/api/v2/docs` (Swagger UI) and its schema at
`/api/v2/openapi.json` at capture time. Authentication is required for the v2
API; the capture used an authenticated browser session. No credential is stored
in this repository. A reproducer should use their own API key/session and follow
the site's rate limits.

### Archived front-page baseline

The separate retrospective baseline came from archived nhentai front-page HTML
captures. Its parser reads the five-item Popular Now block and the newest-upload
block. Its aggregate findings and caveats are copied into
`data/archive_baseline.json`; the raw capture database is not redistributed here.

## 2. Ranking capture

Search results are fixed at 25 items per page. The capture read:

- 20 pages for `popular-today`;
- 20 pages for `popular-week`;
- 5 pages for `popular-month`.

Live rankings moved during pagination, so gallery IDs could repeat on later
pages. After de-duplicating by gallery ID, the three lists contained:

| Window | Unique IDs |
|---|---:|
| today | 450 |
| week | 475 |
| month | 125 |
| combined | 754 |

**Rank definition:** first appearance while scanning the ordered result pages for
that window. This is an ordinal snapshot, not a percentile against all Japanese
uploads. `—` in the shortlist table means the work was not in the captured portion
of that window.

Some requests returned HTTP 429 during rapid pagination. Failed pages were
retried after waiting. This means the page positions are best-effort frozen
ranks; they should not be treated as exact official placings.

### Why both rank and favorites/day?

`popular-today` is fast-moving and can be noisy; `popular-week` and
`popular-month` provide persistence. A raw that is high in one window but absent
from another deserves more caution. In parallel:

```text
age_hours        = capture_time_utc - upload_date
favorites_per_day = num_favorites / (age_hours / 24)
```

`upload_date` is the timestamp on the nhentai gallery detail endpoint (the
upload time of that listing, not necessarily the original Japanese release).
Favorite counts are cumulative. A 18-hour-old gallery can have a wild velocity
estimate, so velocity was not used alone. Exact capture inputs for the shortlist
are in `data/final_shortlist.csv`.

## 3. Candidate filtering

### 3.1 Adult-coded screen

Candidates were excluded from recommendation when their detail tags contained
clear minor-coded or incest markers, including `loli`, `shota`/`shotacon`, incest,
sister/mother/daughter pairings, or school-uniform/student-coded setups. This was
deliberately conservative and is a curatorial choice. It is not an automated
legal determination. Examples and the raw ranks they gave up are in
`data/screening_exclusions.csv`.

### 3.2 Is the translation gap real?

No official “translated?” flag exists for an *alternative* upload of the same
work. The check combined:

1. `language:english` searches using distinctive title fragments;
2. the artist's English catalogue, sorted by date and by favorites;
3. page count, tags, titles and (where present) scanlator credit.

Limitations:

- A fully localized English title may not contain the romanized Japanese title.
  This caused a real miss: Japanese raw **706293** has English **706907** under
  the title *I Collect the Tuition Fee With My Body!*
- Artist tags can be absent, inconsistent, or ambiguous.
- A gallery not found on nhentai could still have a translation elsewhere, be in
  progress, or be uploaded later.

### 3.3 MTL vs usable English

“An English upload exists” is not equivalent to “the English market is served.”
A rough or MTL upload may leave room for a quality re-translation, especially
from a known translation group. We therefore record two states:

- **No matching English upload found** — first-mover situation;
- **Rough/MTL English exists** — possible quality-re-translation opportunity,
  not an automatic skip.

The 706293 case was identified by its `rough translation` tag and by the project
owner's review. The 646277 English edition was judged by the project owner to be
non-MTL and usable; with only one additional page in the newer Japanese upload,
it was skipped.

## 4. How the final ranking was selected

This was a manual evidence review. There was **no fitted model, no fixed
weights, and no probability calibration**.

Decision order:

1. Exclude minor-coded/incest/school-coded material.
2. Require current raw-side heat (rank across windows plus velocity).
3. Estimate whether an English audience exists:
   - same-series previous English upload is strongest;
   - repeated high-performing English works by the artist is next;
   - otherwise treat as speculative.
4. Prefer broad profiles: original or standalone, one male/one female, big
   breasts, substantial length, and the common visual tags seen in the live
   Popular Now entries.
5. Adjust for the evidence risk: short observation time, very long page count,
   rough incumbent, dependency on part 1, or weak artist ceiling.

The order is therefore a **judgment**. Reasonable readers could swap 706886 and
707088, or 707214 and 706293. The repository's goal is to make every input and
that judgment inspectable.

## 5. Archived baseline definitions

From the separate archive study:

- **Upload population:** galleries observed in the newest-25 uploads block, so
  popular and non-popular items enter the sampling frame the same way.
- **Positive:** an uploaded gallery later observed in Popular Now.
- **English vs other:** title-language heuristic used in the within-upload
  analysis.
- **Dense window:** a 10-day period with 209 captures, median gap 56 minutes.

Known issues:

- only 81 observed positive uploads;
- residency around 1.6 days makes sparse captures miss popular runs;
- features measured after upload (favorites, tag count) leak the outcome;
- artist-history features were unstable with ~1.9 works per artist.

Consequently the archive numbers are **context**, not the score used for the
five picks.

## 6. Reproduce the published checks

```bash
python scripts/validate_data.py
```

The script is standard-library-only. It verifies the row counts, final order,
favorites-per-day arithmetic, translation-state records, and the ratios in
`data/archive_baseline.json`. It does not call nhentai and does not need
credentials.

## 7. What would make this a stronger study

- log Popular Now every few minutes and join new English uploads to raw sources;
- retain the full raw rankings and detail payloads with precise capture times;
- separate first translation from quality re-translation and measure them
  independently;
- track favorites at fixed time-since-upload milestones (e.g. +1h, +6h, +24h);
- treat the decision as a portfolio: publish many candidates, not one;
- pre-register a simple score before looking at the outcome.
