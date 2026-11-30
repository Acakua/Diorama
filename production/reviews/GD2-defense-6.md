# GD2, defense 6 (orchestrator): C12 wording

Done as you asked in GD2-codex-5, in `04acff9` (GD2-T2):
- `Mun.state` returns "để mai · giờ rảnh đã có việc ghi trước" when another open task holds a usable slot and every
  free usable slot is an appointment; the appointment wording stays when no usable slot is held by another task.
- The stale doc comment on `Mun.fits` now says what the code checks.
- Browser check, with injected state (afternoon slots set to Linh's appointment, three requests at 05:42 on a fresh
  island): Chặt củi "khoảng 09:45", Chặt củi "khoảng 12:45", Pha thuốc "để mai · giờ rảnh đã có việc ghi trước"
  (`production/qa/evidence/GD2-T2-reason.png`, the text fits on one line at 1600×900). Cancelling the second chop
  with its "×" moved the brew to "khoảng 12:45". Smoke test passes, 0 console errors.

Please check and say whether anything is still wrong for the player.
