from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from fastapi import APIRouter, Query
from pydantic import BaseModel

from backend.app.services.content_classifier import get_categories
from backend.app.services.elasticsearch import CONTENT_ITEMS_INDEX, WATCH_TIME_INDEX, get_es_client

router = APIRouter(prefix="/api/consumption_stats", tags=["consumption_stats"])

# Category key for watched items with no category (unclassified, or deleted since).
UNCATEGORIZED = "Uncategorized"


class HourlyBucket(BaseModel):
    hour: str  # local ISO-8601 hour start, e.g. "2026-09-19T14:00:00-07:00"
    date: str  # local date, "2026-09-19"
    hour_of_day: int  # 0-23, local
    minutes: float
    minutes_by_type: dict[str, float]
    # Each watched item's *current* category. Only hours recorded since per-item
    # tracking began (2026-12-19) have any; the rest of `minutes` is unattributed.
    minutes_by_category: dict[str, float]


class HourlyConsumptionResponse(BaseModel):
    generated_at: str
    timezone: str
    categories: list[str]  # taxonomy labels, in display order
    today_total_minutes: float
    yesterday_total_minutes: float
    today: list[HourlyBucket]
    yesterday: list[HourlyBucket]


class DailyBucket(BaseModel):
    date: str  # local date, "2026-09-19"
    minutes: float
    minutes_by_type: dict[str, float]
    minutes_by_category: dict[str, float]


class HourOfDayBucket(BaseModel):
    hour_of_day: int  # 0-23, local
    avg_minutes: float  # mean per day over the range
    avg_minutes_by_type: dict[str, float]
    avg_minutes_by_category: dict[str, float]


class RangeConsumptionResponse(BaseModel):
    generated_at: str
    timezone: str
    categories: list[str]  # taxonomy labels, in display order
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


async def _fetch_hours(gte: datetime, lt: datetime) -> list[dict]:
    """Every watch-time doc (one per UTC hour with any watching) in [gte, lt).
    Paged with search_after: a year plus its comparison period can pass the
    10k hit cap."""
    es = get_es_client()
    docs: list[dict] = []
    search_after = None
    while True:
        body: dict = {
            "query": {"range": {"hour": {"gte": gte.isoformat(), "lt": lt.isoformat()}}},
            "sort": [{"hour": "asc"}],
            "size": 5000,
        }
        if search_after:
            body["search_after"] = search_after
        resp = await es.search(index=WATCH_TIME_INDEX, body=body)
        hits = resp["hits"]["hits"]
        docs.extend(h["_source"] for h in hits)
        if len(hits) < 5000:
            return docs
        search_after = hits[-1]["sort"]


async def _item_categories(docs: list[dict]) -> dict[str, str]:
    """Current category label of every item watched in `docs`."""
    ids = sorted({i for d in docs for i in (d.get("by_item") or {})})
    if not ids:
        return {}
    es = get_es_client()
    out: dict[str, str] = {}
    for start in range(0, len(ids), 1000):
        resp = await es.mget(
            index=CONTENT_ITEMS_INDEX, ids=ids[start : start + 1000], source_includes=["category"]
        )
        for d in resp["docs"]:
            out[d["_id"]] = (d.get("_source") or {}).get("category") or UNCATEGORIZED
    return out


def _by_category(doc: dict, item_category: dict[str, str]) -> dict[str, float]:
    """Seconds per category in one watch-time doc."""
    out: dict[str, float] = {}
    for item_id, secs in (doc.get("by_item") or {}).items():
        cat = item_category.get(item_id, UNCATEGORIZED)
        out[cat] = out.get(cat, 0.0) + secs
    return out


def _add(into: dict[str, float], more: dict[str, float]) -> None:
    for k, v in more.items():
        into[k] = into.get(k, 0.0) + v


def _minutes(secs: dict[str, float], divisor: float = 1, ndigits: int = 1) -> dict[str, float]:
    return {k: round(v / 60 / divisor, ndigits) for k, v in secs.items()}


def _local(doc: dict, zone: ZoneInfo) -> datetime:
    return datetime.fromisoformat(doc["hour"].replace("Z", "+00:00")).astimezone(zone)


