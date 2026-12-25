# Findings Report

**Snapshot:** 2026-12-21, approximately 00:15–00:47 UTC

**Subject:** English-translation candidates for nhentai's five-slot **Popular Now** block

**Status:** Exploratory, frozen, metadata-only; 18+ only

## 1. The question and the short answer

The original question was: *which Japanese-only works on nhentai, if translated
into English, are most likely to reach the front-page Popular Now block, based on
past behavior?*

The first thing the data says is that **nothing is guaranteed**. The block has five
slots, its placement is time-sensitive, and nhentai does not publish its ranking
formula. The recommendation below is therefore a **hand-ranked, evidence-weighted
shortlist**, not a promise and not a calibrated forecast.

The final shortlist, after the review documented in
[`docs/corrections.md`](docs/corrections.md), is:

1. **707103** — Ebi Hoppe / Galvalume Kouhan — *Gachi Koi Bitch Gal … 2*
2. **706293** — POTATO BOMB (ONEDOO) — *Jugyou Ryou wa Karada de Seikyuushimasu!*
3. **707214** — Oishiko — *Iine de Deatte Sokupako Kakutei! … “Attender”*
4. **707428** — Kurokawa Otogi / Otogi no Kuni no Soapland — *Yakitori to Sex de Kanpai*
5. **706886** — Nicoby — *I WANT CHU*

**Reserve:** **707088** — Misaki (sandau) — *Omae no Chinpo Kasette Itten no!!*

## 2. What Popular Now looked like at capture

The first live `GET /api/v2/galleries/popular` call returned exactly five items.
All five were English uploads:

| Position | ID | Pages | Favorites at first capture | Work |
|---:|---:|---:|---:|---|
| 1 | 707318 | 95 | 16,081 | *Netorare Paradox* (Hawk Bit / Kouji) |
| 2 | 706958 | 116 | 32,878 | *Otaku Tomodachi to no Sex wa Saikou ni Kimochi Ii 2.5* (Ringoya / Alp) |
| 3 | 706948 | 60 | 31,421 | *Caste Saijoui Gal …* (Kyockchokyock / Kyockcho) |
| 4 | 706461 | 77 | 54,509 | *Imouto ni 100-kai Nakadashi Shinai to Derarenai Heya* (Airandou) |
| 5 | 706645 | 28 | 27,710 | *Sex Kyokashou wa Yaburenai (1)* (Hanput) |

The source snapshot is in
[`data/popular_now_observations.csv`](data/popular_now_observations.csv). A second
look around 01:36 UTC found the fifth position had already changed: 706645 was out
and 707543 (*A Child Who Does Not Speak: Before Graduation*) was in, with 3,997
favorites at that moment. That turnover is a useful warning against treating a
single favorite-count threshold as a rule.

### What the five had in common

At the detail level, the first snapshot's five entries:

- were all tagged **English** and **translated**;
- were all tagged **big breasts**, **nakadashi**, **blowjob**, **ahegao**, and
  **big penis**;
- in four cases were tagged **original**;
- had long, broad tag sets and substantial page counts (28–116 pages).

This looks less like a single niche and more like a **high-volume, broad-appeal
adult doujin/manga profile** with enough tags to collect a wide audience. Those
observations describe the winners; they are not a causal model.

### Raw-to-English pairs visible in the live snapshot

At least four of the five Popular Now works had a direct Japanese raw counterpart
that was already visible in the Japanese-language weekly or monthly rankings:

| English upload | English favorites | Direct Japanese raw | Raw favorites | Approx. ratio |
|---|---:|---:|---:|---:|
| 707318 | 16,081 | 707077 | 2,443 | 6.6× |
| 706948 | 31,421 | 680751 | 5,476 | 5.7× |
| 706461 | 54,509 | 699297 | 8,424 | 6.5× |
| 706645 | 27,710 | 699699 | 1,794 | 15.4× |

The ratios are descriptive, not a causal “translation uplift”: translated uploads
receive far more exposure, and the timestamps and audiences differ. What they do
show is that **raw-side demand and English demand are often the same story
observed at two different scales**.

## 3. Archived-trends baseline

A separate exploratory archive study in the same workspace supplied context. It
parsed archived nhentai front pages, where the five popular IDs and the latest
uploads can both be observed. Its reported results were:

| Quantity | Value |
|---|---:|
| Successful archived captures | 533 in the capture database; 508 in the reported model sample |
| Uploaded galleries observed | 8,118 |
| Distinct works seen in Popular Now | 1,220 |
| Positive upload → later popular matches | 81 |
| P(popular \| English-title upload) | 66 / 1,340 = **4.93%** |
| P(popular \| other upload) | 15 / 6,778 = **0.22%** |
| English vs other ratio | ~**22×** |
| Dense window: new popular entries/day | 3.1 |
| Dense window: new uploads/day | ~185 |
| Implied base rate | 3.1 / 185 ≈ **1.7%** |
| Median Popular Now residency | **42.5 hours** |

