import { useEffect, useMemo, useRef, useState, type RefObject } from "react";
import { useSearchParams } from "react-router-dom";
import {
  getWatchTimeHourly,
  getWatchTimeRange,
  type WatchTimeHourlyResponse,
  type WatchTimeRangeResponse,
} from "../api/client";
import { ErrorBanner } from "./ErrorBanner";

// Validated 3-slot categorical palette (blue/orange/aqua), light+dark steps —
// see the dataviz skill's references/palette.md. Fixed order, never cycled.
// Keys are content item types, as the watch-time tracker records them.
const TYPE_META: Record<string, { label: string; light: string; dark: string }> = {
  video: { label: "Video", light: "#2a78d6", dark: "#3987e5" },
  podcast_episode: { label: "Podcast", light: "#eb6834", dark: "#d95926" },
  article: { label: "Article", light: "#1baf7a", dark: "#199e70" },
};

// Watch time with no type: everything recorded before 2026-12-19, when the
// tracker was matching the wrong type names. Neutral, last in the stack.
const UNATTRIBUTED = { label: "Unattributed", light: "#9ca3af", dark: "#6b7280" };

const TODAY_COLOR = { light: "#2a78d6", dark: "#3987e5" };
const YESTERDAY_COLOR = { light: "#9ca3af", dark: "#6b7280" };

const REFRESH_INTERVAL_MS = 60_000;

// 1d is the hourly today-vs-yesterday view; the rest are local-day ranges ending today.
const RANGES = [
  { key: "1d", label: "1d", days: 1, noun: "day" },
  { key: "7d", label: "7d", days: 7, noun: "7 days" },
  { key: "1m", label: "1m", days: 30, noun: "30 days" },
  { key: "1y", label: "1y", days: 365, noun: "year" },
] as const;
type RangeKey = (typeof RANGES)[number]["key"];

const HOUR_TICKS = [0, 3, 6, 9, 12, 15, 18, 21];

function hourTickText(hour: number): string {
  if (hour === 0) return "12a";
  if (hour === 12) return "12p";
  return hour < 12 ? `${hour}a` : `${hour - 12}p`;
}

function formatMinutes(minutes: number): string {
  const h = Math.floor(minutes / 60);
  const m = Math.round(minutes % 60);
  if (h === 0) return `${m}m`;
  return `${h}h ${m}m`;
}

function themeColors() {
  const isDark = document.documentElement.getAttribute("data-theme") === "dark";
  return {
    isDark,
    paper: isDark ? "#0f0f0f" : "#ffffff",
    font: isDark ? "#e5e5e5" : "#1a1a1a",
    grid: isDark ? "#333" : "#e5e5e5",
  };
}

type Theme = ReturnType<typeof themeColors>;

