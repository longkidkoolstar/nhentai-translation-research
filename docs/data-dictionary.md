# Data dictionary

## `data/final_shortlist.csv`

One row per recommended gallery, plus the reserve.

| Column | Type | Meaning |
|---|---|---|
| `pick_order` | integer | 1–5 for the primary shortlist; 6 for the reserve |
| `gallery_id` | integer | nhentai gallery ID |
| `role` | string | `shortlist` or `reserve` |
| `artist` | string | Artist name from the gallery tags/title |
| `circle_or_publisher` | string | Circle/group name where applicable; blank otherwise |
| `title` | string | Frozen romanized title from the nhentai metadata, stripped of upload-format brackets |
| `pages` | integer | `num_pages` at detail capture |
| `favorites_at_capture` | integer | `num_favorites` at detail capture |
| `age_hours_at_capture` | number | Detail capture time minus `upload_date`, in hours |
| `favorites_per_day` | number | `favorites_at_capture / (age_hours_at_capture / 24)`, rounded to one decimal |
| `jp_rank_today` | integer or blank | First-occurrence rank in captured `language:japanese&sort=popular-today` results |
| `jp_rank_week` | integer or blank | Same for `popular-week` |
| `jp_rank_month` | integer or blank | Same for `popular-month` (top five pages only) |
| `prior_english_evidence` | text | Previously observed English favorites for the series or artist |
| `english_status_at_capture` | text | Whether a matching English upload was found; for 706293, notes the rough/MTL incumbent |
| `main_risk` | text | Main reason the bet could fail |

## `data/english_translation_checks.csv`

| Column | Meaning |
|---|---|
| `gallery_id` | Japanese or bilingual raw upload being evaluated |
| `checked_on_utc` | Date of the check |
| `english_status` | `none_found`, `exists_rough`, or `exists_usable` |
| `english_gallery_id` | Matching English upload if one was found |
| `english_pages` | Page count of the English upload |
| `english_favorites` | Frozen English favorite count |
| `rough_or_mtl` | `yes` for the rough/MTL incumbent at 706907; `no` for the usable human edition at 644972; blank when none exists |
| `notes` | Match method or decision note |

The rows for **646277** and its English edition **644972** are a case study, not
part of the shortlist. The existing English was judged usable/non-MTL; the newer
Japanese upload adds one page, so the work was skipped.

## `data/popular_now_observations.csv`

| Column | Meaning |
|---|---|
| `captured_at_utc` | Coarse capture timestamp (rounded to the minute observed in the session) |
| `position` | 1–5, order returned by `GET /api/v2/galleries/popular` |
| `gallery_id` | Gallery ID |
| `pages` | Page count at capture |
| `favorites` | Favorite count at capture |
| `title` | Short display title |
| `english_tag` | Whether the gallery carried the English tag at detail check |

Each capture has exactly five rows. The second capture is included only to show
that the block moved within the session; it was not used to rank candidates.

## `data/archive_baseline.json`

Aggregate results reported by the separate archive study:

- `capture_database_successful_captures`: 533 valid captured front pages in the
  database at the time of this snapshot.
- `reported_model_sample_captures`: 508 captures in an earlier reported model
  sample. The difference reflects dataset evolution; neither is presented as a
  live count.
- `uploaded_galleries_observed`: 8,118.
- `english_title_uploads`, `other_uploads`: hits / total / rate.
- `dense_window`: estimates from a 209-capture, ten-day dense archive window.
- `within_english_model`: held-out statistics from a small exploratory model.
- `caveats`: limitations that prevent treating the archive figures as a
  production model.

## `data/screening_exclusions.csv`

Examples of raw works that ranked higher than some shortlisted picks but were
excluded for minor-coded/incest/school-coded tags.

| Column | Meaning |
|---|---|
| `gallery_id` | Raw Japanese gallery ID |
| `jp_rank_today` | Rank in the captured raw `popular-today` ordering |
| `pages` | Page count |
| `favorites_at_capture` | Frozen favorite count |
| `exclusion_reason` | Tag combination that triggered the screen |
