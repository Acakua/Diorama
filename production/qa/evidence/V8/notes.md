# V8 — one save shared across the owner's machines

Brief: `production/briefs/V8-cloud-save.md`. Three worker rounds (feedback in `.orchestra/fb_V8*.txt`).

## As built (`const Cloud` next to `saveW`)
- **Where it saves:** `Cloud.boot()` runs after boot. It calls `claude.use('db')` and `claude.use('user')`; on localhost there is no `window.claude`, so the page keeps the local-only save and shows "Chỉ lưu trên máy này". The cloud copy lives in the document `data/users/<id>/world` as `{v,at,day,lv,s}`, which is private to each person.
- **On load:**
  - No cloud doc: the local save is uploaded.
  - Cloud doc newer, and this browser has no save or only a fresh one: the cloud save is adopted, with one reload per tab.
  - Cloud doc newer, and this browser has real progress: a banner offers "Dùng bản đó" or "Giữ bản này".
- **Uploads:**
  - `saveW()` marks the copy dirty.
  - Writes happen at most once a minute, and also when the tab hides: `saveW()` runs, then a forced flush.
  - `pagehide` writes only if the cloud doc was read clean less than 60 s ago.
- **Never overwrites newer progress:**
  - Every write first reads the doc. If another machine wrote since (`at` > `knownAt`), nothing is written and the banner shows.
  - Nothing is uploaded while the banner waits for an answer.
  - Coming back to a tab after 60 s or more re-reads the doc.
- **Status line** under the glide switch in settings: "Lưu đám mây: đã lưu HH:MM", "đang kết nối…", "chờ bạn chọn bản lưu", or "Chỉ lưu trên máy này".

## Review findings fixed
1. Round 1 obeyed the 60 s throttle on hide and close, so the last minute was lost. It is now forced.
2. Round 1 uploaded while the banner was pending. That is now blocked; tested: 0 writes while pending.
3. Round 1 let a forgotten tab on machine A overwrite newer progress from machine B. Now each write reads first and checks for a conflict.
4. Round 2's banner covered the top HUD row. Now it sits at top 104 px, or 120 px above the bottom on phones.

## Tests
- Worker harness with a fake `db`/`user`: 30/30 pass. It covers the no-doc upload, the doc shape, adopt/banner, keep-local, throttle, signed out, `not_granted`, a malformed doc, an `unavailable` retry, closing within 60 s, a pending banner, and another machine writing newer.
- The orchestrator ran it on the page with a fake db: the banner text, "Giữ bản này" (wrote the save, status "đã lưu 21:31"), and 0 writes while pending.
- The real store can only be exercised on the published artifact (see below).

Pictures: `banner-round1-over-hud.jpg` (before the fix), `banner-below-hud.jpg` (after).
