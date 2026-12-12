// Injects "Share to AITube" into YouTube in three places:
//   1. the action row under the video on a watch page (next to Like/Share)
//   2. the Share dialog's row of share targets (Embed, WhatsApp, X, ...)
//   3. a hover button on every video thumbnail (home, subscriptions, search,
//      channel pages, watch-page sidebar), so you can add without opening it
//
// YouTube is a single-page app that re-renders freely, so instead of injecting
// once we watch the DOM and (re)insert whenever our element is missing.
// Selectors were checked against the live site in Dec 2026; if YouTube moves
// things around, these constants are the only place to fix.

const SEL = {
  watchMenu: "ytd-watch-metadata ytd-menu-renderer",
  watchMenuAnchor: "#flexible-item-buttons",
  shareTargets: "yt-third-party-share-target-section-renderer #list #contents",
  shareUrlInput: "#share-url",
  // Thumbnail links. New-style lockups (home/subs/sidebar), classic
  // ytd-thumbnail (search, some channel tabs), and Shorts lockups. Deliberately
  // not every a[href*="watch"]: chapter markers in search results are
  // thumbnail-bearing watch links too.
  thumbLinks: [
    "a.ytLockupViewModelContentImage",
    "ytd-thumbnail a#thumbnail",
    "a.shortsLockupViewModelHostEndpoint",
  ].join(","),
  preview: "ytd-video-preview",
};

// Built with DOM APIs, not innerHTML: YouTube enforces Trusted Types, which
// rejects plain-string HTML assignment.
const SVG_NS = "http://www.w3.org/2000/svg";
function makeIcon() {
  const svg = document.createElementNS(SVG_NS, "svg");
  svg.setAttribute("viewBox", "0 0 24 24");
  svg.setAttribute("width", "24");
  svg.setAttribute("height", "24");
  svg.setAttribute("aria-hidden", "true");
  svg.setAttribute("focusable", "false");
  const shapes = [
    ["rect", { x: 2, y: 4, width: 20, height: 16, rx: 4, fill: "currentColor", opacity: 0.18 }],
    ["path", { d: "M10 8.5v7l6-3.5z", fill: "currentColor" }],
    ["path", { d: "M19 1.5l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z", fill: "currentColor" }],
  ];
  for (const [tag, attrs] of shapes) {
    const el = document.createElementNS(SVG_NS, tag);
    for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
    svg.appendChild(el);
  }
  return svg;
}

function el(tag, className, ...children) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  node.append(...children);
  return node;
}

const LABELS = {
  idle: "AITube",
  sending: "Sending…",
  accepted: "Added",
  exists: "In AITube",
  error: "Retry",
};

// videoId -> "sending" | "accepted" | "exists" | "error"
const states = new Map();

function videoIdFrom(url) {
  const m = /(?:[?&]v=|youtu\.be\/|embed\/|shorts\/|live\/)([a-zA-Z0-9_-]{11})/.exec(url || "");
  return m ? m[1] : null;
}

function canonicalUrl(id) {
  return `https://www.youtube.com/watch?v=${id}`;
}

// ---------------------------------------------------------------- toast
let toastTimer;
function toast(text, kind = "info") {
  let el = document.getElementById("aitube-toast");
  if (!el) {
    el = document.createElement("div");
    el.id = "aitube-toast";
    el.setAttribute("role", "status");
    document.body.appendChild(el);
  }
  el.textContent = text;
  el.dataset.kind = kind;
  el.classList.add("aitube-toast-show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove("aitube-toast-show"), kind === "error" ? 6000 : 3000);
}

// ---------------------------------------------------------------- sharing
async function share(videoId) {
  if (!videoId) {
    toast("Couldn't find a video ID to share", "error");
    return;
  }
  const current = states.get(videoId);
  if (current === "sending" || current === "accepted" || current === "exists") return;

  states.set(videoId, "sending");
  refreshAll();
  let result;
  try {
    result = await chrome.runtime.sendMessage({ type: "share", url: canonicalUrl(videoId) });
  } catch (e) {
    // Usually "Extension context invalidated" after the extension is reloaded.
    result = { ok: false, error: "Extension was reloaded; refresh this page and try again" };
  }
  if (result?.ok) {
    states.set(videoId, result.status);
    toast(result.status === "exists" ? "Already in AITube" : "Sent to AITube — it'll appear after processing", "success");
  } else {
    states.set(videoId, "error");
    toast(`AITube: ${result?.error || "unknown error"}`, "error");
  }
  refreshAll();
}

function applyState(node, videoId) {
  const state = states.get(videoId) || "idle";
  // Only touch the DOM on a real change: every write is itself a mutation, and
  // the page-wide observer would otherwise re-run this on every frame forever.
  if (node.dataset.state === state && node.dataset.videoId === (videoId || "")) return;
  node.dataset.state = state;
  node.dataset.videoId = videoId || "";
  const label = node.querySelector(".aitube-label");
  if (label) label.textContent = LABELS[state];
  node.title = state === "error" ? "Sending to AITube failed — click to retry" : "Share to AITube";
}

// ---------------------------------------------------------------- watch page button
function currentWatchVideoId() {
  return location.pathname === "/watch" ? videoIdFrom(location.search) : null;
}

function ensureWatchButton() {
  const menu = document.querySelector(SEL.watchMenu);
  if (!menu) return;
  let btn = menu.querySelector(":scope > .aitube-watch-btn");
  if (!btn) {
    btn = el("button", "aitube-watch-btn", makeIcon(), el("span", "aitube-label"));
    btn.type = "button";
    btn.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      share(currentWatchVideoId());
    });
    const anchor = menu.querySelector(`:scope > ${SEL.watchMenuAnchor}`);
    menu.insertBefore(btn, anchor || null);
  }
  applyState(btn, currentWatchVideoId());
}

