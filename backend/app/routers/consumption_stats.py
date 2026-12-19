from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from fastapi import APIRouter, Query
from pydantic import BaseModel

from backend.app.services.elasticsearch import WATCH_TIME_INDEX, get_es_client
from backend.app.services.watch_time_tracker import KNOWN_TYPES

router = APIRouter(prefix="/api/consumption_stats", tags=["consumption_stats"])


class HourlyBucket(BaseModel):
    hour: str  # local ISO-8601 hour start, e.g. "2026-09-19T14:00:00-07:00"
    date: str  # local date, "2026-09-19"
    hour_of_day: int  # 0-23, local
    minutes: float
    minutes_by_type: dict[str, float]


class HourlyConsumptionResponse(BaseModel):
    generated_at: str
    timezone: str
    today_total_minutes: float
    yesterday_total_minutes: float
    today: list[HourlyBucket]
    yesterday: list[HourlyBucket]


class DailyBucket(BaseModel):
    date: str  # local date, "2026-09-19"
    minutes: float
    minutes_by_type: dict[str, float]


class HourOfDayBucket(BaseModel):
    hour_of_day: int  # 0-23, local
    avg_minutes: float  # mean per day over the range
    avg_minutes_by_type: dict[str, float]


class RangeConsumptionResponse(BaseModel):
    generated_at: str
    timezone: str
    days: int
    start_date: str  # first local date in the range (inclusive)
    end_date: str  # today, local (inclusive)
    total_minutes: float
    previous_total_minutes: float  # the equal-length period just before
    daily: list[DailyBucket]
    by_hour_of_day: list[HourOfDayBucket]


def _zone(tz: str) -> tuple[ZoneInfo, str]:
    try:
        return ZoneInfo(tz), tz
    except (ZoneInfoNotFoundError, ValueError):
        return ZoneInfo("UTC"), "UTC"


def summarize_range(
    docs: list[dict], zone: ZoneInfo, start: date, end: date, previous_start: date
) -> tuple[float, list[DailyBucket], list[HourOfDayBucket]]:
    """Fold hourly watch-time docs (UTC `hour`, seconds) into local days and
    local hour-of-day averages for start..end, and total the previous period
    (previous_start..start-1). Days with nothing watched still get a bucket."""
    days = (end - start).days + 1
    day_secs: dict[date, float] = {start + timedelta(days=i): 0.0 for i in range(days)}
    day_types: dict[date, dict[str, float]] = {d: {} for d in day_secs}
    hod_secs = [0.0] * 24
    hod_types: list[dict[str, float]] = [{} for _ in range(24)]
    previous_secs = 0.0

    for doc in docs:
        local = datetime.fromisoformat(doc["hour"].replace("Z", "+00:00")).astimezone(zone)
        d = local.date()
        secs = doc.get("total_seconds", 0.0) or 0.0
        if previous_start <= d < start:
            previous_secs += secs
            continue
        if d not in day_secs:
            continue
        day_secs[d] += secs
        hod_secs[local.hour] += secs
        for k, v in (doc.get("by_type") or {}).items():
            day_types[d][k] = day_types[d].get(k, 0.0) + v
            hod_types[local.hour][k] = hod_types[local.hour].get(k, 0.0) + v

    daily = [
        DailyBucket(
            date=d.isoformat(),
            minutes=round(day_secs[d] / 60, 1),
            minutes_by_type={k: round(v / 60, 1) for k, v in day_types[d].items()},
        )
        for d in sorted(day_secs)
    ]
    by_hour = [
        HourOfDayBucket(
            hour_of_day=h,
            avg_minutes=round(hod_secs[h] / 60 / days, 2),
            avg_minutes_by_type={k: round(v / 60 / days, 2) for k, v in hod_types[h].items()},
        )
        for h in range(24)
    ]
    return round(previous_secs / 60, 1), daily, by_hour