The within-English model reported AUC 0.775 on held-out uploads, compared with
0.624 for the best simple text baseline; precision@25 was 12% versus 8%. Those
figures are promising but fragile: only 81 positives were available, some labels
were missed by sparse capture coverage, and artist-level features made the model
worse because there were only about 1.9 works per artist.

The machine-readable aggregate and caveats are in
[`data/archive_baseline.json`](data/archive_baseline.json). The raw archive
captures were not republished here because they are large and contain explicit
metadata; they are not required to check this shortlist.

### Interpretation

The historical result and the live snapshot point the same way:

1. **Translation is the dominant change.** An English upload is playing in a much
   larger pool than a Japanese-only upload.
2. **Translation alone is not enough.** Even within English uploads the base rate
   is low (roughly 4–5% in the archive sample), and only about 3.1 works replace
   the five slots per day.
3. **Prior raw demand is a useful pre-treatment anchor.** The raw's favorites are
   already visible before the translator acts, unlike the translated upload's
   favorites.
4. **Artist/series history adds information**, but with small sample sizes it is a
   judgment aid, not a guarantee.

## 4. Candidate discovery and screening

### 4.1 Ranking pulls

Japanese-language raw rankings were pulled from the public web API:

```text
GET /api/v2/search?query=language%3Ajapanese&sort=popular-today&page=N
GET /api/v2/search?query=language%3Ajapanese&sort=popular-week&page=N
GET /api/v2/search?query=language%3Ajapanese&sort=popular-month&page=N
```

The capture requested 20 pages per day/week window and five pages for the month
window. After de-duplicating gallery IDs that appeared on more than one page
(live rankings shifted during pagination), it yielded:

- **450** unique daily-ranked galleries
- **475** unique weekly-ranked galleries
- **125** unique monthly-ranked galleries
- **754** unique galleries across the three lists

For each candidate, `/api/v2/galleries/{id}?include=tags` supplied the full tag
names, page count, current favorite count, and `upload_date`. The derived
velocity was:

```text
favorites_per_day = favorites / (hours_since_upload / 24)
```

Rank alone and velocity alone each have weaknesses: ranks are ordinal and noisy,
while a very young upload has a volatile velocity estimate. Both were therefore
inspected together. The final scorecard is in
[`data/final_shortlist.csv`](data/final_shortlist.csv).

### 4.2 Adult-content screen

Recommendations were restricted to adult-coded material. Entries carrying
`loli`, `shota`/`shotacon`, incest, or school-uniform/student-coded tags were
removed. Some had more raw heat than the eventual shortlist. Examples recorded in
[`data/screening_exclusions.csv`](data/screening_exclusions.csv):

- **707431**, the #1 Japanese raw that day (90 pages, 1,345 favorites), was
  excluded for teacher/school-uniform/lactation tags.
