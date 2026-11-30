# GD2-N1 check, 2026-12-01 (orchestrator, playtest browser PT_PORT 9336, fresh island)

Shortcuts used: `__dao.setHour(22.5)` to start a night; `W.sent += 12` then `__dao.grow.check()` to force two level-ups
during the night. They isolate the mechanism; the third playtest checks the ordinary journey.

- Night on: the button "Ngủ tới sáng" is shown, speed pressed 1×. Screenshot `GD2-N1-night-button.jpg`.
- Level-ups forced at night: no level toast on screen (only an unrelated event toast).
- Click: speed 30× pressed, the button hides. Dawn came after 7.75 s real time; speed back to 1× pressed.
- Toasts after dawn, in order: "Bình minh: vòm giữ vững …", "Đảo lên cấp 2 — Bạn mới: Sẻ gió …",
  "Đảo lên cấp 3 — Bạn mới: Bướm hình thái trăng …".
- Hand change wins: click the button, then press 6×; at dawn (37 s) the speed stays 6×.