def summarize_range(
    docs: list[dict],
    zone: ZoneInfo,
    start: date,
    end: date,
    previous_start: date,
    item_category: dict[str, str] | None = None,
) -> tuple[float, list[DailyBucket], list[HourOfDayBucket]]:
    """Fold hourly watch-time docs (UTC `hour`, seconds) into local days and
    local hour-of-day averages for start..end, and total the previous period
    (previous_start..start-1). Days with nothing watched still get a bucket."""
    item_category = item_category or {}
    days = (end - start).days + 1
    day_secs: dict[date, float] = {start + timedelta(days=i): 0.0 for i in range(days)}
    day_types: dict[date, dict[str, float]] = {d: {} for d in day_secs}
    day_cats: dict[date, dict[str, float]] = {d: {} for d in day_secs}
    hod_secs = [0.0] * 24
    hod_types: list[dict[str, float]] = [{} for _ in range(24)]
    hod_cats: list[dict[str, float]] = [{} for _ in range(24)]
    previous_secs = 0.0

    for doc in docs:
        local = _local(doc, zone)
        d = local.date()
        secs = doc.get("total_seconds", 0.0) or 0.0
        if previous_start <= d < start:
            previous_secs += secs
            continue
        if d not in day_secs:
            continue
        types = doc.get("by_type") or {}
        cats = _by_category(doc, item_category)
        day_secs[d] += secs
        hod_secs[local.hour] += secs
        _add(day_types[d], types)
        _add(hod_types[local.hour], types)
        _add(day_cats[d], cats)
        _add(hod_cats[local.hour], cats)

    daily = [
        DailyBucket(
            date=d.isoformat(),
            minutes=round(day_secs[d] / 60, 1),
            minutes_by_type=_minutes(day_types[d]),
            minutes_by_category=_minutes(day_cats[d]),
        )
        for d in sorted(day_secs)
    ]
    by_hour = [
        HourOfDayBucket(
            hour_of_day=h,
            avg_minutes=round(hod_secs[h] / 60 / days, 2),
            avg_minutes_by_type=_minutes(hod_types[h], days, 2),
            avg_minutes_by_category=_minutes(hod_cats[h], days, 2),
        )
        for h in range(24)
    ]
    return round(previous_secs / 60, 1), daily, by_hour


async def _category_labels() -> list[str]:
    return [c["label"] for c in await get_categories()]


@router.get("/range/", response_model=RangeConsumptionResponse)
async def range_consumption(
    days: int = Query(default=7, ge=1, le=366, description="Number of local days ending today"),
    tz: str = Query(default="UTC", description="IANA timezone name, e.g. America/Los_Angeles"),
):
    """Watch time over the last `days` local days (today included): a bucket
    per day, the average minutes per hour of day, and the total for the
    equal-length period just before, for comparison. Each is broken down by
    content type and by the watched items' current category."""
    zone, tz = _zone(tz)
    today = datetime.now(zone).date()
    start = today - timedelta(days=days - 1)
    previous_start = start - timedelta(days=days)

    def local_midnight(d: date) -> datetime:
        return datetime(d.year, d.month, d.day, tzinfo=zone)

    docs = await _fetch_hours(local_midnight(previous_start), local_midnight(today + timedelta(days=1)))
    item_category = await _item_categories(docs)
    previous, daily, by_hour = summarize_range(docs, zone, start, today, previous_start, item_category)

    return RangeConsumptionResponse(
        generated_at=datetime.now(timezone.utc).isoformat(),
        timezone=tz,
        categories=await _category_labels(),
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
    zone, tz = _zone(tz)

    now_local = datetime.now(zone)
    today_start_local = now_local.replace(hour=0, minute=0, second=0, microsecond=0)
    yesterday_start_local = today_start_local - timedelta(days=1)
    range_start_utc = yesterday_start_local.astimezone(timezone.utc)
    range_end_utc = (today_start_local + timedelta(days=1)).astimezone(timezone.utc)

    docs = await _fetch_hours(range_start_utc, range_end_utc)
    item_category = await _item_categories(docs)
    docs_by_hour_utc = {_local(d, timezone.utc).isoformat(): d for d in docs}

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
            minutes_by_type=_minutes(doc.get("by_type") or {}),
            minutes_by_category=_minutes(_by_category(doc, item_category)),
        )
        if bucket.date == today_date:
            today.append(bucket)
        elif bucket.date == yesterday_date:
            yesterday.append(bucket)
        slot += timedelta(hours=1)

    return HourlyConsumptionResponse(
        generated_at=datetime.now(timezone.utc).isoformat(),
        timezone=tz,
        categories=await _category_labels(),
        today_total_minutes=round(sum(b.minutes for b in today), 1),
        yesterday_total_minutes=round(sum(b.minutes for b in yesterday), 1),
        today=today,
        yesterday=yesterday,
    )
