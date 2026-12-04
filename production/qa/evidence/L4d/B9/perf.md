# L4d / B9: LOD mặt đất, cỏ theo khoảng cách, ba mức lưới cho đồ vải

Trang: `dao-coi-nuoc.html` 838 720 byte (gzip 288 510); trước B9 825 340 / 283 136.
`dao-soft.js` 794 221 byte (gzip 438 987); trước B9 1 982 369 / 836 945 (nhẹ đi 60 %).
File mới: `blender/soft_lod.py`, `blender/pack_soft.py`. Nguồn `blender/soft.glb` giữ nguyên.
Số đo thô trong thư mục này: `numbers-before.json`, `numbers-after.json`, `numbers-1080p.json`, `bench-interleaved.json`, `ground-sweep.json`, `soft-lod-report.json`, `smoke.json`.

Máy đo: máy phát triển (GTX 1660 SUPER), Chromium headless qua playtest (`PT_PORT=9380`, `PT_WEB=8766`), khung vẽ 1584×805, `pr = 1`; một lần đo thêm ở khung 1904×985.
Trang "trước" là bản ở HEAD (cùng nội dung commit d2427e6) kèm `dao-soft.js` cũ, mở trên cùng server và cùng save với trang "sau"; bản sao tạm đó đã xoá sau khi đo.
"save mới" = đảo vừa tạo; "dựng hết" = `tools/tiers.js` (mọi công trình ở bậc cao nhất, ba trụ phòng thủ); "góc mặc định" = máy quay lúc mở trang
(`HERO_DIR × 57`, nhìn (0, 1, 0)); "wide" = góc rộng của B1–B8.
Phiên 2 ghi `dao-props.js`, `dao-small.js`, `dao-critters.js` lúc 13:14, giữa loạt đo "trước" ngoài trời (12:34–12:46) và loạt đo "sau" cuối cùng (13:26–13:41) ở khung 1584×805.
Ảnh hưởng tới các bảng dưới: mọi owner ngoài ba nhóm tôi đổi (mặt đất, cỏ, đồ vải) cộng lại lệch dưới 450 tam giác và 2 lượt vẽ giữa hai loạt.
Loạt trong nhà (12:40–12:42), loạt ở khung 1904×985 và các loạt benchMs lúc máy yên đo "trước" và "sau" cách nhau vài phút, trên cùng một bộ file.

## Đã đổi gì

### 1. Mặt đất: một lưới, một lượt vẽ, mỗi ô một bước (`Ground`, `groundLod`)
- Trước: ba lưới riêng cho ba mức (240×680, 120×340, 60×170 ô), đổi cả lưới theo mức chất lượng; mức Cao luôn vẽ 327 080 tam giác.
- Sau: chỉ dựng lưới 240×680 (163 881 đỉnh). Lưới chia thành 170 ô (10 vành × 17 múi, mỗi ô 24 vòng × 40 nan). Mỗi ô vẽ ở một trong ba bước:
  mọi đỉnh, cách một đỉnh, cách ba đỉnh. Các bước thưa dùng lại chính các đỉnh của lưới dày, nên màu và pháp tuyến không đổi.
- Về phía tâm đảo các nan sít lại, nên các vành trong bỏ bớt nan (hệ số 2, 2, 2, 4 từ vành thứ tư vào tâm) cho tới khi một cung ở đó dài cỡ một cung ở mép.
  Riêng việc này bớt 22 % tam giác khi mọi ô ở bước dày nhất (327 080 → 254 660) mà ô nào cũng không thưa hơn ô ở mép.
