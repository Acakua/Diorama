# PT-GD2-R4: lượt chơi thường sau GD2-B1, đo khoảng chờ ban ngày (Codex GD2 C3)

**Người chơi: orchestrator** (Claude), vì các model opencode và agy không chạy được ngày 2026-12-01 và Codex bị
sandbox chặn không mở được trình duyệt. Orchestrator đã đọc mã nguồn, nên lượt này **không đo sự dễ hiểu**; nó chỉ đo
một điều: ban ngày có bao lâu không có quyết định nào. Chỉ dùng đầu vào thật (`click`, `wait`, `skip`), không chèn
trạng thái. Có một lần `eval` chỉ để đọc `W.tasks` và `W.plan` khi tìm lý do (ghi bên dưới). Đảo mới, mức đồ họa mặc
định, GTX 1660 SUPER, trang ở commit `d2962d6`. Ảnh chính: `production/qa/evidence/PT-GD2-R4/`.

## Dòng thời gian và các quyết định

| Giờ đảo | Quyết định / sự việc |
|---|---|
| N1 08:06 | Đóng hướng dẫn. Nhờ Chặt củi. Gửi đơn đầu (6/5 củi, +12 xu). |
| N1 08:54 | Dựng kho củi (15 xu): lên cấp 2. |
| N1 09:03 | Nhận 2 quà mục tiêu (+10 xu, +10 tinh thể). Nhờ Pha thuốc ("khoảng 12:45"). |
| N1 09:24 | Xem Phòng thủ, Bếp: chưa làm được gì. **Chờ.** |
| N1 13:12 | Củi xong (+11), thuốc xong 13:14. Bán 5 củi, dựng vườn (22 xu). |
| N1 14:10 | Nấu Trà sương. Nhờ Chặt củi: "để mai · chiều nay Linh có hẹn cào lá". **Chờ.** |
| N1 15:50 | Trà xong. Nhận quà nấu ăn (+15 xu), bán trà (20 xu): lên cấp 3 lúc 16:11. Thiếu 5 xu, 10 củi cho nhà. **Chờ tới đêm.** |
| N1 21:28 | Đêm 1, "Ngủ tới sáng". |
| N2 04:32 | Sáng: 47 tinh thể. Nâng vòm và tháp 1. Đọc đơn (thiếu 3 củi). Nhờ Chặt củi ×2, Pha thuốc. Sổ đủ 3 việc. **Chờ.** |
| N2 13:06 | Củi 20. Gửi đơn (+12 xu). |
| N2 13:57 | Dựng nhà gỗ (40 xu, 12 củi). |
| N2 16:38 | Pha thuốc: "để mai · hôm nay hết giờ rảnh" (đã báo trước từ 05:44). **Chờ tới đêm.** |
| N2 23:08 | "Ngủ tới sáng". |
| N3 04:43 | 2 đơn đang chờ. Nhờ Pha thuốc ("khoảng 09:45"). |
| N3 11:46 | Pha thuốc trong nhà xong, +1 chai (đi qua 30× và 6×). |

## Khoảng chờ không có quyết định

| Khoảng | Giờ đảo | Ở 1× | Ở 6× | Người chơi biết trước chưa? |
|---|---|---|---|---|
| N1 09:24 → 13:12 | 3 giờ 48 | 2 phút 32 | 25 giây | Có: thẻ "khoảng 09:45", "khoảng 12:45". |
| N1 16:11 → 21:00 | 4 giờ 49 | 3 phút 13 | 32 giây | Một phần: các thẻ "để mai"; không có câu nào nói "Linh rảnh tới tối". |
| N2 04:45 → 13:06 | 8 giờ 21 | 5 phút 34 | 56 giây | Có: thẻ "khoảng 09:45", "khoảng 12:45". |
| N2 13:57 → 21:00 | 7 giờ | 4 phút 40 | 47 giây | Có: "để mai · chiều nay Linh có hẹn cào lá" từ 05:44. |

Mỗi ngày có hai cụm quyết định (rạng sáng sau đêm, và trưa khi việc xong) và hai khoảng chờ dài (sáng tới việc đầu
lúc 09:45, chiều muộn tới đêm). Thẻ việc luôn ghi giờ dự kiến, nên người chơi biết khi nào nên tua 6× hoặc 30×.

## Phát hiện

| # | Ưu tiên | Phát hiện |
|---|---|---|
| R4-1 | đã sửa, xác nhận | Pha thuốc trong nhà xong trong lượt chơi thường ngày 3 (lỗi P0 của R3 không còn). |
| R4-2 | P2 | Ngày 2 Linh tự định pha thuốc ở khung 12:45, nhưng việc Chặt củi thứ hai của Mun chiếm khung đó; việc Pha thuốc của Mun không còn khung nào (14:30 Linh cào lá, 15:51 quá ngắn) nên dời sang mai. Thẻ báo trước, đúng luật, nhưng người chơi mất cả mẻ thuốc Linh vốn định làm. (Đọc `W.plan` bằng `eval`: `a:'brew'`, `b:'rake'`.) |
| R4-3 | P2 | Ngay sau khi gửi đơn, sổ của Mun lùi ra 5 giây cho hạc bay; bấm tab lúc đó không trúng. Chủ ý của GD1-R8. |
| R4-4 | P2 | Chiều muộn (16:45 tới 21:00) không còn việc nhờ được; không có câu nào nói rõ điều đó trước khi người chơi thử nhờ. |

Không có câu nào nhắc thứ chưa có. Giá trong Bếp khớp chợ ("chợ trả 20 xu").

## Nhận định về C3

Khoảng chờ còn lại là nhịp ngày của Linh (sáng và chiều muộn là giờ riêng của cô), được báo trước trên thẻ việc, và
ngắn khi tua (25 tới 56 giây ở 6×). Không thêm hệ thống để lấp. R4-2 và R4-4 là chỗ có thể làm rõ hơn bằng chữ trên
thẻ, không phải thiếu nội dung.

## Điều đang chạy tốt, đừng sửa
- Thẻ việc báo giờ và lý do "để mai" ngay khi nhờ.
- Lên cấp 2 ngay buổi sáng đầu, cấp 3 chiều ngày 1; nhà vào ngày 2.
- "Ngủ tới sáng" trả về 1× đúng lúc có quyết định (tinh thể mới, đơn mới).
- Pha thuốc, chặt củi ra đủ khi tua.
