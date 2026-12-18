// No Video schedule: turns No Video Mode on every evening and back off the next
// day, at a different time on weekends. Per-browser, like No Video Mode itself.
//
// The schedule is edge-triggered, not level-triggered: each scheduled time is a
// "switch" event, and an event only applies if it happened after the user last
// flipped No Video by hand. So a manual flip sticks until the next scheduled
// event, and a browser that was closed across an event catches up on load.

export interface NoVideoSchedule {
  enabled: boolean;
  /** "HH:MM" local time No Video turns on, every day. */
  onTime: string;
  /** "HH:MM" local time it turns off on Monday–Friday. */
  weekdayOffTime: string;
  /** "HH:MM" local time it turns off on Saturday and Sunday. */
  weekendOffTime: string;
}

export interface ScheduleEvent {
  at: number;
  on: boolean;
}

const SCHEDULE_KEY = "aitube-no-video-schedule";
const CHANGED_AT_KEY = "aitube-no-video-changed-at";

export function defaultSchedule(enabled: boolean): NoVideoSchedule {
  return { enabled, onTime: "21:00", weekdayOffTime: "16:30", weekendOffTime: "11:00" };
}

const HM = /^([01]\d|2[0-3]):([0-5]\d)$/;

function isValid(s: unknown): s is NoVideoSchedule {
  if (!s || typeof s !== "object") return false;
  const o = s as Record<string, unknown>;
  return (
    typeof o.enabled === "boolean" &&
    [o.onTime, o.weekdayOffTime, o.weekendOffTime].every((t) => typeof t === "string" && HM.test(t))
  );
}

/** The stored schedule, or the default (enabled unless `defaultEnabled` is false). */
export function readSchedule(defaultEnabled: boolean): NoVideoSchedule {
  try {
    const raw = localStorage.getItem(SCHEDULE_KEY);
    if (raw) {
      const parsed = JSON.parse(raw);
      if (isValid(parsed)) return parsed;
    }
  } catch {
    // fall through to the default
  }
  return defaultSchedule(defaultEnabled);
}

export function storeSchedule(s: NoVideoSchedule): void {
  try {
    localStorage.setItem(SCHEDULE_KEY, JSON.stringify(s));
  } catch {
    // Storage unavailable: the schedule still applies for this tab.
  }
}

export function readChangedAt(): number {
  try {
    return Number(localStorage.getItem(CHANGED_AT_KEY)) || 0;
  } catch {
    return 0;
  }
}

export function storeChangedAt(ms: number): void {
  try {
    localStorage.setItem(CHANGED_AT_KEY, String(ms));
  } catch {
    // ignore
  }
}

function at(day: Date, hm: string): number {
  const [h, m] = hm.split(":").map(Number);
  return new Date(day.getFullYear(), day.getMonth(), day.getDate(), h, m).getTime();
}

/** Every scheduled event on the calendar days from `fromDay` to `toDay` days after `now`'s date. */
function eventsAround(s: NoVideoSchedule, now: number, fromDay: number, toDay: number): ScheduleEvent[] {
  const base = new Date(now);
  const events: ScheduleEvent[] = [];
  for (let d = fromDay; d <= toDay; d++) {
    const day = new Date(base.getFullYear(), base.getMonth(), base.getDate() + d);
    const weekend = day.getDay() === 0 || day.getDay() === 6;
    events.push({ at: at(day, weekend ? s.weekendOffTime : s.weekdayOffTime), on: false });
    events.push({ at: at(day, s.onTime), on: true });
  }
  return events;
}

/** The most recent scheduled event at or before `now`. */
export function lastEvent(s: NoVideoSchedule, now: number): ScheduleEvent | null {
  let best: ScheduleEvent | null = null;
  for (const e of eventsAround(s, now, -2, 0)) {
    if (e.at <= now && (!best || e.at > best.at)) best = e;
  }
  return best;
}

/** The next scheduled event after `now`. */
export function nextEvent(s: NoVideoSchedule, now: number): ScheduleEvent | null {
  let best: ScheduleEvent | null = null;
  for (const e of eventsAround(s, now, 0, 2)) {
    if (e.at > now && (!best || e.at < best.at)) best = e;
  }
  return best;
}

/**
 * The state the schedule says No Video should switch to now, or null when the
 * schedule has nothing to say (disabled, or the user flipped it by hand since
 * the last scheduled event).
 */
export function scheduledState(s: NoVideoSchedule, changedAt: number, now: number): boolean | null {
  if (!s.enabled) return null;
  const e = lastEvent(s, now);
  return e && e.at > changedAt ? e.on : null;
}