// Renders a Plotly chart into `ref` whenever `build`'s inputs (`deps`) change.
function usePlot(
  ref: RefObject<HTMLDivElement | null>,
  build: ((t: Theme) => { traces: any[]; layout: any }) | null,
  deps: unknown[],
) {
  useEffect(() => {
    if (!build || !ref.current) return;
    let disposed = false;
    const plotEl = ref.current;
    (async () => {
      const Plotly = (await import("plotly.js-dist-min")).default;
      if (disposed) return;
      const t = themeColors();
      const { traces, layout } = build(t);
      await Plotly.react(
        plotEl,
        traces,
        { paper_bgcolor: t.paper, plot_bgcolor: t.paper, ...layout },
        { displaylogo: false, responsive: true },
      );
    })().catch((e) => console.error("watch-time plot failed", e));
    return () => {
      disposed = true;
      import("plotly.js-dist-min").then((m) => {
        try {
          (m.default as any).purge(plotEl);
        } catch {
          /* noop */
        }
      });
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);
}

function hourAxis(t: Theme) {
  return {
    tickvals: HOUR_TICKS,
    ticktext: HOUR_TICKS.map(hourTickText),
    gridcolor: t.grid,
    color: t.font,
    range: [-0.5, 23.5],
  };
}

function minutesAxis(t: Theme, text = "minutes watched") {
  return {
    title: { text, font: { color: t.font, size: 11 } },
    gridcolor: t.grid,
    zerolinecolor: t.grid,
    color: t.font,
    rangemode: "tozero",
  };
}

// One stacked-bar trace per content type that has any time in `rows`, plus an
// "Unattributed" trace for whatever part of each total has no type.
function stackedTypeTraces<R>(
  rows: R[],
  x: (r: R) => string | number,
  total: (r: R) => number,
  byType: (r: R) => Record<string, number>,
  t: Theme,
  unit: string,
): any[] {
  const traces: any[] = Object.keys(TYPE_META)
    .filter((type) => rows.some((r) => (byType(r)[type] ?? 0) > 0))
    .map((type) => ({
      x: rows.map(x),
      y: rows.map((r) => byType(r)[type] ?? 0),
      name: TYPE_META[type].label,
      type: "bar",
      marker: { color: t.isDark ? TYPE_META[type].dark : TYPE_META[type].light },
      hovertemplate: `%{y:.0f} ${unit}<extra>${TYPE_META[type].label}</extra>`,
    }));
  const rest = rows.map((r) => {
    const typed = Object.keys(TYPE_META).reduce((sum, type) => sum + (byType(r)[type] ?? 0), 0);
    return Math.max(0, total(r) - typed);
  });
  if (rest.some((v) => v >= 0.1)) {
    traces.push({
      x: rows.map(x),
      y: rest,
      name: UNATTRIBUTED.label,
      type: "bar",
      marker: { color: t.isDark ? UNATTRIBUTED.dark : UNATTRIBUTED.light },
      hovertemplate: `%{y:.0f} ${unit}<extra>${UNATTRIBUTED.label}</extra>`,
    });
  }
  return traces;
}

// Sums daily buckets into weeks starting Monday, for the 1y view.
function weekly(daily: WatchTimeRangeResponse["daily"]): WatchTimeRangeResponse["daily"] {
  const weeks = new Map<string, WatchTimeRangeResponse["daily"][number]>();
  for (const d of daily) {
    const dt = new Date(`${d.date}T00:00:00`);
    dt.setDate(dt.getDate() - ((dt.getDay() + 6) % 7));
    const key = `${dt.getFullYear()}-${String(dt.getMonth() + 1).padStart(2, "0")}-${String(dt.getDate()).padStart(2, "0")}`;
    const w = weeks.get(key) ?? { date: key, minutes: 0, minutes_by_type: {} };
    w.minutes += d.minutes;
    for (const [k, v] of Object.entries(d.minutes_by_type)) {
      w.minutes_by_type[k] = (w.minutes_by_type[k] ?? 0) + v;
    }
    weeks.set(key, w);
  }
  return [...weeks.values()];
}

function percentChange(now: number, before: number): string | null {
  if (before <= 0) return null;
  const pct = Math.round(((now - before) / before) * 100);
  return `${pct > 0 ? "+" : ""}${pct}%`;
}

function DayView({ data }: { data: WatchTimeHourlyResponse }) {
  const compareRef = useRef<HTMLDivElement | null>(null);
  const breakdownRef = useRef<HTMLDivElement | null>(null);
  const hours = Array.from({ length: 24 }, (_, h) => h);

  // Today vs Yesterday: two-line comparison by hour-of-day (a highlighted
  // subject against a neutral baseline — not a full categorical palette).
  usePlot(
    compareRef,
    (t) => {
      const today = t.isDark ? TODAY_COLOR.dark : TODAY_COLOR.light;
      const yesterday = t.isDark ? YESTERDAY_COLOR.dark : YESTERDAY_COLOR.light;
      const byHour = (buckets: WatchTimeHourlyResponse["today"]) => {
        const m = new Map(buckets.map((b) => [b.hour_of_day, b.minutes]));
        return hours.map((h) => m.get(h) ?? 0);
      };
      return {
        traces: [
          {
            x: hours,
            y: byHour(data.yesterday),
            name: "Yesterday",
            type: "scatter",
            mode: "lines",
            line: { color: yesterday, width: 2, dash: "dot" },
            hovertemplate: "%{y:.0f} min<extra>Yesterday</extra>",
          },
          {
            x: hours,
            y: byHour(data.today),
            name: "Today",
            type: "scatter",
            mode: "lines+markers",
            line: { color: today, width: 2 },
            marker: { color: today, size: 6 },
            hovertemplate: "%{y:.0f} min<extra>Today</extra>",
          },
        ],
        layout: {
          height: 340,
          margin: { l: 45, r: 10, t: 10, b: 40 },
          showlegend: true,
          legend: { orientation: "h", y: -0.2, font: { color: t.font, size: 11 } },
          xaxis: hourAxis(t),
          yaxis: minutesAxis(t),
          hovermode: "x unified",
        },
      };
    },
    [data],
  );

  // Today by content type: composition, stacked bar.
  usePlot(
    breakdownRef,
    (t) => {
      const byHour = new Map(data.today.map((b) => [b.hour_of_day, b]));
      const rows = hours.map((h) => byHour.get(h) ?? { hour_of_day: h, minutes: 0, minutes_by_type: {} });
      const traces = stackedTypeTraces(rows, (r) => r.hour_of_day, (r) => r.minutes, (r) => r.minutes_by_type, t, "min");
      return {
        traces,
        layout: {
          height: 300,
          barmode: "stack",
          margin: { l: 45, r: 10, t: 10, b: 40 },
          showlegend: traces.length > 1,
          legend: { orientation: "h", y: -0.25, font: { color: t.font, size: 11 } },
          bargap: 0.15,
          xaxis: hourAxis(t),
          yaxis: minutesAxis(t),
        },
      };
    },
    [data],
  );

  return (
    <>
      <div className="watch-time-stat-strip">
        <div className="watch-time-stat-tile">
          <strong>{formatMinutes(data.today_total_minutes)}</strong>
          <span>Today so far</span>
        </div>
        <div className="watch-time-stat-tile">
          <strong>{formatMinutes(data.yesterday_total_minutes)}</strong>
          <span>Yesterday</span>
        </div>
      </div>

      <section className="watch-time-chart-block">
        <h3>Today vs Yesterday</h3>
        <p className="watch-time-chart-caption">Minutes watched by hour of day, local time.</p>
        <div ref={compareRef} />
      </section>

      <section className="watch-time-chart-block">
        <h3>Today by Source</h3>
        <p className="watch-time-chart-caption">Composition of today's watch time by content type.</p>
        <div ref={breakdownRef} />
      </section>
    </>
  );
}

function RangeView({ data, noun }: { data: WatchTimeRangeResponse; noun: string }) {
  const periodRef = useRef<HTMLDivElement | null>(null);
  const hourRef = useRef<HTMLDivElement | null>(null);
  const byWeek = data.days > 60;
  const periods = byWeek ? weekly(data.daily) : data.daily;
  const change = percentChange(data.total_minutes, data.previous_total_minutes);
  const fmtDate = (d: string) =>
    new Date(`${d}T00:00:00`).toLocaleDateString(undefined, { month: "short", day: "numeric" });

  usePlot(
    periodRef,
    (t) => {
      const traces = stackedTypeTraces(periods, (p) => p.date, (p) => p.minutes, (p) => p.minutes_by_type, t, "min");
      return {
        traces,
        layout: {
          height: 320,
          barmode: "stack",
          margin: { l: 45, r: 10, t: 10, b: 40 },
          showlegend: traces.length > 1,
          legend: { orientation: "h", y: -0.2, font: { color: t.font, size: 11 } },
          bargap: 0.15,
          xaxis: { type: "date", gridcolor: t.grid, color: t.font },
          yaxis: minutesAxis(t),
          hovermode: "x unified",
        },
      };
    },
    [data],
  );

  usePlot(
    hourRef,
    (t) => {
      const rows = data.by_hour_of_day;
      const traces = stackedTypeTraces(
        rows,
        (r) => r.hour_of_day,
        (r) => r.avg_minutes,
        (r) => r.avg_minutes_by_type,
        t,
        "min/day",
      );
      return {
        traces,
        layout: {
          height: 300,
          barmode: "stack",
          margin: { l: 45, r: 10, t: 10, b: 40 },
          showlegend: traces.length > 1,
          legend: { orientation: "h", y: -0.25, font: { color: t.font, size: 11 } },
          bargap: 0.15,
          xaxis: hourAxis(t),
          yaxis: minutesAxis(t, "avg minutes per day"),
        },
      };
    },
    [data],
  );

  return (
    <>
      <div className="watch-time-stat-strip">
        <div className="watch-time-stat-tile">
          <strong>{formatMinutes(data.total_minutes)}</strong>
          <span>
            {fmtDate(data.start_date)} – {fmtDate(data.end_date)}
          </span>
        </div>
        <div className="watch-time-stat-tile">
          <strong>{formatMinutes(data.total_minutes / data.days)}</strong>
          <span>Daily average</span>
        </div>
        <div className="watch-time-stat-tile">
          <strong>{change ?? "—"}</strong>
          <span>
            vs previous {noun} ({formatMinutes(data.previous_total_minutes)})
          </span>
        </div>
      </div>

      <section className="watch-time-chart-block">
        <h3>{byWeek ? "Minutes per Week" : "Minutes per Day"}</h3>
        <p className="watch-time-chart-caption">
          Watch time {byWeek ? "per week (starting Monday)" : "per day"} by content type.
        </p>
        <div ref={periodRef} />
      </section>

      <section className="watch-time-chart-block">
        <h3>Average by Hour of Day</h3>
        <p className="watch-time-chart-caption">
          Average minutes watched in each hour across the last {noun}, local time.
        </p>
        <div ref={hourRef} />
      </section>
    </>
  );
}

export function WatchTimePage() {
  const [searchParams, setSearchParams] = useSearchParams();
  const rangeParam = searchParams.get("range");
  const range = RANGES.find((r) => r.key === rangeParam) ?? RANGES[0];

  const [dayData, setDayData] = useState<WatchTimeHourlyResponse | null>(null);
  const [rangeData, setRangeData] = useState<WatchTimeRangeResponse | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  const tz = useMemo(() => {
    try {
      return Intl.DateTimeFormat().resolvedOptions().timeZone;
    } catch {
      return "UTC";
    }
  }, []);

  useEffect(() => {
    let cancel = false;
    const load = (isFirst: boolean) => {
      if (isFirst) {
        setLoading(true);
        setError("");
      }
      const req =
        range.key === "1d"
          ? getWatchTimeHourly(tz).then((resp) => !cancel && setDayData(resp))
          : getWatchTimeRange(range.days, tz).then((resp) => !cancel && setRangeData(resp));
      req
        .catch((e) => !cancel && setError(String(e?.message || e)))
        .finally(() => !cancel && isFirst && setLoading(false));
    };
    load(true);
    const interval = setInterval(() => load(false), REFRESH_INTERVAL_MS);
    return () => {
      cancel = true;
      clearInterval(interval);
    };
  }, [tz, range.key, range.days]);

  const selectRange = (key: RangeKey) => {
    setSearchParams(key === "1d" ? {} : { range: key }, { replace: true });
  };

  let body: React.ReactNode = null;
  if (loading) body = <p>Loading watch time…</p>;
  else if (error) body = <ErrorBanner error={error} />;
  else if (range.key === "1d" && dayData) body = <DayView data={dayData} />;
  else if (range.key !== "1d" && rangeData && rangeData.days === range.days)
    body = <RangeView data={rangeData} noun={range.noun} />;

  return (
    <div className="watch-time-page">
      <div className="watch-time-header">
        <div className="watch-time-title-row">
          <h2>Watch Time</h2>
          <div className="watch-time-range" role="group" aria-label="Time range">
            {RANGES.map((r) => (
              <button
                key={r.key}
                className={r.key === range.key ? "active" : ""}
                aria-pressed={r.key === range.key}
                onClick={() => selectRange(r.key)}
              >
                {r.label}
              </button>
            ))}
          </div>
        </div>
        <p className="watch-time-sub">
          Minutes of content consumed, tracked from playback position updates. Timezone: {tz}.
        </p>
      </div>
      {body}
    </div>
  );
}
