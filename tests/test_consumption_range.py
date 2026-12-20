"""Unit tests for folding hourly watch-time docs into a local-day range."""

from __future__ import annotations

from datetime import date
from zoneinfo import ZoneInfo

from backend.app.routers.consumption_stats import summarize_range

NY = ZoneInfo("America/New_York")


def _doc(hour_utc: str, secs: float, **by_type: float) -> dict:
    return {"hour": hour_utc, "total_seconds": secs, "by_type": by_type}


def test_hours_are_bucketed_by_local_day_not_utc_day():
    # 02:00 UTC on Dec 19 is 21:00 on Dec 18 in New York.
    docs = [_doc("2026-12-19T02:00:00.000Z", 600, youtube_channel=600)]
    _, daily, by_hour = summarize_range(
        docs, NY, date(2026, 12, 18), date(2026, 12, 19), date(2026, 12, 16)
    )
    assert [(b.date, b.minutes) for b in daily] == [("2026-12-18", 10.0), ("2026-12-19", 0.0)]
    assert daily[0].minutes_by_type == {"youtube_channel": 10.0}
    assert by_hour[21].avg_minutes == 5.0  # 10 min over a 2-day range


def test_every_day_gets_a_bucket_and_previous_period_is_totalled_separately():
    docs = [
        _doc("2026-12-10T15:00:00.000Z", 1200),  # previous period
        _doc("2026-12-17T15:00:00.000Z", 300, podcast=300),
        _doc("2026-12-01T15:00:00.000Z", 9999),  # before the previous period
    ]
    previous, daily, _ = summarize_range(
        docs, NY, date(2026, 12, 13), date(2026, 12, 19), date(2026, 12, 6)
    )
    assert previous == 20.0
    assert len(daily) == 7
    assert sum(b.minutes for b in daily) == 5.0


def test_hour_of_day_has_all_24_hours():
    _, _, by_hour = summarize_range([], NY, date(2026, 12, 19), date(2026, 12, 19), date(2026, 12, 18))
    assert [b.hour_of_day for b in by_hour] == list(range(24))
    assert all(b.avg_minutes == 0 for b in by_hour)


def test_watch_time_is_attributed_to_each_items_current_category():
    docs = [
        {
            "hour": "2026-12-19T15:00:00+00:00",
            "total_seconds": 900,
            "by_type": {"video": 900},
            "by_item": {"a": 600, "b": 120, "gone": 60},
        },
        _doc("2026-12-18T15:00:00.000Z", 300),  # before per-item tracking: unattributed
    ]
    cats = {"a": "AI and Software", "b": "Humor"}  # "gone" was deleted
    _, daily, by_hour = summarize_range(
        docs, NY, date(2026, 12, 18), date(2026, 12, 19), date(2026, 12, 16), cats
    )
    assert daily[0].minutes_by_category == {}
    assert daily[1].minutes_by_category == {"AI and Software": 10.0, "Humor": 2.0, "Uncategorized": 1.0}
    assert daily[1].minutes == 15.0  # the remaining 2 min stays unattributed
    assert by_hour[10].avg_minutes_by_category["AI and Software"] == 5.0
