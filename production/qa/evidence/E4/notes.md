# E4: "Chơi lại từ đầu" (local and cloud), plus the E3 carry-over

Brief: `production/briefs/E4-reset.md`. Three worker rounds; the feedback is in `.orchestra/fb_E4.txt` and `fb_E4c.txt`.

## As built
- **Settings:** "Chơi lại từ đầu…" opens a box in the menu.
  - **Step 1** warns that everything is lost, the cloud copy too. On localhost it adds "Chỉ xoá trên máy này."
  - **Step 2** says "Gõ CHƠI LẠI để xác nhận". The input is compared in NFC with spaces collapsed, ignoring case; the
    diacritics must match.
  - **"Xoá và chơi lại"** is red-brown and greyed out until the phrase matches.
- **What a reset does:**
  1. Backs up the old save to `dao-world-before-reset`.
  2. Removes `dao-world` and the per-game keys, keeping the view, glide, ledger tab and perf preferences.
  3. With the cloud on, writes the doc `{v,at,day:1,lv:1,s:'{"reset":1}'}` before reloading. If that write fails,
     nothing is reset.
  4. Sets `sessionStorage['dao-reset']` and reloads.
- **Other machines:** they show "Đảo đã được chơi lại từ đầu trên máy khác." with "Dùng đảo mới" and "Giữ bản này".
- **E3 carry-over:**
  - "Hái bí" is refused at garden tier 0 ("Cần vườn bí.").
  - The ledger tab is now "Xây đảo".
  - The help text reads "chặt củi, pha thuốc…" and "xây đảo từ một bãi đất trống".

## Checks
- **Worker harnesses:**
  - cloud: 52/52, including the 30 V8 cases;
  - reset UI: 19/19 plus the NFD and space cases.
- **Orchestrator, localhost:**
  - A reset from a day-15 save reloads into day 1 with 10 xu, 6 củi and every tier 0. The backup is 4455 characters.
    The preference keys are kept.
  - An NFD-typed "CHƠI LẠI" enables the button.
  - The button background computes to rgb(180,81,63).
- **Not run:** the real cloud path. It needs the published artifact.

## Review findings fixed
1. The prompt and the aria-label said "CHƠI LẢI".
2. NFD input was not accepted.
3. The button was not red, because `#menu button` overrode `#resetGo`.
