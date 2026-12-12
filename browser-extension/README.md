# Share to AITube (Chrome extension)

Adds a **Share to AITube** button to YouTube in three places:

- **Watch page:** a pill button in the action row under the video, next to Like/Share/Save.
- **Share dialog:** an "AITube" target at the front of the row of share targets (Embed, WhatsApp, X…). The video ID comes from the dialog's own link, so this also works when the dialog was opened from a feed card's ⋮ menu or from Shorts.
- **Thumbnails:** hover any video thumbnail (home, subscriptions, search, channel pages, the watch-page sidebar, Shorts shelves) and an "AITube" pill appears in its top-left corner; click it to add the video without opening it. It also appears on YouTube's inline hover preview, which covers the thumbnail after a moment. Once sent, the pill stays visible as "Added" / "In AITube" for the rest of the page session.

Clicking any of them calls `POST /api/submit_video/` (the same endpoint `submit_video.sh` uses). AITube fetches captions, summarizes and indexes the video in the background, the same way it handles the Add Content page. Videos already in the library come back as "In AITube".

## Install (unpacked)

1. Open `chrome://extensions` and turn on **Developer mode** (top right).
2. Click **Load unpacked** and pick this `browser-extension/` folder.
3. Click the extension's toolbar icon (pin it from the puzzle-piece menu) and set:
   - **AITube URL:** `https://lab.azathought.com/aitube` (the default), or `http://localhost:3103` for the local backend.
4. Click **Save & test connection**. If it says you're not signed in, open https://lab.azathought.com/aitube/ in a tab, sign in through Vouch (Google), and test again.

Pages that were already open need a reload before the buttons show up. After you edit the extension's code, click ↻ on its card in `chrome://extensions` and reload YouTube.

## How it works

| File | Role |
|---|---|
| `content.js` / `content.css` | Runs on youtube.com. A page-wide `MutationObserver` re-inserts the buttons whenever YouTube's SPA re-renders. The DOM selectors are all in `SEL` at the top of the file. |
| `background.js` | Service worker that makes every API call. Extension requests with host permissions skip CORS. Prod is behind Vouch Proxy, so there's no password: requests carry the browser's Vouch session cookie (host permissions let extension requests send it). Redirects aren't followed. A 302 to the Vouch login means you're not signed in, so the extension opens AITube in a new tab for you to sign in. Following the redirect would quietly turn the POST into a GET of the login page. |
| `options.html` / `options.js` | Settings popup. If you enter a host other than lab.azathought.com or localhost, it asks for permission to reach that host. |

If YouTube changes its markup and a button stops appearing, update the selectors in `SEL`: `ytd-watch-metadata ytd-menu-renderer` holds the watch-page row, and `yt-third-party-share-target-section-renderer #list #contents` holds the share targets.