// ---------------------------------------------------------------- share dialog target
function shareDialogVideoId(targets) {
  // The dialog can be opened from a feed card's ⋮ menu, Shorts, etc., so the
  // video being shared isn't necessarily the page's — read the dialog's link.
  const panel = targets.closest("yt-unified-share-panel-renderer") || document;
  const input = panel.querySelector(SEL.shareUrlInput) || document.querySelector(SEL.shareUrlInput);
  return videoIdFrom(input?.value) || currentWatchVideoId();
}

function ensureShareTarget() {
  for (const targets of document.querySelectorAll(SEL.shareTargets)) {
    let item = targets.querySelector(":scope > .aitube-share-target");
    if (!item) {
      const btn = el(
        "button",
        "aitube-share-target-btn",
        el("span", "aitube-share-target-icon", makeIcon()),
        el("span", "aitube-label"),
      );
      btn.type = "button";
      item = el("div", "aitube-share-target", btn);
      btn.addEventListener("click", (e) => {
        e.preventDefault();
        e.stopPropagation();
        share(shareDialogVideoId(targets));
      });
      targets.insertBefore(item, targets.firstChild);
    }
    applyState(item, shareDialogVideoId(targets));
  }
}

// ---------------------------------------------------------------- thumbnail buttons
// A small pill in the top-left of every thumbnail, shown on hover.
//
// Hovering a card for a moment makes YouTube float its inline-preview player
// (ytd-video-preview, one shared element) over the thumbnail, covering
// anything inside the card, so the preview gets its own copy of the button.
//
// YouTube recycles card elements as feeds re-render, so a link's href can
// change under an existing button: the video ID is always re-read from the DOM
// (on refresh and at click time), never captured when the button is made.
function thumbButtonVideoId(btn) {
  const preview = btn.closest(SEL.preview);
  if (preview) {
    for (const a of preview.querySelectorAll("a[href]")) {
      const id = videoIdFrom(a.getAttribute("href"));
      if (id) return id;
    }
    return null;
  }
  return videoIdFrom(btn.parentElement?.getAttribute("href"));
}

function makeThumbButton(extraClass) {
  const btn = el("button", `aitube-thumb-btn ${extraClass}`, makeIcon(), el("span", "aitube-label"));
  btn.type = "button";
  return btn;
}

function ensureThumbButtons() {
  for (const link of document.querySelectorAll(SEL.thumbLinks)) {
    let btn = link.querySelector(":scope > .aitube-thumb-btn");
    if (!btn) {
      btn = makeThumbButton("aitube-card-btn");
      link.classList.add("aitube-thumb-host");
      link.appendChild(btn);
    }
    const videoId = thumbButtonVideoId(btn);
    btn.hidden = !videoId;
    applyState(btn, videoId);
  }
  for (const preview of document.querySelectorAll(SEL.preview)) {
    let btn = preview.querySelector(":scope > .aitube-thumb-btn");
    if (!btn) {
      btn = makeThumbButton("aitube-preview-btn");
      preview.appendChild(btn);
    }
    const videoId = thumbButtonVideoId(btn);
    btn.hidden = !videoId;
    applyState(btn, videoId);
  }
}

// The buttons sit inside thumbnail links and the preview player, which YouTube
// drives with its own press/click handlers (it navigates on click, starts
// ripples and inline previews on press). Handling every press/click for our
// buttons at window capture runs before any of those, and swallowing the
// whole sequence keeps YouTube from seeing half a gesture.
const SWALLOW = ["pointerdown", "pointerup", "mousedown", "mouseup", "touchstart", "touchend", "click", "auxclick", "dblclick"];
for (const type of SWALLOW) {
  window.addEventListener(type, (e) => {
    const btn = e.target instanceof Element ? e.target.closest(".aitube-thumb-btn") : null;
    if (!btn) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    if (type === "click") share(thumbButtonVideoId(btn));
  }, true);
}

// ---------------------------------------------------------------- wiring
function refreshAll() {
  ensureWatchButton();
  ensureShareTarget();
  ensureThumbButtons();
}

let scheduled = false;
function schedule() {
  if (scheduled) return;
  scheduled = true;
  requestAnimationFrame(() => {
    scheduled = false;
    refreshAll();
  });
}

// href too: recycled feed cards swap a link's target without adding nodes.
new MutationObserver(schedule).observe(document.documentElement, {
  childList: true,
  subtree: true,
  attributes: true,
  attributeFilter: ["href"],
});
document.addEventListener("yt-navigate-finish", schedule);
// The share URL input is filled in after the dialog renders, without a DOM mutation.
document.addEventListener("input", schedule, true);
refreshAll();
