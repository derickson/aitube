// Service worker: owns all network calls to AITube so the content script never
// needs CORS or credentials. Extension fetches with host permissions bypass CORS
// and carry the site's cookies.
//
// Production sits behind Vouch Proxy (Google SSO). There's no password to send:
// the request rides on the Vouch session cookie the browser already holds from
// signing in to AITube. Without a valid session nginx answers 302 → the Vouch
// login page, so redirects are never followed (a followed POST would silently
// turn into a GET of the login page) and a redirect means "not signed in".

const DEFAULTS = { baseUrl: "https://lab.azathought.com/aitube" };

async function getBaseUrl() {
  const { baseUrl } = await chrome.storage.sync.get(DEFAULTS);
  return (baseUrl || DEFAULTS.baseUrl).replace(/\/+$/, "");
}

async function apiFetch(path, { method = "GET", body } = {}) {
  const baseUrl = await getBaseUrl();
  return fetch(baseUrl + path, {
    method,
    headers: body ? { "Content-Type": "application/json" } : {},
    body: body ? JSON.stringify(body) : undefined,
    credentials: "include",
    redirect: "manual",
  });
}

function isLoginRedirect(resp) {
  return resp.type === "opaqueredirect" || resp.status === 401 || resp.status === 403;
}

let lastLoginTab = 0;
async function openLogin() {
  // One tab per minute at most, so repeated clicks don't spawn a pile of them.
  if (Date.now() - lastLoginTab < 60_000) return;
  lastLoginTab = Date.now();
  await chrome.tabs.create({ url: (await getBaseUrl()) + "/" });
}

async function failure(resp, { promptLogin }) {
  if (isLoginRedirect(resp)) {
    if (promptLogin) await openLogin();
    return {
      ok: false,
      error: promptLogin
        ? "Not signed in. Sign in to AITube in the tab that just opened, then click again"
        : "Not signed in to AITube. Open it in a tab and sign in, then try again",
    };
  }
  try {
    const data = await resp.json();
    if (data && data.detail) {
      return { ok: false, error: typeof data.detail === "string" ? data.detail : JSON.stringify(data.detail) };
    }
  } catch { /* not JSON */ }
  return { ok: false, error: `HTTP ${resp.status}` };
}

// ---------------------------------------------------------------- actions
async function shareVideo(url) {
  const resp = await apiFetch("/api/submit_video/", { method: "POST", body: { urls: [url] } });
  if (!resp.ok) return failure(resp, { promptLogin: true });
  const data = await resp.json();
  if (data.accepted?.length) return { ok: true, status: "accepted" };
  if (data.skipped?.length) return { ok: true, status: "exists" };
  return { ok: false, error: "AITube didn't recognize this as a YouTube video URL" };
}

async function testConnection() {
  const resp = await apiFetch("/api/detox/");
  return resp.ok ? { ok: true } : failure(resp, { promptLogin: false });
}

chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
  const run = msg?.type === "share" ? shareVideo(msg.url)
    : msg?.type === "test" ? testConnection()
    : null;
  if (!run) return false;
  run.then(sendResponse, (e) => sendResponse({ ok: false, error: `Can't reach AITube: ${e.message}` }));
  return true; // keep the channel open for the async response
});