- Chọn bước theo sai số trên màn hình. Với ô \(T\) và bước \(L\), gọi \(e_L\) là độ cao bị mất (phân vị 95 trên các đỉnh của ô, đo lúc dựng) và \(c_L\) là cỡ ô lưới ở mép
  (\(c_1 = 0{,}24\), \(c_2 = 0{,}48\) đơn vị). Bước \(L\) được dùng khi khoảng cách \(D\) tới phần gần nhất của ô đang nằm trong khung thoả

  \[ \frac{D}{k} \ge \max\!\left(\frac{e_L}{1{,}25\ \text{px}},\ \frac{c_L}{p_L}\right),\qquad k = \frac{H}{2\tan(13^\circ)},\quad p_1 = 18\ \text{px},\ p_2 = 13\ \text{px} \]

  với \(H\) là chiều cao ảnh thật (điểm ảnh). Ở khung 805 điểm ảnh, đồng cỏ phẳng chuyển sang bước 2 từ khoảng 23 đơn vị và bước 4 từ khoảng 64 đơn vị;
  ở khung 985 là 28 và 79. Ô có bờ suối (sai số lớn) giữ bước dày lâu hơn; vài ô ở thượng nguồn suối (2 tới 5 ô tuỳ cỡ khung) giữ bước dày tới gần hết tầm zoom.
- Có trễ ±6 % quanh ngưỡng để ô nằm sát ngưỡng không nhấp nháy. Hệ quả: số tam giác ở cùng một góc phụ thuộc máy quay vừa đi từ xa lại hay từ gần ra
  (góc mặc định, khung 805: 76 402 khi vừa mở trang, tới 95 210 khi vừa lùi ra từ cận cảnh).
- Ô ngoài khung nhìn vẽ ở bước thưa nhất, không bỏ hẳn, nên quay máy nhanh không bao giờ thấy lỗ.
- Mép giữa hai ô khác bước: ô thưa lấy luôn các đỉnh của ô dày dọc cạnh chung (quạt quanh đỉnh giữa ô lưới, hoặc khâu kiểu dây kéo khi ô lưới chỉ dày một vòng),
  nên không có đỉnh nào nằm giữa một cạnh hở. Dải mép tối dưới vành đảo cắt theo bước của chính ô ở mép. Xem `ground-lod-map.png` (sơ đồ vẽ lại từ bộ đệm chỉ số, không phải ảnh chụp trang).
- Vừa không bao giờ dày hơn bước 2, Thấp luôn ở bước 4: đúng các lưới hai mức đó có trước đây (cộng phần bỏ nan ở các vành trong).
  Tối đa giữ bước dày ra xa gấp đôi (`lod: 2`).
- Bộ đệm chỉ số ghi lại chỉ khi có ô đổi bước, và chỉ từ ô đầu tiên thay đổi trở đi.

