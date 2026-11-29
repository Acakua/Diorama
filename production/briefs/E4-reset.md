# E4 — "Chơi lại từ đầu": start a new game, on this machine and in the cloud

Read `AGENTS.md`, `production/plans/E-dao-trong.md` and `production/briefs/V8-cloud-save.md` first. Do not start a
browser or a server.

## Read first
In `dao-coi-nuoc.html`:
- `loadW`, `saveW` and `saveString`.
- `const Cloud`: `init`, `boot`, `flush`, `adopt`, `banner`, `pending`, `knownAt`, `readClean` and `valid`.
- The settings panel where `#bGlide` and `#cloudStatus` live.
- Every other `localStorage` key the page writes, such as `dao-world`, `dao-glide`, the away/last-seen keys and the
  quality keys.

## The button
- **Placement.** Settings panel, below `#cloudStatus`. A quiet text button, "Chơi lại từ đầu…", in the style of the
  panel's other secondary buttons. It must not look like a main action.
- **Step 1.** Clicking it opens a small confirm box inside the panel:

  "Bắt đầu lại từ một hòn đảo trống? Mọi công trình, tiền, đồ trong kho, nhật ký và đơn hàng sẽ mất. Bản lưu đám mây
  cũng bị thay bằng đảo mới, nên các máy khác cũng sẽ bắt đầu lại. Không hoàn tác được."

  Buttons: "Huỷ" (focused) and "Tiếp tục".
- **Step 2.** "Tiếp tục" turns the box into a second step: "Gõ CHƠI LẠI để xác nhận". It has a text field, and a red
  "Xoá và chơi lại" button that is disabled until the field reads `CHƠI LẠI`. Uppercase is not required, and the
  diacritics must match.

## What a reset does
1. Back up the old save to `localStorage['dao-world-before-reset']`, as the raw string, overwriting an older backup.
   This is the only way back. Do not show it in the UI.
2. Remove `dao-world` and the per-game keys: away and last-seen, the ledger's per-day state, and the like. **Keep** the
   viewer's preferences: quality, glide, anchor, volume and other UI settings. List what you remove and what you keep.
3. **Cloud.** If `Cloud` is active (signed in, with a db), write a fresh new-game doc in the same shape `{v,at,day,lv,s}`:
   - `s` is the save string of a default `W`. Build it the way `saveW` would on a fresh page. If that is hard, store
     `s` as a marker `{"reset":1}` that the page reads as "start fresh", and make `Cloud.adopt`/`loadW` treat it so.
   - `at` is now, so it is newer than every other machine's save.
   
   Write it before reloading. If the write fails, show "Chưa xoá được bản lưu đám mây, hãy thử lại" and do **not**
   reset locally.
4. Set `sessionStorage['dao-reset']='1'` and reload. After the reload the page boots a new game, with every tier 0 and
   the camp. It must not adopt anything else.

## Other machines
On another machine the cloud doc is newer, so V8's rules apply. If that browser has progress, the banner shows. Change
the banner text when the cloud doc is a fresh reset (`day 1` and every tier 0, or the reset marker):

"Đảo đã được chơi lại từ đầu trên máy khác." with "Dùng đảo mới" and "Giữ bản này".

"Giữ bản này" keeps V8's behaviour: it uploads this machine's save.

## Carry-over from E3 (small, do it too)
1. **Harvest is not gated.** At garden tier 0, `Mun.cant('harvest')` returns '', so "Hái bí" is still offered in
   "Nhờ Linh". It must return "Cần vườn bí." the way fish and eggs do, and it must be hidden or disabled the same way
   in the list and on the spot card.
2. **Wording for building from nothing.**
   - The ledger tab "Sửa đảo" and its heading "SỬA ĐẢO" become "Xây đảo" and "XÂY ĐẢO".
   - In "Cách chơi":
     - "Nhờ Linh chặt củi, câu cá, nhặt trứng… rồi gửi hàng theo đơn hạc giấy để lấy xu." becomes "Nhờ Linh chặt
       củi, pha thuốc… rồi gửi hàng theo đơn hạc giấy để lấy xu."
     - "Dùng xu và củi dựng và sửa đảo;" becomes "Dùng xu và củi xây đảo từ một bãi đất trống;".
   - Check the help panel (`?`) for the same old wording.

## Must not break
- V8's cloud rules: no write while pending, read before each write, the pagehide rule.
- On localhost (no `window.claude`), the reset is local only and says so in the confirm box: "Chỉ xoá trên máy này."
- Two clicks in a row, Escape, or clicking outside the box all cancel it.
- No allocations in the frame loop.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- Extend your V8 fake-db harness: a reset writes the fresh doc then reloads; a failed write does not reset; another
  machine sees the new banner text; the backup key is written.

## Report
- The AGENTS.md report block.
- The keys removed and the keys kept.
- The harness results.
