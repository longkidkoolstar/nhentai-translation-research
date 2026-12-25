# Decision log and corrections

This is the canonical record of changes to the recommendation. Where an earlier
chat summary conflicts with this file, **this file wins**.

## 2026-12-21 — initial snapshot

- Pulled live Popular Now and Japanese-language daily, weekly and monthly raw
  rankings.
- Fetched detail metadata and English-side evidence for candidates.
- Initial shortlist: **707103, 706293, 707214, 707428, 706886**; reserve
  **707088**.

## Correction 1 — 706293 already had an English upload

- A later artist-catalogue check found **706907** (*I Collect the Tuition Fee With
  My Body!*): the English translation of 706293. It was uploaded 2026-12-18 and
  had about 5.9k favorites at the later check.
- The first title-fragment English search missed it because the English title was
  fully localized and did not retain the romanized Japanese title.
- First reaction: remove 706293 as a duplicate and promote reserve 707088.

**Lesson:** search by artist and page count as well as title; a localized title
can defeat exact-title matching.

## Correction 2 — “English exists” is not binary

- The project owner noted that the English upload for the suggested title is an
  MTL/rough translation and that its own group has previously outperformed MTL
  releases with a quality re-translation, citing **LKK•Scans**.
- 706907 indeed carries the `rough translation` tag. LKK's public favorites record
  includes multiple 40k+ entries, and a later LKK re-release of *Cross My Heart*
  (49,900 favorites) sits far above an earlier English upload (13,674).
- **Decision:** treat a rough/MTL English incumbent as a quality-re-translation
  opportunity, not a disqualifier. **Restore 706293 to the shortlist at #2.**

The supporting detail is in
[`quality-retranslations.md`](quality-retranslations.md).

## Correction 3 — 646277 was not a clean MTL case

- The user-supplied gallery **646277** was reviewed. Its earlier English edition
  is **644972** (61 pages, ~11.5k favorites, April 2026); the newer Japanese
  commercial upload has 62 pages.
- An initial summary treated the existing English as potentially MTL and suggested
  a quality redo. The project owner then clarified that the existing English for
  646277 is usable/non-MTL, not MTL.
- **Decision:** skip 646277. The existing human translation leaves only a
  one-page incremental gap, and the raw is roughly eight months old.

## Final state at publication

| Order | Gallery | Status |
|---:|---:|---|
| 1 | 707103 | shortlist |
| 2 | 706293 | shortlist; rough/MTL English incumbent |
| 3 | 707214 | shortlist |
| 4 | 707428 | shortlist |
| 5 | 706886 | shortlist |
| reserve | 707088 | reserve |
| — | 646277 | skipped: usable human English edition exists |

## Other cautions recorded after publication review

- The Popular Now block changed during the session: 706645 left the fifth slot
  and 707543 entered before 01:36 UTC. The frozen snapshot is the first
  observation; this does not alter the shortlist ranking.
- The project owner's LKK favorites are reputation evidence, not a controlled
  causal estimate or a guarantee.
- No probability is calibrated. The earlier “#2” etc. are orderings of
  conviction, not probabilities.
