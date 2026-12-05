# C1 · Tomori — cách nhập vào `dao-coi-nuoc.html` (đợt 4)

Dành cho người điều phối. Phiên C1 **không** sửa trang; mọi thứ dưới đây đã chạy trên bản thử `prototypes/c1-tomori/page.html`
(trang đang chạy + đúng 11 chỗ thay). Bằng chứng và số đo: `production/qa/evidence/C1/notes.md`.
**Đợt 4 chỉ đổi model** (bản xa của váy, xem mục 3): hai file `dao-tomori-*.js` mới; 11 chỗ thay giữ nguyên từng chữ và `page.html` không được tạo lại.

## 1. File cần thêm vào repo

| File | Cỡ | Ghi chú |
|---|---|---|
| `dao-tomori-1.js` | 14 000 045 byte | nửa đầu VRM dẫn xuất (base64) |
| `dao-tomori-2.js` | 10 972 941 byte | nửa sau |

Cùng định dạng với `dao-model-*.js`. VRM bên trong: 18 729 672 byte (đợt 3: 18 728 880).

- `dao-model-1.js`, `dao-model-2.js`, `dao-model-3.js`: trang không còn nạp. **Tôi để nguyên** (trang thử `?model=before` còn dùng); xoá hay giữ do người điều phối quyết.
- `prototypes/c1-tomori/build/` tái tạo được bằng script — **đừng commit**. Trong đó `build/r2/` là bản sao model đợt 2, chỉ để chụp so sánh.
- `prototypes/c1-tomori/page-r2.html` (model đợt 2 + 7 chỗ thay đầu) chỉ để chụp so sánh, **không** phải thứ cần nhập.
- `prototypes/c1-tomori/build/r3/` là bản sao model, lưới và script đợt 3 (bản Astra chấm 7,8); `prototypes/c1-tomori/page-r3.html` là `page.html` trỏ sang model đó. Cũng chỉ để chụp đối chứng.

## 2. Mười một chỗ thay trong trang

Nguồn chuẩn là danh sách `PATCHES` trong `prototypes/c1-tomori/tools/make_page.py` (chuỗi cũ → chuỗi mới, chép nguyên văn từ đó).
Mỗi chuỗi cũ phải khớp **đúng một lần**; script dừng với `PATCH FAILED (<nhãn>)` nếu trang đã đổi ở chỗ đó.
Lần chạy cuối (đợt 3): cả 11 khớp, `node tools/orchestra/check-page.mjs prototypes/c1-tomori/page.html` → `0 failed`.
Đợt 4 không chạy lại `make_page.py`; kiểm chỉ-đọc ngày 2026-12-05: cả 11 chuỗi cũ vẫn khớp đúng một lần trong `dao-coi-nuoc.html` lúc đó (trang đang được phiên khác sửa, nên phải kiểm lại lúc nhập).

### 1–7 · mặc đồ (đợt 2, không đổi)

| # | Ở đâu | Đổi gì |
|---|---|---|
| 1 | `loadBundled` | nạp `dao-tomori-1.js`, `dao-tomori-2.js` thay cho ba file `dao-model-*.js` |
| 2 | ngay trước `async function loadVRM(` | chèn `fitOutfit(vrm)` và `fitShow()` (khối `FIT_FUNCTIONS`) |
| 3 | `loadVRM` | `V.fit=bundled?fitOutfit(vrm):null; V.robe=!!bundled&&!V.fit;` |
| 4 | `stepAgent`, dòng `P_.hat.visible=…` | khi có `V.fit`, luật mũ chuyển sang `V.fit.hat`, mũ thủ tục `P_.hat` ẩn |
| 5 | chỗ đặt `P_.hatFeather.visible=lv>=9` | nhớ thêm `V.lv=lv` |
| 6 | `vrmLod` | gọi `fitShow()` sau khi bật/tắt viền |
| 7 | `unloadVRM` | `V.fit=null` |

### 8–11 · đặt đế ủng lên mặt đất được vẽ (đợt 3, mới)

Vì sao cần: nhóm `island` nhấp nhô `sin(.31 t)·.06` còn `P_.root` gắn thẳng vào cảnh, nên đất dâng qua chân cô rồi tụt khỏi chân cô;
và dải sỏi (cao hơn `hAt` 0,02–0,05) cùng đá rời (tới 0,08) nằm trên độ cao mà `groundAt` trả về. Áo choàng cũ che mất cả hai.