@router.get("/range/", response_model=RangeConsumptionResponse)
async def range_consumption(
    days: int = Query(default=7, ge=1, le=366, description="Number of local days ending today"),
    tz: str = Query(default="UTC", description="IANA timezone name, e.g. America/Los_Angeles"),
):
    """Watch time over the last `days` local days (today included): a bucket
    per day, the average minutes per hour of day, and the total for the
    equal-length period just before, for comparison."""
    zone, tz = _zone(tz)
    today = datetime.now(zone).date()
    start = today - timedelta(days=days - 1)
    previous_start = start - timedelta(days=days)

    def local_midnight_utc(d: date) -> str:
        return datetime(d.year, d.month, d.day, tzinfo=zone).astimezone(timezone.utc).isoformat()

    es = get_es_client()
    resp = await es.search(
        index=WATCH_TIME_INDEX,
        body={
            "query": {
                "range": {
                    "hour": {
                        "gte": local_midnight_utc(previous_start),
                        "lt": local_midnight_utc(today + timedelta(days=1)),
                    }
                }
            },
            # A doc per UTC hour with any watching can pass the 10k hit cap over
            # a year plus its comparison period, so sum by hour in an aggregation.
            "size": 0,
            "aggs": {
                "hours": {
                    "date_histogram": {"field": "hour", "fixed_interval": "1h", "min_doc_count": 1},
                    "aggs": {
                        "total": {"sum": {"field": "total_seconds"}},
                        **{t: {"sum": {"field": f"by_type.{t}"}} for t in KNOWN_TYPES},
                    },
                }
            },
        },
    )
    docs = [
        {
            "hour": b["key_as_string"],
            "total_seconds": b["total"]["value"],
            "by_type": {t: b[t]["value"] for t in KNOWN_TYPES if b[t]["value"]},
        }
        for b in resp["aggregations"]["hours"]["buckets"]
    ]
    previous, daily, by_hour = summarize_range(docs, zone, start, today, previous_start)

    return RangeConsumptionResponse(
        generated_at=datetime.now(timezone.utc).isoformat(),
        timezone=tz,
        days=days,
        start_date=start.isoformat(),
        end_date=today.isoformat(),
        total_minutes=round(sum(b.minutes for b in daily), 1),
        previous_total_minutes=previous,
        daily=daily,
        by_hour_of_day=by_hour,
    )


@router.get("/hourly/", response_model=HourlyConsumptionResponse)
async def hourly_consumption(
    tz: str = Query(default="UTC", description="IANA timezone name, e.g. America/Los_Angeles"),
):
    """Minutes of content consumed per hour, for today and yesterday in the
    given timezone. Backed by aitube-watch-time, which the playback endpoint
    accumulates into as playhead updates arrive (see watch_time_tracker.py).
    Intended to be polled periodically (e.g. every 15 minutes) to track daily
    consumption as it happens.
    """
    try:
        zone = ZoneInfo(tz)
    except ZoneInfoNotFoundError:
        zone = ZoneInfo("UTC")
        tz = "UTC"

    now_local = datetime.now(zone)
    today_start_local = now_local.replace(hour=0, minute=0, second=0, microsecond=0)
    yesterday_start_local = today_start_local - timedelta(days=1)
    range_start_utc = yesterday_start_local.astimezone(timezone.utc)
    range_end_utc = (today_start_local + timedelta(days=1)).astimezone(timezone.utc)

    es = get_es_client()
    resp = await es.search(
        index=WATCH_TIME_INDEX,
        body={
            "query": {
                "range": {
                    "hour": {
                        "gte": range_start_utc.isoformat(),
                        "lt": range_end_utc.isoformat(),
                    }
                }
            },
            "sort": [{"hour": {"order": "asc"}}],
            "size": 100,
        },
    )
    docs_by_hour_utc = {hit["_source"]["hour"]: hit["_source"] for hit in resp["hits"]["hits"]}

    today: list[HourlyBucket] = []
    yesterday: list[HourlyBucket] = []
    today_date = today_start_local.date().isoformat()
    yesterday_date = yesterday_start_local.date().isoformat()

    slot = range_start_utc
    while slot < range_end_utc:
        doc = docs_by_hour_utc.get(slot.isoformat(), {})
        local_dt = slot.astimezone(zone)
        bucket = HourlyBucket(
            hour=local_dt.isoformat(),
            date=local_dt.date().isoformat(),
            hour_of_day=local_dt.hour,
            minutes=round(doc.get("total_seconds", 0.0) / 60, 1),
            minutes_by_type={
                k: round(v / 60, 1) for k, v in (doc.get("by_type") or {}).items()
            },
        )
        if bucket.date == today_date:
            today.append(bucket)
        elif bucket.date == yesterday_date:
            yesterday.append(bucket)
        slot += timedelta(hours=1)

    return HourlyConsumptionResponse(
        generated_at=datetime.now(timezone.utc).isoformat(),
        timezone=tz,
        today_total_minutes=round(sum(b.minutes for b in today), 1),
        yesterday_total_minutes=round(sum(b.minutes for b in yesterday), 1),
        today=today,
        yesterday=yesterday,
    )
