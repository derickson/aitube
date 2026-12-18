import { useEffect, useState } from "react";
import { useDemoMode } from "../demo/DemoMode";
import { defaultSchedule, nextEvent, type NoVideoSchedule } from "../demo/noVideoSchedule";

function formatEvent(ms: number): string {
  return new Date(ms).toLocaleString(undefined, { weekday: "short", hour: "numeric", minute: "2-digit" });
}

export function NoVideoSchedulePage() {
  const { noVideoMode, noVideoSchedule, setNoVideoSchedule } = useDemoMode();
  const [now, setNow] = useState(() => Date.now());

  useEffect(() => {
    const id = setInterval(() => setNow(Date.now()), 30_000);
    return () => clearInterval(id);
  }, []);

  const update = (patch: Partial<NoVideoSchedule>) => setNoVideoSchedule({ ...noVideoSchedule, ...patch });
  const next = noVideoSchedule.enabled ? nextEvent(noVideoSchedule, now) : null;

  return (
    <div className="detox-page no-video-schedule-page">
      <h2>No Video Schedule</h2>
      <p className="detox-intro">
        Turns No Video Mode on every evening and back off the next day. Flipping No Video by hand
        overrides the schedule until its next switch. Saved in this browser only.
      </p>

      <label className="settings-switch-row no-video-schedule-row">
        <span>Use schedule</span>
        <input
          type="checkbox"
          className="settings-switch"
          checked={noVideoSchedule.enabled}
          onChange={(e) => update({ enabled: e.target.checked })}
        />
      </label>

      <fieldset className="no-video-schedule-times" disabled={!noVideoSchedule.enabled}>
        <label>
          <span>Turn on (every day)</span>
          <input
            type="time"
            value={noVideoSchedule.onTime}
            onChange={(e) => e.target.value && update({ onTime: e.target.value })}
          />
        </label>
        <label>
          <span>Turn off on weekdays</span>
          <input
            type="time"
            value={noVideoSchedule.weekdayOffTime}
            onChange={(e) => e.target.value && update({ weekdayOffTime: e.target.value })}
          />
        </label>
        <label>
          <span>Turn off on weekends</span>
          <input
            type="time"
            value={noVideoSchedule.weekendOffTime}
            onChange={(e) => e.target.value && update({ weekendOffTime: e.target.value })}
          />
        </label>
      </fieldset>

      <p className="no-video-schedule-status">
        No Video is <strong>{noVideoMode ? "on" : "off"}</strong>
        {next && (
          <>
            {" "}· turns {next.on ? "on" : "off"} {formatEvent(next.at)}
          </>
        )}
      </p>

      <button className="btn" onClick={() => setNoVideoSchedule(defaultSchedule(true))}>
        Reset to defaults
      </button>
    </div>
  );
}
