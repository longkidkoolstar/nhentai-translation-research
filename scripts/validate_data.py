#!/usr/bin/env python3
"""Validate the frozen, metadata-only data in this repository.

Standard library only. Makes no network requests and needs no credentials.
Run from the repository root or from any directory:

    python scripts/validate_data.py
"""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

EXPECTED_PRIMARY = [707103, 706293, 707214, 707428, 706886]
EXPECTED_RESERVE = 707088
EXPECTED_FIRST_POPULAR = [707318, 706958, 706948, 706461, 706645]


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def close(actual: float, expected: float, tolerance: float = 1e-4) -> bool:
    return abs(actual - expected) <= tolerance


def main() -> None:
    shortlist = read_csv("final_shortlist.csv")
    assert len(shortlist) == 6, f"expected 6 shortlist rows, got {len(shortlist)}"
    assert [int(row["pick_order"]) for row in shortlist] == [1, 2, 3, 4, 5, 6]
    assert [row["role"] for row in shortlist[:5]] == ["shortlist"] * 5
    assert shortlist[5]["role"] == "reserve"
    assert [int(row["gallery_id"]) for row in shortlist[:5]] == EXPECTED_PRIMARY
    assert int(shortlist[5]["gallery_id"]) == EXPECTED_RESERVE

    for row in shortlist:
        favorites = int(row["favorites_at_capture"])
        age_hours = float(row["age_hours_at_capture"])
        expected_velocity = favorites / (age_hours / 24)
        actual_velocity = float(row["favorites_per_day"])
        # age_hours_at_capture is rounded to two decimals in the public CSV;
        # allow for that rounding when recomputing the displayed velocity.
        assert close(actual_velocity, expected_velocity, tolerance=0.4), (
            row["gallery_id"],
            actual_velocity,
            expected_velocity,
        )
        assert int(row["pages"]) > 0
        assert row["prior_english_evidence"].strip()
        assert row["english_status_at_capture"].strip()
        for field in ("jp_rank_today", "jp_rank_week", "jp_rank_month"):
            if row[field].strip():
                assert int(row[field]) > 0

    by_id = {int(row["gallery_id"]): row for row in shortlist}
    assert "50,889" in by_id[707103]["prior_english_evidence"]
    assert "Rough/MTL" in by_id[706293]["english_status_at_capture"]

    checks = read_csv("english_translation_checks.csv")
    assert len(checks) == 7
    checks_by_id = {int(row["gallery_id"]): row for row in checks}
    assert checks_by_id[706293]["english_status"] == "exists_rough"
    assert int(checks_by_id[706293]["english_gallery_id"]) == 706907
    assert checks_by_id[706293]["rough_or_mtl"] == "yes"
    assert checks_by_id[646277]["english_status"] == "exists_usable"
    assert int(checks_by_id[646277]["english_gallery_id"]) == 644972
    assert checks_by_id[646277]["rough_or_mtl"] == "no"
    for row in checks:
        if row["english_status"] == "none_found":
            assert not row["english_gallery_id"].strip()

    popular = read_csv("popular_now_observations.csv")
    assert len(popular) == 10
    captures: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in popular:
        captures[row["captured_at_utc"]].append(row)
    assert len(captures) == 2
    for rows in captures.values():
        assert len(rows) == 5
        assert [int(row["position"]) for row in rows] == [1, 2, 3, 4, 5]
        assert len({row["gallery_id"] for row in rows}) == 5
    first = captures["2026-12-21T00:15:00Z"]
    assert [int(row["gallery_id"]) for row in first] == EXPECTED_FIRST_POPULAR
    assert all(row["english_tag"] == "yes" for row in first)
    second = captures["2026-12-21T01:36:00Z"]
    assert int(second[4]["gallery_id"]) == 707543
    assert int(second[4]["favorites"]) == 3997

    exclusions = read_csv("screening_exclusions.csv")
    assert len(exclusions) == 5
    assert [int(row["gallery_id"]) for row in exclusions] == [
        707431,
        707401,
        707614,
        707607,
        707104,
    ]

    with (DATA / "archive_baseline.json").open(encoding="utf-8") as handle:
        archive = json.load(handle)
    english = archive["english_title_uploads"]
    other = archive["other_uploads"]
    assert english["hits"] + other["hits"] == archive[
        "positive_upload_then_popular_matches"
    ]
    assert english["total"] + other["total"] == archive["uploaded_galleries_observed"]
    assert close(english["hits"] / english["total"], english["rate"], 1e-4)
    assert close(other["hits"] / other["total"], other["rate"], 1e-4)
    ratio = (english["hits"] / english["total"]) / (other["hits"] / other["total"])
    assert close(ratio, archive["english_vs_other_rate_ratio"], tolerance=0.05)
    dense = archive["dense_window"]
    implied = dense["new_popular_entries_per_day"] / dense["new_uploads_per_day"]
    assert close(implied, dense["implied_base_rate"], tolerance=0.001)
    observed = dense["observed_in_window"]
    assert close(observed["hits"] / observed["uploads"], observed["rate"], 1e-4)

    image_suffixes = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif"}
    media = [
        path.relative_to(ROOT)
        for path in ROOT.rglob("*")
        if path.is_file() and path.suffix.lower() in image_suffixes
    ]
    assert not media, f"unexpected image files: {media}"

    print("OK: 5 ranked picks + 1 reserve")
    print("OK: 2 Popular Now captures, 5 entries each")
    print("OK: favorite velocities and archive rates consistent")


if __name__ == "__main__":
    main()
