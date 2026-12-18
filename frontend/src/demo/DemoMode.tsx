import { createContext, useCallback, useContext, useEffect, useRef, useState, type ReactNode } from "react";
import { setApiDemoMode, setApiNoVideoMode, setApiZenMode } from "../api/client";
import {
  readChangedAt,
  readSchedule,
  scheduledState,
  storeChangedAt,
  storeSchedule,
  type NoVideoSchedule,
} from "./noVideoSchedule";

// Demo Mode restricts the whole site to the work-safe "AI and Software" category;
// Zen Mode is the inverse and hides that category (the backend does the filtering —
// backend/app/services/demo_mode.py). They're per-browser settings, so turning one
// on doesn't change what the site shows anywhere else, and they're mutually exclusive.
const DEMO_KEY = "aitube-demo-mode";
const ZEN_KEY = "aitube-zen-mode";
// No Video Mode hides all video (YouTube, Corridor) and combines with either of the
// above. Until the user flips it, it defaults to on for phones and tablets.
const NO_VIDEO_KEY = "aitube-no-video";

function isMobileDevice(): boolean {
  try {
    return window.matchMedia("(max-width: 768px), (hover: none) and (pointer: coarse)").matches;
  } catch {
    return false;
  }
}

function readNoVideo(): boolean {
  try {
    const v = localStorage.getItem(NO_VIDEO_KEY);
    if (v === "1" || v === "0") return v === "1";
  } catch {
    // fall through to the device default
  }
  return isMobileDevice();
}

function readStored(key: string): boolean {
  try {
    return localStorage.getItem(key) === "1";
  } catch {
    return false;
  }
}

function store(key: string, on: boolean): void {
  try {
    localStorage.setItem(key, on ? "1" : "0");
  } catch {
    // Storage unavailable (private window etc.) — the toggle still works for this tab.
  }
}

// Applied at module load, before any component mounts, so the very first API
// requests (fired from child effects, which run before a provider's) already
// carry the header. Demo wins if both somehow got stored.
const initialDemo = readStored(DEMO_KEY);
const initialZen = !initialDemo && readStored(ZEN_KEY);
setApiDemoMode(initialDemo);
setApiZenMode(initialZen);
// The No Video schedule defaults to on except on phones/tablets, where No Video
// itself is already on by default and a daytime "off" event would undo that.
const initialSchedule = readSchedule(!isMobileDevice());

// Apply any scheduled event that happened while this browser was closed.
function applySchedule(s: NoVideoSchedule, current: boolean): boolean {
  const now = Date.now();
  const next = scheduledState(s, readChangedAt(), now);
  if (next === null) return current;
  store(NO_VIDEO_KEY, next);
  storeChangedAt(now);
  return next;
}

const initialNoVideo = applySchedule(initialSchedule, readNoVideo());
setApiNoVideoMode(initialNoVideo);

interface DemoModeValue {
  demoMode: boolean;
  zenMode: boolean;
  setDemoMode: (on: boolean) => void;
  setZenMode: (on: boolean) => void;
  noVideoMode: boolean;
  setNoVideoMode: (on: boolean) => void;
  noVideoSchedule: NoVideoSchedule;
  setNoVideoSchedule: (s: NoVideoSchedule) => void;
}

const DemoModeContext = createContext<DemoModeValue>({
  demoMode: false,
  zenMode: false,
  setDemoMode: () => {},
  setZenMode: () => {},
  noVideoMode: false,
  setNoVideoMode: () => {},
  noVideoSchedule: initialSchedule,
  setNoVideoSchedule: () => {},
});

export function DemoModeProvider({ children }: { children: ReactNode }) {
  const [demoMode, setDemoState] = useState(initialDemo);
  const [zenMode, setZenState] = useState(initialZen);
  const [noVideoMode, setNoVideoState] = useState(initialNoVideo);
  const [noVideoSchedule, setScheduleState] = useState(initialSchedule);
  const noVideoRef = useRef(noVideoMode);
  noVideoRef.current = noVideoMode;

  // A manual flip: it sticks until the next scheduled event.
  const setNoVideoMode = useCallback((on: boolean) => {
    setApiNoVideoMode(on);
    store(NO_VIDEO_KEY, on);
    storeChangedAt(Date.now());
    setNoVideoState(on);
  }, []);

  // Saving the schedule means "follow it from now", so it overrides an earlier
  // manual flip and the current scheduled state applies right away.
  const setNoVideoSchedule = useCallback((s: NoVideoSchedule) => {
    storeSchedule(s);
    storeChangedAt(0);
    setScheduleState(s);
  }, []);

  // Catch scheduled events while the page is open (and when the tab wakes up).
  useEffect(() => {
    const check = () => {
      const next = applySchedule(noVideoSchedule, noVideoRef.current);
      if (next !== noVideoRef.current) {
        setApiNoVideoMode(next);
        noVideoRef.current = next;
        setNoVideoState(next);
      }
    };
    check();
    const id = setInterval(check, 30_000);
    const onVisible = () => {
      if (document.visibilityState === "visible") check();
    };
    document.addEventListener("visibilitychange", onVisible);
    return () => {
      clearInterval(id);
      document.removeEventListener("visibilitychange", onVisible);
    };
  }, [noVideoSchedule]);

  const setDemoMode = useCallback((on: boolean) => {
    setApiDemoMode(on);
    store(DEMO_KEY, on);
    setDemoState(on);
    if (on) {
      setApiZenMode(false);
      store(ZEN_KEY, false);
      setZenState(false);
    }
  }, []);

  const setZenMode = useCallback((on: boolean) => {
    setApiZenMode(on);
    store(ZEN_KEY, on);
    setZenState(on);
    if (on) {
      setApiDemoMode(false);
      store(DEMO_KEY, false);
      setDemoState(false);
    }
  }, []);

  return (
    <DemoModeContext.Provider value={{
        demoMode,
        zenMode,
        setDemoMode,
        setZenMode,
        noVideoMode,
        setNoVideoMode,
        noVideoSchedule,
        setNoVideoSchedule,
      }}>
      {children}
    </DemoModeContext.Provider>
  );
}

export function useDemoMode(): DemoModeValue {
  return useContext(DemoModeContext);
}