- **707401** (#2 raw that day) had a school-gym-uniform tag.
- **707614** (#5) was tagged `shotacon`.
- **707607** (#6) carried school-uniform, mother/sister, incest, and `oyakodon`
  tags.
- **707104** (#15) had a school-uniform tag.

This is a curatorial filter, not a claim that every work with such a tag has the
same content. Tag sets can be incomplete or retrospective; anyone acting on the
list should check the work itself and the legal requirements in their
jurisdiction.

### 4.3 English-existence checks

English searches used distinctive title fragments and the artist catalogue,
usually with `language:english`, then the artist tag sorted by date or popularity.
No matching English upload was found for 707103, 707214, 707428, 706886, or
707088 at the capture time.

**706293** already had an English upload: **706907**, titled *I Collect the Tuition
Fee With My Body!* It was uploaded on 2026-12-18 and had about 5.9k favorites at
the later check. Its tag set includes `rough translation`. It is documented as an
MTL/rough release rather than a finished human translation. See Sections 5 and
[`docs/quality-retranslations.md`](docs/quality-retranslations.md).

**646277** was reviewed separately because it had a prior English edition
**644972** (*Married Woman's Part-time Loving Wife Work*, 61 pages, ~11.5k
favorites). The Japanese commercial upload has 62 pages. The prior English was
judged by the project owner to be a usable translation, not MTL. The incremental
English gap is therefore effectively one page, so 646277 is **skipped**. Details
are in [`docs/corrections.md`](docs/corrections.md).

## 5. How the final ranking was made

There was **no fitted model and no fixed numerical weighting**. The shortlist was
built with the following decision hierarchy:

1. **Hard screen:** adult-coded only; check the work is actually still a
   translation opportunity (no finished human English edition).
2. **Raw heat gate:** a candidate had to show meaningful current Japanese-side
   demand, ideally across more than one time window. Weekly rank was weighted more
   heavily than a single-hour daily reading; favorite velocity was used as a check
   on the ordinal rank.
3. **English transfer evidence:** previous English favorites for the same series
   or artist. A specific sequel was the strongest form; a repeated artist record
   was next; an artist with only modest English results was a caution.
4. **Reach and fit:** page count, tankoubon/doujinshi format, and broad tag
   coverage such as big breasts, one male/one female, original work, and the
   broad visual tags shared by the live winners.
5. **Risk adjustment:** youth of the snapshot, dependence on a sequel audience,
   existing rough/MTL competition, and the length of the read.

### Per-pick rationale

| Pick | Why it scored | Main risk |
|---:|---|---|
| **707103** | Its predecessor is an enormous English performer: **50,889 favorites**. The raw sequel has 1,003 favorites in ~38h and is in the weekly Japanese top 60. The follow-up audience is the clearest “standing demand” on the list. | Raw velocity is middle-of-pack; it depends on readers coming from part 1. |
| **706293** | Raw **#4 this week**, 64 pages, 2,894 favorites. ONEDOO has repeated English hits (36.9k, 31.1k, 18.1k). An existing rough English upload at ~5.9k after ~2.3 days suggests the title travels; a quality re-translation can compete for the same or a larger audience. | Must beat an existing English upload. “Artist had hits” is not a guarantee for this title. |
| **707214** | Raw **#4 today**, #12 this week, #87 this month; ~1,615 favorites/day, the highest velocity in the shortlist. Oishiko's best English entry has 22.2k favorites. 160-page original tankoubon gives the work more substance than a short one-shot. | Long tankoubon may convert more slowly; artist's big English hit is a parody, not a direct precedent. |
| **707428** | Raw **#10 today** after only ~18h, ~1,205 favorites/day. Kurokawa Otogi has a deep English record: 45.4k, 24.7k, 19.4k and several more above 7k. Broad original one-on-one work with 51 pages. | Very young snapshot: the velocity estimate could regress. |
| **706886** | Raw **#7 this week** with 2,767 favorites; 194-page tankoubon gives it the strongest long-form profile in the set. | Nicoby's best English result found was only ~8.8k; this is the highest-variance pick and is included partly for length + raw heat. |

**Reserve 707088:** 50 pages, 1,260 favorites, ~762 favorites/day, #35 today / #42
for the week. It is a clean adult original gyaru one-shot with no English match
found, but no meaningful prior English track record was established. It is the
first substitute if one wants more weight on raw velocity and less on English
history.

## 6. Quality-adjusted translation note

A purely programmatic “any English upload = skip” rule was too strict. The project
owner pointed out that MTL and lower-quality releases can be beaten by a careful
human translation, and cited the **LKK•Scans** record.

The public nhentai search for `language:english "LKK"` returned 166 entries at the
check, with the top of the popular ranking reaching roughly **65.2k, 60.3k, 55.5k
and 49.9k** favorites. One illustrative pair is *Cross My Heart*:

- earlier English upload **671546**: 13,674 favorites, 50 pages;
- later LKK•Scans upload **685147**: 49,900 favorites, same 50 pages.

This is selected, non-random evidence: the later upload also had timing and
discoverability advantages. It does show that “an English version exists” and “the
English market is satisfied” are not the same statement. The shortlist therefore
keeps 706293 with a noted MTL/rough incumbent, while skipping 646277 because its
existing human-quality edition leaves only a one-page increment.

## 7. Limitations

- **Five slots, one page, one snapshot.** The live observation is tiny and was
  moving while it was captured; the fifth slot changed during the session.
- **Favorites are cumulative and public.** They are an outcome of attention.
  View counts, click-through rates, reading completion, and conversion are not
  public.
- **No causal estimate.** Raw-to-English favorite ratios and LKK re-release
  comparisons are descriptive and affected by exposure, timing, audience size,
  and selection.
- **Sampling noise.** Ranks came from a capped API window, with dynamic
  pagination and some rate-limit retries; galleries that entered after the pull
  are not included.
- **English-gap detection is fallible.** A completely localized title can defeat
  keyword search. This happened with 706293/706907 and is logged as a correction.
- **The quality judgement is partly human.** “MTL” vs “usable human translation”
  is not exposed as a reliable structured field; tags and reader comments are
  imperfect.
- **The archive baseline is exploratory.** Its 81 positive labels are too few for
  stable high-dimensional modeling; capture coverage has holes.
- **No calibrated probability is assigned** to any listed title.

## 8. Practical takeaway

If the objective is a first-page shot, the strongest pattern is not “translate the
single hottest raw.” It is:

> **a fresh, adult-coded raw with real current Japanese demand + a specific
> English audience to inherit + a broad, readable release + a translation gap you
> can actually fill.**

707103 best matches the “inherited audience” leg of that sentence. 706293 best
combines raw rank, artist history and a rough incumbent. 707214 has the strongest
organic current heat; 707428 is the freshest strong artist precedent; 706886 is
the long-form swing.

Any actual translation decision should re-check the gallery status, rights,
content, and current ranking before starting. These numbers are a historical
audit trail, not a live signal.