| # | Ở đâu | Đổi gì |
|---|---|---|
| 8 | `loadVRM`, ngay sau `V.s=.5/h0;` | `V.sole=[…]`: bốn khớp (mắt cá, ngón; trái, phải) của rig chuẩn hoá kèm độ cao nghỉ của chúng tính bằng đơn vị đảo |
| 9 | `stepAgent`, dòng `P_.root.position.set(AG.x,AG.y,AG.z)` | cộng `island.position.y*(1-sstep(.2,1.5,over))` vào y (theo nhịp nổi, tắt dần khi bay); đặt `Tread.on=!air&&!AG.inside&&groundAt(…)===hAt(…)` |
| 10 | ngay trước `function applyVRM(dt)` | chèn `Tread`, `treadAt(x,z,i)`, `treadPlant()` (khối `TREAD_FUNCTIONS`) |
| 11 | `applyVRM`, ngay trước dòng `if(Math.hypot(AG.x-V.lastX,…` | gọi `treadPlant();` — sau khi chân đã vào tư thế, trước `m.update` |

- `treadAt(x,z,i)`: lớp lát cao hơn `hAt` bao nhiêu tại điểm đó. Dải sỏi: **chép công thức mặt cắt của `loadPaths` (`row`)**:
  `.02+si*.0011+.014*(1-max(1/3,|v|/W2))`, theo `PATHS` và cấp `paths` (đoạn ≥ 7 chỉ từ cấp 3). `W2` đọc từ chính lưới `path ribbon`.
  Đá rời: một tia xuống riêng `anim.pathArt.stones[0]`, chỉ khi điểm đó nằm trên dải sỏi và đá đang được vẽ (`A.l<2`).
  Có nhớ theo từng điểm đế: bàn chân chưa dịch quá 0,004 thì không dò lại. **Nếu đổi độ cao dải sỏi trong `loadPaths`, phải đổi cùng chỗ này.**
- `treadPlant()`: dịch `P_.root.position.y` để điểm đế thấp nhất nằm trên mặt được vẽ dưới nó; kẹp trong −0,08…+0,10; nhân với `sstep(.4,.47,J.hip)`
  nên chỉ tác dụng khi đứng/đi. Ngồi, quỳ, trong nhà, trên cầu, trên bến, đang bay: gốc chỉ cộng nhịp nổi.
- Áp dụng cho mọi VRM (kể cả model người chơi tự nạp), vì lỗi là của trang chứ không của riêng bộ đồ. Model không có khớp ngón: dùng hai mắt cá.
  Phù thủy thủ tục (không VRM): chỉ theo nhịp nổi.
- Không thêm lượt vẽ, vật liệu, shader. Chi phí: mỗi tia dò đá ≈ 0,05 ms trên máy đo, tối đa bốn tia một khung; chưa đo ms/khung trong trang.
- Những thứ đọc `AG.y` (không đọc `P_.root.position.y`) không đổi. Vật cầm tay và mũ bám theo xương nên đi theo cô.
- **Chưa kiểm:** Mun, gà và sinh vật khác có theo nhịp nổi của đảo hay không.

Sau khi nhập: **đổi `ASSET_V`** (hiện `'b10'`).

## 3. Trang cần biết gì về model

- **Phần** (tên mesh; mỗi phần có bản xa `<tên>_L1`): `C1_Base` (áo, yếm ngực, khăn, ủng — luôn hiện), `C1_Skirt` (váy, vạt tạp dề, túi, dải eo, nơ; ẩn khi `anim.tucked`),
  `C1_Hat`, `C1_HatWorn` (cấp ≤ 4), `C1_HatRibbon` (cấp ≥ 5), `C1_HatFeather` (cấp ≥ 9), `C1_Winter` (mùa 3).
- **Mức chi tiết:** bản `_L1` hiện khi `V.outOn` tắt — cùng ngưỡng trang đã dùng để tắt viền (≈ 20–24 đơn vị ở Cao, 1600×900). Không thêm ngưỡng mới.
  **Từ đợt 3 bản xa không chỉ thưa lưới hơn mà còn phẳng hơn về hình:** váy một màu sẫm liền (ô atlas `skirt_far`), không váy lót, vạt tạp dề ngắn hơn và đứng ra khỏi váy, túi to hơn, dải eo rộng hơn.
  **Từ đợt 4 vạt bản xa không còn đối xứng:** cánh bên phải của cô quấn qua hông ra lưng tới 162° tính từ chính diện ở mọi độ cao và có góc dưới vuông; cánh trái như đợt 3 (138° → 116°, góc bo). Váy sẫm còn lộ ở sau hông trái.
  Các hằng số `FAR_*` trong `prototypes/c1-tomori/blender/tomori_outfit.py`.
- **Vật liệu:** `C1_Outfit`, `C1_Hat`, `C1_Glow` — MToon, chung một atlas 2048².
- **Mùa:** dời `offset` của `map`, `shadeMultiplyTexture`, `emissiveMap`: `(sea % 2 * 0.5, (sea >> 1) * 0.5)`, `sea = seasonNow()` (0 xuân … 3 đông).
- **Mũ:** dùng lại luật có sẵn; khi mũ hiện, hai chỏm tóc tai (vật liệu `HAIR_06`) ẩn.
- **Lò xo:** 6 chuỗi váy nằm sẵn trong `VRMC_springBone`.

