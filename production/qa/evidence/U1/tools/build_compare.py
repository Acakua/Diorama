"""Builds the U1 comparison sheets (19 of them) from before/ and after/. Run from anywhere:  python build_compare.py"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from PIL import Image
from u1_helpers import after_dir, before_dir, evidence, fit, labelled, open_shot, stack


def before(name):
    return Image.open(before_dir / name).convert("RGB")


def after(name, suffix="1600"):
    return open_shot(name, suffix)


def zoom(picture, factor=3):
    return picture.resize((picture.width * factor, picture.height * factor), Image.NEAREST)


def save(name, picture):
    path = evidence / name
    picture.save(path, quality=90) if name.endswith(".jpg") else picture.save(path)
    return path


def frames(name, rows, width=1400):
    """rows: (label, note, picture) stacked, each scaled to one width."""
    return save(name, stack([labelled(fit(picture, width=width), label, note) for label, note, picture in rows]))


def strip(parts, height):
    return stack([labelled(fit(picture, height=height), label, note) for label, note, picture in parts], gap=8, horizontal=True)


RIGHT = (1120, 0, 1600, 900)
made = []

made.append(frames("compare-01-return-1600.jpg", [
    ("TRƯỚC", "I3-01, 08:13: bản tin sáng, «Trong lúc bạn vắng» và Sổ cùng mở", before("i3-01-back-after-1-hour-a-chest-adrift.jpg")),
    ("SAU", "cùng tình huống: một phiếu của Nao. Kho 13/18 nên nút ghi đúng số cất được: «Thu 5 khúc củi»", after("return")),
    ("SAU · đã bấm", "phiếu tự trả lời một lần: «Đã cất 5 · còn 8 ở đống củi», HUD 18/18 +5, biển còn 8 ghi «kho đầy»", after("collect")),
]))

made.append(frames("compare-02-merchant-1600.jpg", [
    ("TRƯỚC", "I3-03, 08:12: ba thông báo, thẻ đè lời kể, việc làm được (bán 8 củi) nằm gần đáy", before("i3-03-merchant-card-32-coins-short.jpg")),
    ("SAU", "hàng làm được đứng đầu, nút «8 củi → 16 xu»; «Còn thiếu 32 xu» cạnh nút mua khóa; lời kể còn nguyên", after("merchant")),
    ("SAU · đã bán", "biên nhận «+16 xu» ngay tại hàng vừa bán; món mua còn thiếu 16 xu", after("merchant-sold")),
]))

made.append(frames("compare-03-hud-marks-1600.jpg", [
    ("TRƯỚC", "đảo đã lớn, bốn chỗ chờ thu", before("b01-hud-pins-1600.jpg")),
    ("SAU", "biển gỗ chỉ vào vật; số là thông tin chính", after("hud")),
]))
made.append(frames("compare-04-night-1600.jpg", [
    ("TRƯỚC", "đêm, có chồng thông báo (chữ thông báo chèn tay để dựng tình huống)", before("b13-night-hud-toasts-1600.jpg")),
    ("SAU", "băng đêm trên kính, biển gỗ trên cảnh tối", after("night")),
]))
made.append(frames("compare-05-spot-card-1600.jpg", [
    ("TRƯỚC", "thẻ chỗ làm", before("b12-spot-card-1600.jpg")),
    ("SAU", "một nút hổ phách, một nút mực", after("spot")),
]))

made.append(save("compare-06-phone-412.jpg", stack([
    strip([
        ("TRƯỚC", "I3-17, 13:38", before("i3-17-phone-width-412-merchant.jpg")),
        ("TRƯỚC", "I3-17b, 13:41", before("i3-17b-phone-width-412-merchant-card.jpg")),
        ("SAU", "13:38 · biển cách mép 12 px", after("phone-merchant", "412")),
        ("SAU", "13:41 · phiếu 45%, lời kể gập", after("phone-merchant-open", "412")),
        ("SAU", "08:12 · khi bán được", after("merchant", "412")),
    ], 860),
    strip([
        ("SAU", "08:13 · quay lại đảo", after("return", "412")),
        ("SAU", "08:14 · đã bấm thu", after("collect", "412")),
        ("SAU", "hạc thư, phiếu thấp", after("crane", "412")),
        ("SAU", "chỗ làm cũng là phiếu", after("spot", "412")),
        ("SAU", "Sổ chiếm 70%", after("ledger-trade", "412")),
    ], 860),
], gap=14)))

tabs = ["today", "trade", "kitchen", "build", "defence"]
made.append(save("compare-07-ledger-tabs.jpg", stack([
    stack([labelled(before(f"b0{i + 2}-ledger-{tab}-1600.jpg").crop(RIGHT), "TRƯỚC", tab) for i, tab in enumerate(tabs)], gap=8, horizontal=True),
    stack([labelled(after(f"ledger-{tab}").crop(RIGHT), "SAU", tab) for tab in tabs], gap=8, horizontal=True),
], gap=14)))

panels_before = ["b07-settings-menu-1600.jpg", "b08-help-1600.jpg", "b10-weather-panel-1600.jpg", "b09-perf-panel-1600.jpg", "b11-journal-1600.jpg"]
panels_after = ["menu", "help", "weather", "perf", "journal"]
panel_names = ["cài đặt", "điều khiển", "mùa và thời tiết", "hiệu năng (bảng mở)", "nhật ký"]
made.append(save("compare-08-panels.jpg", stack([
    stack([labelled(before(name).crop(RIGHT), "TRƯỚC", note) for name, note in zip(panels_before, panel_names)], gap=8, horizontal=True),
    stack([labelled(after(name).crop(RIGHT), "SAU", note) for name, note in zip(panels_after, panel_names)], gap=8, horizontal=True),
], gap=14)))

hud_box, tool_box = (0, 0, 560, 100), (1260, 0, 1600, 100)
old, new = before("b18-i3-merchant-1600.jpg"), after("merchant-closed")
made.append(save("compare-09-icons-in-hud.png", stack([
    labelled(stack([old.crop(hud_box), old.crop(tool_box)], gap=8, horizontal=True), "TRƯỚC", "dải kho và hàng nút, cỡ thật"),
    labelled(stack([zoom(old.crop(hud_box)), zoom(old.crop(tool_box))], gap=8, horizontal=True), "TRƯỚC", "phóng 3 lần, không làm mịn"),
    labelled(stack([new.crop(hud_box), new.crop(tool_box)], gap=8, horizontal=True), "SAU", "cỡ thật"),
    labelled(stack([zoom(new.crop(hud_box)), zoom(new.crop(tool_box))], gap=8, horizontal=True), "SAU", "phóng 3 lần, không làm mịn"),
])))

made.append(frames("compare-10-crane-trade.jpg", [
    ("TRƯỚC", "I3-09, 10:15", before("i3-09-letter-crane-card.jpg")),
    ("TRƯỚC", "I3-10, 10:18: tin trên đầu và chữ bay cùng nói một việc", before("i3-10-swapped-8-logs-for-the-blue-feather.jpg")),
    ("SAU", "10:15: hình món + có/cần 8/8 + nút «Đổi 8 củi»", after("crane")),
    ("SAU", "10:18: «Đã nhận Lông vũ xanh · kệ đồ lạ 2/20» tại hàng vừa đổi, nền đặc", after("crane-done")),
]))

made.append(frames("compare-11-curio-shelf.jpg", [
    ("TRƯỚC", "I3-11, 10:40: Sổ cuộn tới «Kệ đồ lạ · 2/20»", before("i3-11-ledger-curio-shelf.jpg")),
    ("SAU", "cùng số liệu (1 xu, 137 tinh thể, cấp 3): hai ô có hình trên một tấm ván, số 2/20, món mới có thẻ «mới»", after("ledger-shelf-scrolled")),
]))

stages = [
    ("SAU", "đang tới: huy hiệu sát mép", after("crane-arriving").crop((0, 380, 520, 720))),
    ("SAU", "đã đậu: biển trải tên", after("merchant-closed").crop((60, 380, 580, 720))),
    ("SAU", "còn 1 phút: vẫn bình thản", after("merchant-leaving").crop((60, 380, 580, 720))),
]
grounds = [
    ("SAU", "trời sáng · Cao", after("sign-sky-high").crop((228, 430, 628, 730))),
    ("SAU", "trời sáng · Thấp", after("sign-sky-low").crop((228, 410, 628, 710))),
    ("SAU", "lá dày · Cao", after("sign-leaves-high").crop((540, 520, 940, 820))),
    ("SAU", "lá dày · Thấp", after("sign-leaves-low").crop((540, 500, 940, 800))),
]
made.append(save("compare-12-guest-signs.jpg", stack([
    stack([labelled(picture, label, note) for label, note, picture in stages], gap=8, horizontal=True),
    stack([labelled(picture, label, note) for label, note, picture in grounds], gap=8, horizontal=True),
    stack([labelled(zoom(picture.crop((100, 60, 300, 180)), 2), label, note + " · phóng 2 lần") for label, note, picture in grounds], gap=8, horizontal=True),
], gap=14)))

made.append(save("compare-13-receipts.jpg", stack([
    stack([
        labelled(before("i3-10-swapped-8-logs-for-the-blue-feather.jpg").crop((300, 0, 1300, 520)), "TRƯỚC", "I3-10: tin trên đầu + chữ bay nhạt trên lá"),
    ], horizontal=True),
    stack([
        labelled(after("collect").crop((0, 0, 720, 300)), "SAU", "thu củi: phiếu trả lời"),
        labelled(after("chest").crop((180, 470, 900, 770)), "SAU", "mở rương: phiếu nhỏ trên biển"),
    ], gap=8, horizontal=True),
    stack([
        labelled(after("merchant-sold").crop((330, 330, 1050, 780)), "SAU", "bán củi: tại hàng vừa bán"),
        labelled(after("crane-done").crop((330, 330, 1050, 780)), "SAU", "đổi với hạc: tại hàng vừa đổi"),
    ], gap=8, horizontal=True),
], gap=14)))

made.append(save("compare-14-phone-more-412.jpg", strip([
    ("TRƯỚC", "HUD 412", before("b14-hud-412.jpg").crop((0, 0, 412, 860))),
    ("SAU", "đủ bốn biển chờ thu", after("hud", "412")),
    ("SAU", "«Thêm»: năm hàng", after("menu", "412")),
    ("SAU", "«Cài đặt», một bước vào", after("menu-settings", "412")),
    ("SAU", "hiệu năng", after("perf", "412")),
    ("SAU", "đêm", after("night", "412")),
    ("SAU", "kệ đồ lạ", after("ledger-shelf-scrolled", "412")),
], 860)))

made.append(frames("compare-15-journal-instead-of-toasts.jpg", [
    ("TRƯỚC", "I3-03: «lên cấp 3», «đơn mới», «lái buôn neo» là ba thông báo giữa màn hình", before("i3-03-merchant-card-32-coins-short.jpg")),
    ("SAU", "cùng ba việc nằm trong nhật ký ngày 4; trên màn chỉ còn chấm báo ở nút Sổ", after("journal-day4")),
]))

# the two pairs the round-1 review asked to see at true 16 px, unlabelled, on paper and on glass (no zoom)
FOUR = (33, 1124, 1553, 1254)
made.append(save("compare-16-four-icons-16px.png", labelled(
    Image.open(after_dir / "icons-sheet.png").convert("RGB").crop(FOUR),
    "SAU", "vòm · hiệu năng · xu · lõi sương ở 16 px thật, một màu rồi có màu, trên giấy và trên kính (ảnh không phóng)")))

# the pair the round-1 review asked for: before and after the press, store 13/18 and 13 logs waiting, at 1600 and at 412
SLIP = (0, 0, 1180, 430)
made.append(save("compare-17-collect-pair.jpg", stack([
    stack([
        labelled(after("return").crop(SLIP), "SAU · trước bấm", "1600 · kho 13/18, chờ 13, còn 5 chỗ → nút «Thu 5 khúc củi»"),
        labelled(after("collect").crop(SLIP), "SAU · sau bấm", "1600 · «Đã cất 5 · Còn 8 ở đống củi», HUD 18/18 +5, biển «8 kho đầy», không thông báo nào khác"),
        labelled(after("collect-full").crop(SLIP), "SAU · kho đã đầy", "1600 · nút thu khóa, lý do ngay cạnh nút, không có nút hổ phách"),
    ]),
    stack([
        labelled(after("return", "412"), "SAU · trước bấm", "412"),
        labelled(after("collect", "412"), "SAU · sau bấm", "412"),
        labelled(after("collect-full", "412"), "SAU · kho đã đầy", "412"),
    ], gap=8, horizontal=True),
], gap=14, horizontal=True)))

# round 3 (review-astra-2 P1): the ledger holds 3/3, then 2/3 after «Gửi hàng»; both scrolled to the same two new orders
BOOK = (1100, 0, 1600, 900)
HUD = (0, 0, 620, 130)
made.append(save("compare-18-orders-full-pair.jpg", stack([
    strip([
        ("ĐỢT 2", "1600 · lỗi P1: hai nút mực", before("r2-ledger-trade-right-1600.jpg")),
        ("SAU · 3/3", "1600 · «Nhận đơn» khóa", after("ledger-trade-scrolled").crop(BOOK)),
        ("SAU · 2/3", "1600 · «Nhận đơn» mở lại", after("ledger-trade-sent-scrolled").crop(BOOK)),
        ("SAU · 3/3", "412 · khóa", after("ledger-trade-scrolled", "412")),
        ("SAU · 2/3", "412 · mở lại", after("ledger-trade-sent-scrolled", "412")),
        ("SAU · 2/3", "412 · đầu sổ", after("ledger-trade-sent", "412")),
    ], 860),
    stack([
        labelled(after("ledger-trade").crop(HUD), "SAU · 3/3", "11:15 · 462 xu, 7 trứng"),
        labelled(after("ledger-trade-sent").crop(HUD), "SAU · 2/3", "11:16 · 477 xu «+15», 4 trứng"),
        labelled(zoom(after("ledger-trade-scrolled").crop((1345, 500, 1565, 660)), 2), "SAU · 3/3", "phóng 2 lần"),
        labelled(zoom(after("ledger-trade-sent-scrolled").crop((1345, 490, 1565, 650)), 2), "SAU · 2/3", "phóng 2 lần"),
    ], gap=8, horizontal=True),
], gap=14)))

# round 3 (review-astra-2 P3): «Giỏ đã đầy» (the basket at the place) and «Kho … đã đầy» (the store) in the open card
CARD = (700, 100, 1500, 560)
made.append(save("compare-19-basket-or-store-full.jpg", stack([
    stack([
        labelled(after("spot").crop(CARD), "SAU · giỏ đầy", "1600 · «Giỏ đã đầy · 19 khúc củi chờ thu» trên nút hổ phách «Thu 19 khúc củi»"),
        labelled(after("spot-held").crop(CARD), "SAU · kho đầy", "1600 · «Kho củi đã đầy 18/18» trên nút khóa; không có nút hổ phách"),
        labelled(after("ledger-today").crop((1100, 430, 1600, 800)), "SAU · Sổ", "1600 · «Giỏ đã đầy…», «Giỏ đầy sau…»"),
    ]),
    stack([
        labelled(after("spot", "412"), "SAU · giỏ đầy", "412"),
        labelled(after("spot-held", "412"), "SAU · kho đầy", "412"),
        labelled(after("collect-full", "412"), "SAU · phiếu", "412 · kho đầy"),
    ], gap=8, horizontal=True),
], gap=14, horizontal=True)))

for path in made:
    print(path.name, Image.open(path).size)
