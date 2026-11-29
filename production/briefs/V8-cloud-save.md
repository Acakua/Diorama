# V8 — one save shared across the owner's machines (artifact `db`)

Read `AGENTS.md` first. Do not start a browser or a server.

The page is published as a claude.ai artifact. Today the save lives only in `localStorage['dao-world']`, so each
browser and each machine has its own island. The owner wants the same island on every machine they open the artifact on.
The artifact host offers a per-person private document store. This brief adds it on top of the local save: the
`localStorage` save stays and remains the source the page boots from.

## Read first
`dao-coi-nuoc.html`:
- `saveW`, `loadW`, and `Away.init`: the `pagehide` listener, the 30 s interval, and the `q.at` time-away maths.
- The boot order, i.e. where `loadW()` and `Away.init()` are called.
- The settings buttons `#bGlide` / `#bView`, and the note/toast helper `note(...)`.

## Platform API (only these calls; all of it is async)
```js
const C = window.claude;                       // undefined when the page runs on localhost
const db   = C && C.use ? await C.use('db')   : null;   // null = not available in this view
const user = C && C.use ? await C.use('user') : null;
const id   = user ? await user.id() : null;               // null = signed out, so no cloud save
const ref  = db.doc('data/users/' + id + '/world');       // private to this person, even from other viewers
await ref.get();      // -> {exists, data()}; a missing doc is not an error
await ref.set(obj);   // full replace; plain JSON object, at most 256 KiB
```
- `C.use(...)` never resolves during the module's first synchronous run. It may take up to 10 s and then resolve `null`.
  Never block boot on it.
- Errors are rejections `{code, message}`:
  - `unavailable`: retry once after 2–4 s.
  - `invalid_argument`, `not_granted`, `revoked`, `capability_disabled`, `quota_exceeded`, any other code: stop cloud
    sync for this visit and show the status "chỉ lưu trên máy này".
- Only one `set` at a time on the document: await it before the next.
- Write only when the save changed. Never write from a timer that rewrites unchanged data.

## Spec — a small `Cloud` object next to `saveW`
1. **Init after boot** (after `Away.init`). Call `Cloud.init(db, user)` from a wrapper that does the `use()` calls above,
   so a test can call `Cloud.init(fakeDb, fakeUser)` directly. If `db` or `id` is null, set the status "chỉ lưu trên máy
   này" and do nothing else.
2. **Document shape:** `{v:1, at:<save.at ms>, day:<W.day>, lv:<Grow.level()>, s:<the saveW JSON string>}`. Keep the
   save as one string, so its depth and keys never matter. Skip the write if `s.length > 240000`.
3. **On init, read the cloud doc** (with a 10 s timeout):
   - No doc: upload the current local save once.
   - Doc older than or equal to the local save's `at` (+5 s slack): upload the local save if it is newer.
   - **Doc newer than the local save:**
     - If this browser has **no local save**, or the local save is a fresh game (day 1 and `Grow.level()` ≤ 1), adopt the
       cloud save at once: write `doc.s` to `localStorage['dao-world']`, set `sessionStorage['dao-cloud-adopt']='1'`,
       then `location.reload()`. Never reload twice in one tab: if that flag is already set, do not reload; show the banner.
     - Otherwise show a small banner in Vietnamese, in the page's existing toast/panel style: "Có bản lưu mới hơn từ máy
       khác — ngày {day}, cấp {lv}, lưu {thời gian} trước." It has two buttons, "Dùng bản đó" (adopt as above) and "Giữ
       bản này" (upload the local save over the cloud one and close the banner).
   - After adopting, the existing `Away` maths runs from the cloud save's `at`, which is correct.
4. **Upload:** `saveW()` marks the cloud dirty and does not write itself. A flush writes the doc when dirty, at most
   once every 60 s. It also flushes on `visibilitychange` → hidden and on `pagehide` (best effort; do not await in
   `pagehide`).
5. **Coming back to the tab** (`visibilitychange` → visible after ≥ 60 s hidden): re-read the doc. If it is newer than
   the local save, show the banner from step 3. Never adopt silently while the island is in use.
6. **Status line** in the settings area next to `#bGlide`: "Lưu đám mây: đã lưu {HH:MM}", "Lưu đám mây: đang kết nối…"
   or "Chỉ lưu trên máy này". Text only, set with `textContent`.
7. **Trust nothing from the doc:** `doc.s` goes through the existing `loadW` validation (it is just what
   `localStorage` will hold). Never put doc values into HTML strings; use `textContent`. Check `typeof doc.at=='number'`
   and that `doc.s` is a string.
8. **Test hooks** on `__dao`: `__dao.cloud = {init, flush, status()}`, so the orchestrator can drive it with a fake
   `db`/`user`.

## Constraints
- On localhost (no `window.claude`) the page behaves exactly as today. No errors in the console.
- No per-frame work. No new network calls other than these.
- Do not change the `localStorage` keys, the save format, or `loadW` validation.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- Report the init → read → adopt/banner → flush flow as built, and which events trigger a flush.