## 4. Không đổi hành vi ở đâu

- Model VRoid người chơi tự nạp: `fitOutfit` trả `null` → mặc đồ như cũ. (Chỗ thay 8–11 thì áp dụng cho nó: chân nó cũng sẽ theo đảo và đứng trên lớp lát.)
- Model đi kèm cũ: không có `C1_*` → `V.robe=true` như trước.
- Không thêm render pass, đèn, shadow caster, texture ngoài atlas.

## 5. Dựng lại từ đầu

Cần Blender 5.2 và Python có Pillow + numpy. Chạy từ gốc repo:

1. Trong Blender (file `prototypes/c1-tomori/build/tomori-outfit.blend`): chạy `prototypes/c1-tomori/blender/tomori_outfit.py`, gọi `build_outfit()` rồi `export_outfit(…/build/outfit.glb)`.
   Kích thước là hằng số đặt tên: `HAT_TIP`, `BRIM_RADIUS`, `APRON_WRAP`, `APRON_LENGTH`, `WAISTBAND`, `POUCH_ARC`, `BOW_TURN`, `HEM_Z`, và `FAR_APRON_WRAP`, `FAR_APRON_LENGTH`, `FAR_APRON_LIFT`, `FAR_POUCH`, `FAR_WAISTBAND`, `FAR_APRON_WING` (bên nào, tới bao nhiêu độ), `FAR_APRON_WING_COLUMNS` cho bản xa.
2. `python prototypes/c1-tomori/tools/paint_atlas.py` — bảng màu `SEASONS`; `HEM_CALM` (gấu thu), `TIE_DEEP` (dải eo), `FAR_SKIRT_DEEP` (váy bản xa); bố cục ô ở `prototypes/c1-tomori/blender/atlas_layout.json`.
3. `python prototypes/c1-tomori/tools/build_tomori.py` — ghép vào VRM gốc, ghi `dao-tomori-1.js`, `dao-tomori-2.js`; dừng nếu khối licence khác bản gốc.
4. `python prototypes/c1-tomori/tools/make_page.py` — tạo lại `prototypes/c1-tomori/page.html` (và `page-r2.html` nếu còn `build/r2/`).
5. `node tools/orchestra/check-page.mjs prototypes/c1-tomori/page.html`.

Công cụ chụp và đo (trình duyệt riêng `PT_PORT=9383`, `PT_WEB=8783`): `prototypes/c1-tomori/tools/shoot.mjs` + kế hoạch trong `prototypes/c1-tomori/tools/plans/` (tiền tố `r3-`, `r4-`);
`prototypes/c1-tomori/tools/page-yaw.js` (máy quay đang nhìn cô từ hướng nào, bản xa có đang hiện không);
`prototypes/c1-tomori/tools/page-tomo.js` (giờ, bước, máy quay, đồng hồ cảnh); `prototypes/c1-tomori/tools/page-soles.js` (đế so với mặt được vẽ);
`prototypes/c1-tomori/tools/page-ground.js` và `prototypes/c1-tomori/tools/page-survey-ground.js` (cái gì được vẽ dưới chân).
Trang thử chỉ có model: `prototypes/c1-tomori/index.html?model=before|after&ui=0` (từ đợt 3 có cùng phép đặt đế trên mặt phẳng; `__c1.set({plant:false})` để tắt; từ đợt 4 thêm `&from=build/r3/` để nạp model của đợt trước).

## 6. Licence

Model gốc không phải CC0. Bản dẫn xuất giữ nguyên khối `VRMC_vrm.meta` và thêm `asset.extras.derivedBy`. Điều khoản gốc vẫn áp dụng:
phi thương mại, không phân phối lại/bán lại, không ngụ ý được pixiv bảo trợ. Đừng sửa khối meta khi nhập.

## 7. Chưa làm / cần người khác

- Chưa đo ms/khung trên Iris Xe (model và `treadPlant`).
- Chưa thử với save thật của người chơi (bằng chứng dùng save cấp 10 bơm bằng `prototypes/c1-tomori/tools/page-save.js`).
- Chưa sửa: váy/yếm xuyên bến khi ngồi; bàn tay giao vành mũ ở tư thế giật mình (hai P2 trong `production/qa/evidence/C1/review-astra-1.md`).
- Bản xa nhìn từ sau–trái không có cánh yếm (đợt 4 chỉ mở cánh phải, theo đề xuất của Astra); chưa có khung trong cảnh từ chính lưng và sau–trái.
- Viền tóc kem của trang là `#ead9c2`; mốc gợi ý `#e2d2c0`, Astra đã nói không cần viền mạnh hơn.