### 2. Cỏ theo khoảng cách, chỉ ở mức Cao (`grassLod`, `buildGrass`)
- Trước: mức Cao luôn vẽ 76 000 túm × 3 lá = 228 000 tam giác.
- Sau: thước đo là khoảng cách từ máy quay tới mặt đất gần nhất, quy về ảnh cao 1080 điểm ảnh (\(d' = d \cdot 2339 / k\)). Từ \(d' = 30\) tới \(70\):
  số túm còn lá thứ ba giảm dần về 0, số túm giảm dần về 93 %, phần còn lại rộng dần tới 1,25 lần để giữ độ phủ.
  Các túm nằm ngẫu nhiên trong bộ đệm nên vẽ phần đầu là thưa đều mọi bãi cỏ; các túm sát chỗ cắt đứng "mọc dở" nên lá nhô lên, thụt xuống theo máy quay chứ không bật ra.
- Lượt vẽ: gần là 1 lượt (3 lá mỗi túm), xa hẳn là 1 lượt (2 lá), ở giữa là 2 lượt (lượt thứ hai `anim.grass3` chỉ vẽ lá thứ ba của những túm còn giữ, dùng chung bộ đệm và vật liệu).
- Dưới \(d' = 30\) (mọi cận cảnh) cỏ y như cũ. Vừa, Thấp, Tối đa không đổi (`grassFar: 1`).

### 3. Đồ vải: ba mức lưới (`blender/soft_lod.py` → `dao-soft.js`, `loadSoft`, `softLod`)
- Không mô phỏng lại vải; đọc `blender/soft.glb` (đúng bản đang dùng) rồi làm L0/L1/L2 cho từng món. Chạy lại script cho ra đúng từng byte của GLB đang nhúng.
- Gối, đệm, chăn gấp: hàn lại các đỉnh GLB đã tách rồi thu cạnh (edge collapse).
- Ghế bành: sáu khối đệm lồng vào nhau, thu từng khối riêng; khối đế giữ nguyên ở L0 và L1; bốn chân gỗ giữ nguyên.
- Chăn ngày và khăn bàn (tấm mỏng có độ dày): lấy lại mặt trên đúng theo lưới đã mô phỏng, bỏ nguyên hàng và cột ở chỗ phẳng, giữ ở chỗ gập; L0 làm dày lại, L1/L2 là một lớp.
- Chăn lúc ngủ (nếp dồn một bên): thu cạnh mặt trên.
- Rèm (là một công thức hình sin): dựng lại với ít cột và hàng hơn, nếp vẫn đều.
- Mọi mức nhẹ lấy pháp tuyến và UV của bản dày tại điểm gần nhất, nên bóng đổ trên vải và hoa văn giống bản dày.
- Trang: mỗi món giữ một mesh, `softLod` đổi geometry theo khoảng cách tới mặt gần của món đó: L0 dưới 8 đơn vị, L1 tới 22, L2 xa hơn (trễ ±0,6 và ±0,8).
  Thấp lùi một bậc (gần là L1, từ 8 đơn vị là L2). Không làm gì khi trong nhà không được vẽ.

| món | gốc | L0 | L1 | L2 | lệch mặt L0 / L1 / L2 (mm, lớn nhất) |
|---|---|---|---|---|---|
| Ghế bành (kể cả 144 tam giác chân gỗ) | 4 172 | 1 702 | 1 042 | 518 | 2,2 / 3,6 / 6,6 |
| Chăn gấp | 3 888 | 960 | 380 | 150 | 0,2 / 0,8 / 2,5 |
| Đệm của Mun | 3 888 | 960 | 380 | 150 | 0,3 / 0,7 / 1,4 |
| Đệm ghế ăn | 3 888 | 960 | 380 | 150 | 0,2 / 0,6 / 1,4 |
| Rèm (6 tấm) | 12 480 | 3 584 | 896 | 448 | 2,2 / 5,1 / 9,7 |
| Gối 1 | 5 808 | 1 400 | 560 | 208 | 0,4 / 1,0 / 3,3 |
| Gối 2 | 5 808 | 1 400 | 560 | 208 | 0,4 / 1,0 / 2,1 |
| Chăn ngày | 9 584 | 1 796 | 360 | 108 | 0,1 / (một lớp) / (một lớp) |
| Chăn lúc ngủ | 9 584 | 2 972 | 900 | 340 | 18,3 (phân vị 99: 3,5) / (một lớp) / (một lớp) |
| Khăn bàn | 4 824 | 920 | 180 | 72 | 0,1 / (một lớp) / (một lớp) |
| **cả file** | **63 924** | **16 654** | **5 638** | **2 352** | |

  Đơn vị mm là của nhà (trang vẽ nhà to 1,3 lần). Với ba món "một lớp", số lệch của L1/L2 chỉ là độ dày tấm vải đã bỏ (12 mm và 4 mm) nên không ghi.
  Chỗ lệch 18 mm của chăn lúc ngủ nằm trong vùng nếp nhàu ở mép buông, nơi bản gốc vốn lởm chởm.
  Vượt ngân sách "đạo cụ nhỏ ≤ 1 500": ghế bành 1 702, chăn ngày 1 796, chăn lúc ngủ 2 972, rèm 3 584 (sáu tấm, 597 mỗi tấm). Lý do: đây là các món to nhất trong phòng
  (0,8–1 m, rèm phủ ba cửa sổ) và chỉ được vẽ ở L0 khi máy quay cách dưới 8 đơn vị; ở góc nhấc mái mặc định cả nhóm là 5 780 tam giác.

### 4. Ghế bành thứ nhất không còn bị vẽ dưới mái đóng
Ghế bành gốc nằm ngoài nhóm đồ trong nhà (lưng ghế chạm tường đông nên `Inner.scan` bỏ sót), nên trước đây luôn được vẽ và đổ bóng dù mái đóng:
4 172 tam giác, 2 lượt vẽ cảnh ở mọi mức, 2 lượt vẽ bóng (Thấp: 1). Nay nó nằm trong nhóm `inner` như chiếc ghế thứ hai.

## Tam giác và lượt vẽ

### Cả khung, `perfReport(['low','high'])` (kể cả lượt vẽ bóng và hậu kỳ), góc mặc định 12h, khung 1584×805
| trạng thái | mức | lượt vẽ trước → sau | tam giác trước → sau |
|---|---|---|---|
| save mới | Thấp | 125 → 125 | 368 913 → 365 393 |
| save mới | Cao | 182 → 183 | 1 133 644 → 805 700 (−28,9 %) |
| dựng hết | Thấp | 200 → 198 | 413 124 → 401 000 |
| dựng hết | Cao | 273 → 272 | 1 216 087 → 878 978 (−27,7 %) |

Khung 1904×985, dựng hết: Cao 275 → 272 lượt vẽ, 1 215 769 → 930 589 tam giác (−23,5 %); Thấp 202 → 199, 413 011 → 401 085.
Ở Cao số lượt vẽ gần như đứng yên vì hai việc bù nhau: bớt 4 (ghế bành: 2 lượt cảnh + 2 lượt bóng) và thêm 1 (lá cỏ thứ ba ở khoảng giữa);
các lần `bench` liên tiếp cho đúng 273 → 270, còn `perfReport` lệch thêm ±2 theo sinh vật đang trong khung.

### Lượt vẽ cảnh, `drawReport` (không kể bóng), góc mặc định và góc rộng, khung 1584×805
| trạng thái | góc | mức | lượt vẽ | tam giác | mặt đất | cỏ + hoa dại |
|---|---|---|---|---|---|---|
| save mới | mặc định | Cao | 99 → 100 | 892 699 → 564 697 | 327 080 → 76 402 | 232 480 → 154 746 |
| save mới | mặc định | Thấp | 98 → 98 | 281 642 → 278 072 | 20 570 → 16 830 | 46 720 → 46 720 |
| save mới | rộng | Cao | 99 → 99 | 891 738 → 539 214 | 327 080 → 60 786 | 232 480 → 145 840 |
| dựng hết | mặc định | Cao | 157 → 158 | 954 176 → 621 279 (−34,9 %) | 327 080 → 76 402 | 232 480 → 154 746 |
| dựng hết | mặc định | Vừa | 160 → 155 | 593 030 → 561 616 | 81 940 → 55 388 | 116 240 → 116 240 |
| dựng hết | mặc định | Thấp | 155 → 155 | 314 043 → 306 031 | 20 570 → 16 830 | 46 720 → 46 720 |
| dựng hết | rộng | Cao | 157 → 157 | 950 642 → 593 421 | 327 080 → 60 786 | 232 480 → 145 840 |
| dựng hết | mặc định, khung 1904×985 | Cao | 159 → 158 | 953 898 → 672 890 (−29,5 %) | 327 080 → 96 534 | 232 480 → 186 176 |

Cột "cỏ + hoa dại" gồm 4 480 tam giác hoa dại không đổi. Phần của B9 trong số lượt vẽ cảnh: −2 ở mọi mức (ghế bành), +1 ở Cao khi cỏ ở khoảng giữa;
phần lệch còn lại (±1–3 giữa hai lần đo) là sinh vật ra vào khung.

### Khi máy quay lại gần (dựng hết, Cao, khung 1584×805)
| góc | tam giác cảnh | mặt đất | cỏ + hoa dại |
|---|---|---|---|
| mặc định lùi vào còn 47 đơn vị | 953 853 → 679 356 | 327 080 → 96 534 | 232 480 → 192 680 |
| mặc định lùi vào còn 38 đơn vị | 953 310 → 725 550 | 327 080 → 110 296 | 232 480 → 225 655 |
| đồng cỏ, cách 30 đơn vị | 980 845 → 793 953 | 327 080 → 144 676 | không đổi |
| suối, cách 25 đơn vị | 983 093 → 762 725 | 327 080 → 111 134 | không đổi |
| giữa đảo, cách 24 đơn vị | 1 014 424 → 856 830 | 327 080 → 173 896 | không đổi |
| mép đảo a | 1 009 320 → 857 354 | 327 080 → 175 372 | không đổi |
| mép đảo b | 1 023 996 → 902 906 | 327 080 → 210 528 | không đổi |
| mép đảo, chỗ suối đổ | 1 021 322 → 898 242 | 327 080 → 209 298 | không đổi |

Ở cận cảnh mặt đất chỉ bớt 35–45 %: phần lớn đảo vẫn nằm trong khung và trong tầm 23 đơn vị nên giữ bước dày. Cỏ không bớt (đúng ý: gần thì giữ nguyên).

### Đồ vải (dựng hết, mái nhấc)
| góc | mức | tam giác đồ vải | lượt vẽ bóng của đồ vải (tam giác) | tam giác cả cảnh |
|---|---|---|---|---|
| nhấc mái (15 đơn vị) | Cao | 58 512 → 5 780 | 12 (58 512) → 12 (5 780) | 1 156 822 → 918 363 |
| nhấc mái (15 đơn vị) | Thấp | 58 512 → 2 530 | 3 (20 536) → 3 (1 196) | 500 918 → 441 028 |
| cạnh giường, ngang tầm mắt | Cao | 46 280 → 11 020 | 7 (46 280) → 7 (11 020) | 1 115 840 → 848 651 |
| cạnh giường, ngang tầm mắt | Thấp | 46 280 → 3 316 | 1 (12 480) → 1 (896) | 462 888 → 416 016 |
| mái đóng, góc mặc định | mọi mức | 4 172 → 0 | 2 (Thấp: 1) → 0 | |

"Vật nhỏ không đổ bóng ở Thấp": đã đúng từ trước nhờ `casterSweep` và vẫn đúng với lưới mới. Ở Thấp chỉ hai phần nệm ghế bành và rèm còn đổ bóng
(gối, đệm, chăn gấp, chăn ngày, khăn bàn, chân ghế đều không); tôi không sửa gì ở `casterSweep`.

## benchMs: không đổi trong mức nhiễu của máy đo
Máy phát triển không bị giới hạn bởi số tam giác, và phiên khác chạy song song làm số dao động. Ba loạt đo, dựng hết, góc mặc định:

| loạt đo | Cao trước | Cao sau | Thấp trước | Thấp sau |
|---|---|---|---|---|
| 6 vòng xen kẽ lúc máy bận (bản cỏ trước khi tách lá thứ ba), trung vị | 7,66 ms | 7,04 ms | 6,21 ms | 6,12 ms |
| 4 vòng xen kẽ lúc máy yên, trung vị | 5,55 ms | 6,03 ms | 4,89 ms | 4,88 ms |
| 4 vòng xen kẽ lúc máy yên, chỉ Cao, bản cuối | 5,90 ms (5,60–5,94) | 5,72 ms (5,59–5,77) | | |

Số từng vòng nằm trong `bench-interleaved.json`. Trong cùng một lần mở trang sau B9, bật/tắt hai LOD (`lod: 50`, `grassFar: 1` qua `perf.QUAL`), 3 lượt xen kẽ: tắt cả hai 5,92–5,95 ms, bật cả hai 5,51–5,67 ms.
Kết luận trung thực: trên GTX 1660 SUPER lợi ích ở Cao cỡ 0–0,3 ms, lẫn trong độ lệch ±0,3 ms giữa các lần mở trang; ở Thấp không đổi.
Tôi **không** có số đo trên Iris Xe; phần được lợi ở đó, nếu có, là chi phí đỉnh (ít hơn 250 nghìn tam giác mặt đất và 78 nghìn tam giác cỏ ở Cao), chưa kiểm.

## Chi phí của chính cơ chế LOD
- `Ground.step` mỗi khung: 0,002 ms khi máy quay đứng yên (so chữ ký rồi thoát); Thấp 0,003 ms kể cả khi máy quay chạy (thoát sớm).
- Trong một lượt quét cố ý dữ (zoom 57 → 8 → 57 đơn vị kèm xoay, 120 khung, 107 lần ghi lại chỉ số): trung bình 0,27 ms mỗi khung ở Cao, lớn nhất 0,6 ms;
  mỗi lần ghi gửi trung bình 1,1 MB chỉ số lên GPU (lớn nhất 2,1 MB). Vừa: 0,16 ms, 0,3 MB. Dùng bình thường thì ô đổi bước thưa hơn nhiều.
- Lúc dựng: bỏ được hai lần dựng lưới (51 512 đỉnh qua `hAt` và `groundCol`); thêm phần đo sai số từng ô, khoảng 32 ms trên máy phát triển. Tôi không đo riêng thời gian mở trang.
- Bộ nhớ: bộ đệm chỉ số 3,74 MB (như lưới dày cũ) và bộ nhớ đệm các mảnh chỉ số theo ô, mỗi ô tối đa 24 tổ hợp; bớt hai lưới Vừa và Thấp.

## Kiểm tra
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html`: `0 failed`.
- Smoke (`tools/orchestra/smoke-page.js`) trên bản cuối, đảo mới: `pass: true | console errors: 0`.
- `window.__log` rỗng sau mọi loạt chụp và đo.
- Không nứt: đi 600 tư thế máy quay (từ 2,5 tới 140 đơn vị, đổi qua lại bốn mức chất lượng, 282 tổ hợp bước khác nhau), đọc lại bộ đệm chỉ số mỗi lần:
  0 cạnh hở ngoài vành dưới của dải mép, 0 cạnh trùng, 0 tam giác suy biến (`tools/crack.js`, kết quả trong `ground-sweep.json`).
- `blender/soft_lod.py` chạy lại cho GLB trùng từng byte với bản trong `dao-soft.js`; UV của các mức nhẹ lệch 0 so với bản dày tại điểm gần nhất
  (rèm 0,0017, chăn lúc ngủ L1 tối đa 0,11 ở vùng nhàu).
- Ảnh: 39 cặp `compare-*.jpg` cùng 11 ảnh cắt `compare-*-crop.jpg`: góc mặc định và góc rộng ở Cao/Thấp (save mới, dựng hết), Vừa, 18h, hạ, đông, khung 1904×985;
  lùi vào 47 và 38 đơn vị; ba cận mép đảo, ba cận mặt đất; trong nhà tám góc ở Cao và Thấp. `lod-*.jpg`: gốc | L0 | L1 | L2 của từng món đồ vải (render Blender, vật liệu một màu).

## Chưa kiểm được
- Chuyển động: mọi bằng chứng là ảnh tĩnh. Chưa xem video lúc zoom để tìm chỗ ô mặt đất đổi bước, lá cỏ thứ ba thụt xuống, hay đồ vải đổi lưới.
- Máy yếu thật (Iris Xe), mức Tối đa, mùa xuân, mưa và tuyết đang rơi, ban đêm trong nhà.
- Chăn lúc ngủ (`QuiltSleep`) trong trang: chỉ xem ở render Blender (`lod-QuiltSleep.jpg`), chưa chụp cảnh Tomori ngủ.
- Mặt đất ở Vừa nay có thể xuống bước 4 ở xa (khung 805: 26 ô xa ở góc mặc định); đã so ảnh góc mặc định, chưa so cận cảnh ở Vừa.
