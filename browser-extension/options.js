const DEFAULTS = { baseUrl: "https://lab.azathought.com/aitube" };
const $ = (id) => document.getElementById(id);

function setStatus(text, kind = "") {
  $("status").textContent = text;
  $("status").className = kind;
}

async function load() {
  const s = await chrome.storage.sync.get(DEFAULTS);
  $("baseUrl").value = s.baseUrl;
}

async function save() {
  const baseUrl = ($("baseUrl").value.trim() || DEFAULTS.baseUrl).replace(/\/+$/, "");
  let origin;
  try {
    origin = new URL(baseUrl).origin;
  } catch {
    setStatus("That URL doesn't look valid", "err");
    return false;
  }
  // Hosts outside the manifest's defaults need a one-time permission grant.
  const granted = await chrome.permissions.request({ origins: [origin + "/*"] });
  if (!granted) {
    setStatus(`Permission to reach ${origin} was declined`, "err");
    return false;
  }
  await chrome.storage.sync.set({ baseUrl });
  $("baseUrl").value = baseUrl;
  setStatus("Saved", "ok");
  return true;
}

$("save").addEventListener("click", save);
$("test").addEventListener("click", async () => {
  if (!(await save())) return;
  setStatus("Testing…");
  const r = await chrome.runtime.sendMessage({ type: "test" });
  setStatus(r?.ok ? "Connected to AITube ✓" : r?.error || "Failed", r?.ok ? "ok" : "err");
});
load();
