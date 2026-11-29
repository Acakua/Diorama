# Prompt tạo ảnh concept: đảo lớn lên theo thời gian (bản 2, 2026-11-29)

Dùng cùng với [`production/plans/visual-progression.md`](../../production/plans/visual-progression.md).

## Cách dùng

- **Lưu ảnh** vào `C:\Users\Admin\Desktop\diorama\design\concept\`, đúng **tên tệp ghi trên từng prompt**
  (ví dụ `00a_island_day01.png`). Có nhiều bản thì thêm hậu tố `_v2`, `_v3`.
- Prompt viết bằng tiếng Anh vì phần lớn công cụ tạo ảnh hiểu tiếng Anh tốt hơn. Mỗi khối đã đủ mọi
  phần, nên **copy nguyên một khối** là dùng được.
- **Giữ cả đảo đồng nhất:**
  1. Tạo `00b_island_day30.png` trước. Đây là ảnh chuẩn của cả đảo.
  2. Với mọi prompt sau, nếu công cụ cho phép, đưa ảnh này vào làm **ảnh tham chiếu phong cách**
     (style reference hoặc image prompt).
  3. Nếu công cụ có seed, giữ cùng một seed.
- **Tờ tiến trình** (prompt có chữ "panels"): một ảnh ngang chia ô, cùng góc máy, từ cũ đến mới. Nếu
  các ô ra lệch nhau, tạo **từng ô riêng**: giữ phần đầu prompt và một dòng `Panel N`, xóa các dòng
  `Panel` khác. Lưu thành `<tên tệp>_p1.png`, `_p2.png`…
- Cú pháp tỉ lệ khung `--ar` là của Midjourney; công cụ khác thì xóa đi và chọn tỉ lệ trong giao diện.
- Không có tên họa sĩ, hãng phim hay game nào trong prompt. Ảnh chỉ để tham khảo nội bộ cho dự án
  phi thương mại này.

## Số đo của đảo (lấy từ code, dùng chung cho mọi prompt)

- **Thước đo:** 1 đơn vị là chiều cao của Linh, khoảng 1,6 m. Trong prompt ghi bằng mét để công cụ
  dễ hiểu.
- **Hình đảo:**
  - Mặt trên là đĩa tròn đường kính 26 đơn vị (khoảng 42 m), hơi gợn sóng.
  - Đồi thông ở tây bắc cao khoảng 4 m; gò nhỏ ở đông bắc cao khoảng 2 m.
  - Mặt dưới là vòm đá úp ngược sâu khoảng 19 m, đầy rễ cây và tinh thể.
  - Đá nhỏ trôi lơ lửng bên dưới; xung quanh là biển mây.
- **Hướng:** phía trên bản đồ là bắc. Cửa nhà nhìn về nam. Góc máy chuẩn cho ảnh toàn cảnh nhìn từ
  nam-đông nam, cao khoảng 35°.

| Vật | Vị trí | Kích thước |
|---|---|---|
| Căn nhà | giữa lệch bắc, cửa quay nam | Gian chính 11 × 8 m, tường tới mái hiên 4,6 m, nóc 8 m |
| Tháp tròn | góc sau bên phải (đông bắc) | Đường kính 5 m, cao 10 m, mái nón tới 13 m |
| Cối nước | tường phía tây | Cao gần bằng mái hiên |
| Suối | nguồn trên đồi tây bắc, qua tường tây, qua cầu ở tây nam nhà, đổ vào hồ phía nam | Rộng 0,5–1 m |
| Hồ | phía nam nhà | Khoảng 13 × 6 m |
| Thác | lối ra hướng nam-đông nam, đổ khỏi mép đảo | |
| Vườn bí | phía đông | 6 × 5 m, rào quanh |
| Thớt chẻ củi, đống củi | đông bắc vườn | |
| Dây phơi | xa hơn về đông bắc | |
| Chuồng gà | đông nam, giữa vườn và hồ | |
| Bến câu | bờ đông của hồ, chìa vào hồ | |
| Cối xay gió | đồng cỏ đông nam, trên hồ, gần mép đảo | Cao khoảng 5,5 m, cánh dài khoảng 3 m |
| Vòng đá | phía tây | 7 đá |
| Ghế ngắm hoàng hôn | tây tây nam, sát mép đảo | |
| Đồng picnic | tây nam | |
| Cây phong già có xích đu | nam tây nam | Cao khoảng 10 m |
| Cây sồi lớn | sau nhà, phía bắc | Cao khoảng 14 m |
| Lùm cây và vòng nấm | xa về phía bắc | |
| Thông | trên đồi tây bắc và phía đông bắc | |
| Đài ngắm sao | sườn đồi tây bắc | |
| Đèn tinh thể | dọc các lối đi | 14 cột sắt |
| Đảo xa | xa 70–100 m | 5 đảo nhỏ mờ trong sương |

---

### Các khối dùng chung (đã chèn sẵn trong từng prompt, chỉ để đọc)

**WORLD:** mô tả toàn đảo, dùng cho ảnh toàn cảnh.
```
WORLD: one small round floating island about 42 metres across, a flat gently rolling grassy top on an upside-down dome of rock about 19 metres deep, hanging above a soft sea of clouds; north is at the back. A pine-covered hill about 4 metres high in the north-west corner and a low rise in the north-east. In the centre, slightly north, a half-timbered cottage 11 by 8 metres, eaves 4.6 metres, ridge 8 metres, front door facing south toward the camera, a round stone tower 5 metres wide at its back-right (north-east) corner, a wooden waterwheel on the west wall. A stream springs on the north-west hill, runs past the west wall turning the wheel, passes under a footbridge south-west of the house and widens into a 13-by-6-metre pond south of the house, then leaves south-south-east and falls off the rim as a thin waterfall. East of the house: a fenced vegetable garden 6 by 5 metres; north-east of it a chopping block, a woodpile and a laundry line; south-east between garden and pond a chicken coop; a fishing pier reaching into the pond from its east shore; a stone windmill 5.5 metres tall on the south-east meadow near the rim. West: a ring of seven standing stones, a sunset bench at the west rim, a picnic meadow to the south-west, an old maple tree 10 metres tall with a swing south-south-west of the house. North behind the house: a big old oak 14 metres tall, a small grove with a fairy ring of mushrooms, pines. A stargazing spot on the north-west hillside. Cobblestone paths link everything, with 14 dark iron lamp posts holding caged crystals. Five small hazy islands float far away. The witch is about 1.6 metres tall for scale (not shown).
```

**STYLE:** phong cách và bảng màu theo art bible.
```
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), cream lime plaster (#e4d8bf), warm grey hand-stacked stone (#8f8880), mossy brown shingles (#5a3a2a with moss #5f6c34), slate blue-grey tower roof (#3d4250), honey-amber lantern and window glow (#ffb066), gentle everyday magic as soft violet and teal crystal light (#c9a8ff, #a8fff0), recurring motifs of crescent moons, black cats and paper cranes, slightly chubby storybook proportions, watercolour-soft teal sky (#478a90 to #9cc2b6), autumn meadow greens (#566f2c to #8d8439) with orange and gold leaves, high detail, clean readable silhouettes
```

**AVOID:** những thứ cấm.
```
AVOID: sci-fi, neon, hexagon grids, glossy plastic, shiny clay, horror, dead or scary ruins, gore, text, letters, numbers, watermark, logo, signature, UI, people, characters from any existing franchise, photorealistic humans, oversized mushrooms, castle, modern objects
```

---

## 00 — Toàn cảnh

### 00a · Ngày 1: trang trại cũ ngủ quên
**Tên tệp:** `00a_island_day01.png`
```
Overview of the whole floating island at the start of the story, early morning sun, camera from the south-south-east about 35 degrees above, the entire island and its rocky underside in frame with clouds below.
WORLD: one small round floating island about 42 metres across, a flat gently rolling grassy top on an upside-down dome of rock about 19 metres deep, hanging above a soft sea of clouds; north is at the back. A pine-covered hill about 4 metres high in the north-west corner and a low rise in the north-east. In the centre, slightly north, a half-timbered cottage 11 by 8 metres, eaves 4.6 metres, ridge 8 metres, front door facing south toward the camera, a round stone tower 5 metres wide at its back-right (north-east) corner, a wooden waterwheel on the west wall. A stream springs on the north-west hill, runs past the west wall turning the wheel, passes under a footbridge south-west of the house and widens into a 13-by-6-metre pond south of the house, then leaves south-south-east and falls off the rim as a thin waterfall. East of the house: a fenced vegetable garden 6 by 5 metres; north-east of it a chopping block, a woodpile and a laundry line; south-east between garden and pond a chicken coop; a fishing pier reaching into the pond from its east shore; a stone windmill 5.5 metres tall on the south-east meadow near the rim. West: a ring of seven standing stones, a sunset bench at the west rim, a picnic meadow to the south-west, an old maple tree 10 metres tall with a swing south-south-west of the house. North behind the house: a big old oak 14 metres tall, a small grove with a fairy ring of mushrooms, pines. A stargazing spot on the north-west hillside. Cobblestone paths link everything, with 14 dark iron lamp posts holding caged crystals. Five small hazy islands float far away. The witch is about 1.6 metres tall for scale (not shown).
STATE ON DAY ONE (override the description above where they differ): the homestead has been empty for years and is sleepy and overgrown but still warm and sunlit. Cottage plaster flaking in patches, several shingles missing with holes patched by planks, the front-left window boarded with two crossed planks, faded grey door, cracked chimney with one thin wisp of smoke, no porch roof (only two flat stone steps and a stool), the tower only one storey (about 5 metres) with a wooden frame and tied canvas tarp instead of a roof. Waterwheel standing still with dry leaves stuck in it, the stream thin, only a trickle over the rim. No cobblestone paths: faint dirt trails in knee-high grass. Lamp posts wrapped in ivy, only three glowing. Windmill with two of four sails broken and torn, still. One pumpkin bed with a leaning stake fence and weeds, scarecrow that is a stick with a torn hat. An upturned wooden crate as a coop with two hens. Three planks on two posts instead of a pier. A fallen mossy log instead of a footbridge. Only three of the seven standing stones upright. No swing, no tea table, no stargazing deck. Two cut tree stumps on the south-west meadow. Underside bare grey rock with a few small dull violet crystals. Distant islands grey with no lights. Plenty of wildflowers, moss and butterflies so it feels full of promise, not sad.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), cream lime plaster (#e4d8bf), warm grey hand-stacked stone (#8f8880), mossy brown shingles (#5a3a2a with moss #5f6c34), slate blue-grey tower roof (#3d4250), honey-amber lantern and window glow (#ffb066), gentle everyday magic as soft violet and teal crystal light (#c9a8ff, #a8fff0), recurring motifs of crescent moons, black cats and paper cranes, slightly chubby storybook proportions, watercolour-soft teal sky (#478a90 to #9cc2b6), autumn meadow greens (#566f2c to #8d8439) with orange and gold leaves, high detail, clean readable silhouettes
AVOID: sci-fi, neon, hexagon grids, glossy plastic, shiny clay, horror, dead or scary ruins, gore, text, letters, numbers, watermark, logo, signature, UI, people, characters from any existing franchise, photorealistic humans, oversized mushrooms, castle, modern objects
--ar 16:9
```

### 00b · Ngày 30: trang trại phù thủy trọn vẹn (ảnh chuẩn, tạo trước tiên)
**Tên tệp:** `00b_island_day30.png`
```
Overview of the whole floating island fully restored and thriving, golden late afternoon, camera from the south-south-east about 35 degrees above, the entire island and its glowing underside in frame with clouds below.
WORLD: one small round floating island about 42 metres across, a flat gently rolling grassy top on an upside-down dome of rock about 19 metres deep, hanging above a soft sea of clouds; north is at the back. A pine-covered hill about 4 metres high in the north-west corner and a low rise in the north-east. In the centre, slightly north, a half-timbered cottage 11 by 8 metres, eaves 4.6 metres, ridge 8 metres, front door facing south toward the camera, a round stone tower 5 metres wide at its back-right (north-east) corner, a wooden waterwheel on the west wall. A stream springs on the north-west hill, runs past the west wall turning the wheel, passes under a footbridge south-west of the house and widens into a 13-by-6-metre pond south of the house, then leaves south-south-east and falls off the rim as a thin waterfall. East of the house: a fenced vegetable garden 6 by 5 metres; north-east of it a chopping block, a woodpile and a laundry line; south-east between garden and pond a chicken coop; a fishing pier reaching into the pond from its east shore; a stone windmill 5.5 metres tall on the south-east meadow near the rim. West: a ring of seven standing stones, a sunset bench at the west rim, a picnic meadow to the south-west, an old maple tree 10 metres tall with a swing south-south-west of the house. North behind the house: a big old oak 14 metres tall, a small grove with a fairy ring of mushrooms, pines. A stargazing spot on the north-west hillside. Cobblestone paths link everything, with 14 dark iron lamp posts holding caged crystals. Five small hazy islands float far away. The witch is about 1.6 metres tall for scale (not shown).
STATE ON DAY THIRTY: clean cream plaster, mossy shingle roof dotted with tiny flowers, two dormer windows, a covered front porch 1.8 metres deep with turned posts, railing, a long bench and an amber lantern, a round moss-green front door with a brass ring and a small round stained-glass window, a string of small crystal lights along the porch eaves, triangular cloth bunting; the tower two storeys (10 metres) with arched windows, a wooden balcony around the upper storey and a slightly bent slate cone roof with a brass crescent-moon finial (13 metres total); a small glass-roofed herb lean-to on the east side; stone chimney with a copper cap and a small cat-shaped weathervane. The waterwheel turning with a lantern on its axle and a wooden flume carrying water to the garden; a second smaller wheel downstream; stone-lined stream banks with round paper lanterns; water lilies; a long pier with a small tiled boathouse and a rowing boat; a red-painted roofed footbridge with lanterns. Three pumpkin beds behind a woven willow fence with a flower arch at the gate; a moon garden of white moonflowers and bluebells beside it. A woodshed with a plank roof and wheelbarrow; a large coop with a ramp, a fenced hen yard and a weathervane; laundry on the line. The windmill turning with pennants and a flower garland. Cobblestone paths edged with flowers and small glowing mushrooms, all 14 lamps glowing with hanging flower baskets. All seven standing stones upright with softly glowing runes; a plank stargazing deck with a brass telescope and a star-map awning; the maple with a rope swing; a small tea table on the meadow; young trees where the stumps were. A small cloud-sheep grazing, a baby dragon asleep along the roof ridge, paper cranes in the sky. The underside blooming with large violet and teal crystal clusters, glowing roots and two thin waterfalls; the distant islands dotted with warm lit windows.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), cream lime plaster (#e4d8bf), warm grey hand-stacked stone (#8f8880), mossy brown shingles (#5a3a2a with moss #5f6c34), slate blue-grey tower roof (#3d4250), honey-amber lantern and window glow (#ffb066), gentle everyday magic as soft violet and teal crystal light (#c9a8ff, #a8fff0), recurring motifs of crescent moons, black cats and paper cranes, slightly chubby storybook proportions, watercolour-soft teal sky (#478a90 to #9cc2b6), autumn meadow greens (#566f2c to #8d8439) with orange and gold leaves, high detail, clean readable silhouettes
AVOID: sci-fi, neon, hexagon grids, glossy plastic, shiny clay, horror, dead or scary ruins, gore, text, letters, numbers, watermark, logo, signature, UI, people, characters from any existing franchise, photorealistic humans, oversized mushrooms, castle, modern objects
--ar 16:9
```

### 00c · Bản đồ nhìn thẳng từ trên xuống (giúp worker đặt vật đúng chỗ)
**Tên tệp:** `00c_island_topdown_map.png`
```
A top-down orthographic illustrated map of the same floating island, north at the top, like a hand-painted game board, soft shadows, no perspective. A circle about 42 metres across. Show in their places: the cottage 11 by 8 metres just north of centre with its door facing south (bottom) and the round tower 5 metres wide at its north-east corner; the waterwheel on its west wall; the stream from a spring on the pine hill in the north-west corner, along the west wall, under a footbridge, into a 13-by-6-metre pond south of the cottage and out to a waterfall at the south-south-east rim; the fenced 6-by-5-metre garden to the east; chopping block, woodpile and laundry line north-east of the garden; chicken coop south-east between garden and pond; the pier from the east shore of the pond; the windmill on the south-east edge; the ring of seven stones to the west; sunset bench at the west rim; picnic meadow south-west; the old maple with swing south-south-west; the big oak, grove and fairy ring to the north; stargazing deck on the north-west hillside; cobblestone paths connecting all places with 14 lamp posts as small dots. Fully restored state.
STYLE: hand-crafted tabletop miniature diorama painted as a board-game map, matte materials, weathered wood (#a0704c), cream plaster (#e4d8bf), warm grey stone (#8f8880), mossy shingles (#5a3a2a, #5f6c34), slate tower roof (#3d4250), deep teal-green water (#0d332e), autumn meadow greens (#566f2c to #8d8439), clean readable shapes
AVOID: text, letters, numbers, labels, compass rose with letters, watermark, logo, signature, UI, people, perspective, sci-fi, neon, glossy plastic
--ar 1:1
```

---

## 01 — Căn nhà, bên ngoài (6 bậc)

### 01a · Bậc 0 → 2
**Tên tệp:** `01a_house_exterior_tier0-2.png`
```
A 3-panel horizontal progression sheet of the same witch cottage on a floating island, identical camera angle and framing in every panel: front three-quarter view from the south-south-east, slightly above, the whole cottage plus 3 metres of yard in frame, thin white gutters between panels.
THE COTTAGE (all panels): a one-and-a-half-storey half-timbered cottage 11 metres wide and 8 metres deep, dark oak posts and braces with cream lime plaster between, stone plinth 0.6 metres high, eaves at 4.6 metres, a steep shingle roof with the ridge at 8 metres running east-west, a stone chimney on the west gable, a wooden waterwheel about as tall as the eaves on the west wall beside a small stream, a front door in the middle of the south wall with two windows either side, a round stone tower 5 metres wide attached at the back-right corner. A 1.6-metre witch would reach one third of the wall height.
Panel 1 (tier 0, old and sleepy): plaster flaking in patches showing wattle underneath, about a fifth of the shingles missing with holes patched by mismatched planks, the front-left window boarded with two crossed weathered planks, a faded grey door with a rusty latch, the chimney cracked with a thin wisp of smoke, no porch roof (only two flat stone steps and a wooden stool), the tower only one storey (5 metres) topped with a rough wooden frame and a tied canvas tarp, knee-high grass and wildflowers against the walls, waterwheel still.
Panel 2 (tier 1, first repairs): the holes reshingled with new lighter honey-coloured shingles mixed among the old mossy ones, planks removed and the window open with simple cream curtains, a clay pot of red geraniums on the step, a hand-carved wooden sign shaped like a waterwheel hanging crooked by the door (no letters), grass trimmed in front of the door.
Panel 3 (tier 2, porch and dormers): a covered front porch 1.8 metres deep across the middle of the front, four turned wooden posts, a low railing, a long bench, an amber lantern hanging from the beam; fresh clean cream plaster everywhere; two small shingled dormer windows on the front roof; the chimney rebuilt in neat stone with a copper cap and a thick curl of smoke.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), cream lime plaster (#e4d8bf), warm grey hand-stacked stone (#8f8880), mossy brown shingles (#5a3a2a with moss #5f6c34), slate blue-grey tower roof (#3d4250), honey-amber lantern and window glow (#ffb066), gentle everyday magic as soft violet and teal crystal light (#c9a8ff, #a8fff0), recurring motifs of crescent moons, black cats and paper cranes, slightly chubby storybook proportions, watercolour-soft teal sky (#478a90 to #9cc2b6), autumn meadow greens (#566f2c to #8d8439) with orange and gold leaves, high detail, clean readable silhouettes
AVOID: sci-fi, neon, hexagon grids, glossy plastic, shiny clay, horror, dead or scary ruins, gore, text, letters, numbers, watermark, logo, signature, UI, people, characters from any existing franchise, photorealistic humans, oversized mushrooms, castle, modern objects
--ar 21:9
```

### 01b · Bậc 3 → 5
**Tên tệp:** `01b_house_exterior_tier3-5.png`
```
A 3-panel horizontal progression sheet of the same witch cottage on a floating island, identical camera angle in every panel: front three-quarter view from the south-south-east, slightly above, the whole cottage, tower and 3 metres of yard in frame, thin white gutters between panels.
THE COTTAGE (all panels): half-timbered, 11 by 8 metres, dark oak frame with clean cream plaster, eaves 4.6 metres, mossy shingle roof with ridge at 8 metres, two front dormers, a covered front porch 1.8 metres deep with turned posts, railing, bench and lantern, stone chimney with a copper cap on the west gable, a turning waterwheel on the west wall, a round stone tower 5 metres wide at the back-right corner.
Panel 1 (tier 3, the tower grows): the tower rebuilt to two storeys, 10 metres of warm grey coursed stone with three small arched windows glowing amber, topped by a slightly bent, witch-hat-like slate-blue cone roof 3 metres tall with a small brass crescent-moon finial, a little wooden owl perch under the cone eaves.
Panel 2 (tier 4, herb lean-to and balcony): a lean-to 3 by 2.5 metres against the east wall with a timber frame and a sloping glass roof, full of hanging herb bundles, potted plants and a small workbench; a wooden balcony with a simple railing around the upper storey of the tower; flower boxes under every window with orange and purple autumn flowers.
Panel 3 (tier 5, the complete witch house): the front door replaced by a round-topped moss-green door with a brass ring and a small round stained-glass window above it showing a moon; a string of small crystal lights along the porch eaves; triangular cloth bunting in rust, mustard and sage; a small cat-shaped weathervane on the chimney; tiny flowers growing in the moss on the roof; evening light with all windows glowing warm amber.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), cream lime plaster (#e4d8bf), warm grey hand-stacked stone (#8f8880), mossy brown shingles (#5a3a2a with moss #5f6c34), slate blue-grey tower roof (#3d4250), honey-amber lantern and window glow (#ffb066), gentle everyday magic as soft violet and teal crystal light (#c9a8ff, #a8fff0), recurring motifs of crescent moons, black cats and paper cranes, slightly chubby storybook proportions, watercolour-soft teal sky (#478a90 to #9cc2b6), autumn meadow greens (#566f2c to #8d8439) with orange and gold leaves, high detail, clean readable silhouettes
AVOID: sci-fi, neon, hexagon grids, glossy plastic, shiny clay, horror, dead or scary ruins, gore, text, letters, numbers, watermark, logo, signature, UI, people, characters from any existing franchise, photorealistic humans, oversized mushrooms, castle, modern objects
--ar 21:9
```

### 01c · Các chi tiết của nhà (để worker dựng đúng hình)
**Tên tệp:** `01c_house_details.png`
```
A concept detail sheet for parts of one miniature witch cottage, neutral light grey background, eight isolated studies in a 4-by-2 grid, each at three-quarter view with a small 1.6-metre human silhouette outline for scale: 1) a 1-by-1.2-metre window boarded with two crossed weathered planks and rusty nails; 2) a roof patch of three mismatched planks over missing shingles; 3) the top of a 5-metre-wide round stone tower covered by a rough wooden frame and a tied canvas tarp; 4) a porch corner with a turned post, low railing, bench end and a hanging amber lantern; 5) a round-topped moss-green door 1 metre wide and 2.1 metres tall with a brass ring and a small round stained-glass moon window above; 6) a stone chimney top with a copper cap and a small cat-shaped weathervane; 7) a shingled dormer window; 8) a glass-roofed herb lean-to corner with hanging herb bundles.
STYLE: hand-crafted tabletop miniature, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), cream lime plaster (#e4d8bf), warm grey hand-stacked stone (#8f8880), mossy brown shingles (#5a3a2a with moss #5f6c34), slate blue-grey (#3d4250), honey-amber lantern glow (#ffb066), slightly chubby storybook proportions, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, horror, text, letters, numbers, watermark, logo, signature, UI, people, castle, modern objects
--ar 2:1
```

---

## 02 — Căn nhà, bên trong (5 bậc)

### 02a · Bậc 0 → 4
**Tên tệp:** `02a_house_interior_tier0-4.png`
```
A 5-panel horizontal progression sheet of the same cottage interior seen from above at 45 degrees with the roof lifted off like a dollhouse cutaway, identical camera angle in every panel, thin white gutters.
THE ROOM (all panels): one main hall 11 by 8 metres with a wide plank floor and exposed tie beams, cream plaster walls with dark oak posts, the front door in the middle of the south (bottom) wall, a big fieldstone hearth with an oak mantel on the west (left) wall, a bed under the west window, a kitchen corner by the hearth, a dining table in the middle, a writing desk under the front-right window, and at the back-right corner an opening into the round stone tower room 5 metres wide with flagstone floor.
Panel 1 (tier 0, just moved in): almost empty; a straw mattress on the floor with one folded blanket; one wooden chair; a plain bare table; a single iron pot hanging in the hearth with a small fire; empty dusty shelves; a closed travel trunk and two bundles; a round wicker cat basket by the hearth; the tower room empty except for a broom.
Panel 2 (tier 1, settling in): a wooden bed with turned posts, a patchwork quilt and pillows; in the kitchen corner a rail of copper pots, a water barrel, a scrubbed worktop and a basket of herbs; a checked tablecloth, two candles and a teapot on the table.
Panel 3 (tier 2, a working witch): against the north wall a cabinet with four open shelves of small glowing potion bottles in violet, teal and amber; an ingredients chest with a basket of mushrooms; bundles of herbs drying upside down from the tie beams.
Panel 4 (tier 3, the brewing room): in the tower room a big copper cauldron over a ring of fire stones inside a chalk circle on the flagstones, a work table with mortar, scales and jars, a curved bookcase following the tower wall, two brooms leaning, a lectern with an open book.
Panel 5 (tier 4, a full home): a reading nook with an armchair, a round braided rug, a pedestal table with a crystal ball and a knitting basket; the writing desk with letters, a wax seal, an ink pot with quill and a small brass armillary sphere; a tall bookshelf full of books; a second spindle-back chair at the dining table for a guest; a dried flower wreath by the door.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, warm soft interior light, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), cream lime plaster (#e4d8bf), warm grey stone (#8f8880), copper, linen and wool, honey-amber hearth and candle glow (#ffb066), gentle everyday magic as soft violet and teal glow (#c9a8ff, #a8fff0), recurring motifs of crescent moons and black cats, slightly chubby storybook proportions, high detail, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, horror, text, letters, numbers, watermark, logo, signature, UI, people, characters from any existing franchise, modern objects, electric lights
--ar 21:9
```

---

## 03 — Cối nước, suối và thác (5 bậc)

### 03a · Bậc 0 → 4
**Tên tệp:** `03a_waterwheel_stream_tier0-4.png`
```
A 5-panel horizontal progression sheet, identical camera angle in every panel: three-quarter view from the south-west of the west wall of a half-timbered witch cottage on a floating island, with an overshot wooden waterwheel about 4 metres across mounted on the wall, the stream that feeds it coming down from a pine hill behind, flowing south past a small footbridge toward a pond and the island rim; a 1.6-metre human silhouette by the wall for scale.
Panel 1 (tier 0): the wheel standing still, dry orange leaves and twigs jammed between its paddles, green slime on the lower paddles, the stream thin and shallow, about 40 centimetres wide, with few ripples.
Panel 2 (tier 1, the wheel turns again): the wheel turning, bright drops splashing from every paddle and catching the light, the stream full and lively, about 1 metre wide, with white ripples and small foam.
Panel 3 (tier 2): a wooden flume on little X-shaped trestles about 1 metre high leading from the top of the wheel eastward across the yard toward a vegetable garden, ending in a small spout dripping into a bed.
Panel 4 (tier 3): the stream banks lined with rounded warm grey stones, round cream paper lanterns on short bamboo poles every 3 metres along the stream glowing softly, flat green lily pads with a few white water lilies where the stream enters the pond.
Panel 5 (tier 4): a second smaller waterwheel about 2 metres across downstream near the pond, both wheels with a small amber lantern hanging at the axle, and in the far background two slender waterfalls falling from beneath the island into the clouds.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), cream lime plaster (#e4d8bf), warm grey hand-stacked stone (#8f8880), mossy brown shingles (#5a3a2a with moss #5f6c34), deep teal-green water (#041314 to #0d332e) with bright highlights, honey-amber lantern glow (#ffb066), gentle everyday magic as soft violet and teal crystal light (#c9a8ff, #a8fff0), slightly chubby storybook proportions, autumn meadow greens (#566f2c to #8d8439), high detail, clean readable silhouettes
AVOID: sci-fi, neon, hexagon grids, glossy plastic, shiny clay, horror, dead or scary ruins, gore, text, letters, numbers, watermark, logo, signature, UI, people, characters from any existing franchise, modern objects, metal pipes
--ar 21:9
```

---

## 04 — Vườn bí và vườn trăng (5 bậc)

### 04a · Bậc 0 → 4
**Tên tệp:** `04a_garden_tier0-4.png`
```
A 5-panel horizontal progression sheet, identical camera angle in every panel: three-quarter view from the south-west of a vegetable garden 6 metres by 5 metres on the east meadow of a floating island, the cottage wall just visible at the left edge and the island rim and clouds at the right edge; next to the garden on the south side a small moon garden plot 3 metres across; a 1.6-metre human silhouette for scale.
Panel 1 (tier 0): one 1-metre-wide pumpkin bed with three small pumpkins, a stake fence leaning with several stakes missing, dandelions and weeds, a scarecrow that is only a crossed stick with a torn straw hat, in the moon garden just two clumps of pale moonflowers.
Panel 2 (tier 1): two neat raised beds edged with planks, the stake fence straightened and complete with a little gate, the scarecrow wearing a patched blue shirt.
Panel 3 (tier 2, magic fertiliser): a third bed of dark rich soil with tiny floating golden-green sparkles hovering over it, pumpkins noticeably bigger and deep orange, leafy vines spilling over the edges.
Panel 4 (tier 3): the stake fence replaced by a woven willow fence about 0.8 metres high; the moon garden full of white moonflowers and blue bellflowers; three small grumpy root creatures with leafy tops planted in the soil; two small copper watering cans floating in the air sprinkling the beds.
Panel 5 (tier 4): a wooden flower arch 2.4 metres tall over the garden gate covered in climbing roses and ivy, the scarecrow wearing a knitted scarf with a small bird on its hat, a big friendly flytrap plant in a clay pot beside the gate.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), cream lime plaster (#e4d8bf), warm grey hand-stacked stone (#8f8880), rich dark soil, warm orange pumpkins, gentle everyday magic as soft violet and teal crystal light (#c9a8ff, #a8fff0), slightly chubby storybook proportions, autumn meadow greens (#566f2c to #8d8439) with orange and gold leaves, high detail, clean readable silhouettes
AVOID: sci-fi, neon, hexagon grids, glossy plastic, shiny clay, horror, dead or scary ruins, gore, text, letters, numbers, watermark, logo, signature, UI, people, characters from any existing franchise, oversized mushrooms, modern objects
--ar 21:9
```

---

## 05 — Kho củi và chuồng gà (mỗi thứ 4 bậc)

### 05a · Kho củi, bậc 0 → 3
**Tên tệp:** `05a_woodshed_tier0-3.png`
```
A 4-panel horizontal progression sheet, identical camera angle in every panel: three-quarter view from the south of a woodcutting corner on the east meadow of a floating island, north-east of a vegetable garden, the island rim and clouds behind; a 1.6-metre human silhouette for scale.
Panel 1 (tier 0): one old tree stump 0.5 metres tall used as a chopping block, five loose logs lying in the grass.
Panel 2 (tier 1): an axe stuck in the chopping block, a neat woodpile 2 metres long and 1 metre high of split logs with the cut ends facing the camera.
Panel 3 (tier 2): two stacked log racks side by side under a simple lean-to roof of overlapping planks on four posts, 2.2 metres high at the front.
Panel 4 (tier 3): the woodshed with green moss on its roof, a wooden wheelbarrow full of logs in front, an axe hanging on the shed post glowing with faint violet runes, a stack of kindling in a basket.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), pale split wood ends, mossy brown shingles (#5a3a2a with moss #5f6c34), soft violet rune glow (#c9a8ff), slightly chubby storybook proportions, autumn meadow greens (#566f2c to #8d8439) with orange and gold leaves, high detail, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, shiny clay, horror, gore, text, letters, numbers, watermark, logo, signature, UI, people, modern objects, chainsaw
--ar 21:9
```

### 05b · Chuồng gà, bậc 0 → 3
**Tên tệp:** `05b_coop_tier0-3.png`
```
A 4-panel horizontal progression sheet, identical camera angle in every panel: three-quarter view from the south-west of a chicken corner on the south-east meadow of a floating island, between a vegetable garden (right) and a pond (left edge); a 1.6-metre human silhouette for scale. The hens are small round fluffy hens about 30 centimetres tall, cream and russet, with tail feathers that glow softly like embers.
Panel 1 (tier 0): an upturned wooden crate 1 metre wide with a hole cut as a door, two hens pecking in the grass.
Panel 2 (tier 1): a small wooden coop 1.5 by 1.2 metres on short legs with a little shingle roof and a hinged door, four hens.
Panel 3 (tier 2): the coop enlarged with a second wing to 2.5 metres long, golden straw nests spilling out of the door, a small ramp with cleats up to the door, six hens, a straw-lined nest box beside the coop holding three softly glowing ember-orange eggs.
Panel 4 (tier 3): a low woven wattle fence around a hen yard 4 by 3 metres, a stone water trough, a feed sack, a little rooster-shaped weathervane on the coop roof.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), mossy brown shingles (#5a3a2a with moss #5f6c34), warm golden straw, ember glow (#ffb066), slightly chubby storybook proportions, autumn meadow greens (#566f2c to #8d8439), high detail, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, shiny clay, horror, gore, text, letters, numbers, watermark, logo, signature, UI, people, modern objects, chicken wire mesh
--ar 21:9
```

---

## 06 — Bến câu, hồ và cầu

### 06a · Bến câu và hồ, bậc 0 → 4
**Tên tệp:** `06a_dock_pond_tier0-4.png`
```
A 5-panel horizontal progression sheet, identical camera angle in every panel: three-quarter view from the south-east of a pond 13 by 6 metres south of a witch cottage on a floating island, with a pier reaching into the pond from its east shore; the cottage porch visible in the background; a 1.6-metre human silhouette for scale. Spirit koi glow faintly teal under the dark water.
Panel 1 (tier 0): three planks laid on two stubby posts at the water's edge, 1.5 metres long, two koi.
Panel 2 (tier 1): a short plank pier 3 metres long on posts, a wicker fish basket on it, four koi.
Panel 3 (tier 2): the pier extended by one more section to 4.5 metres, an amber lantern on a post at the end, a small wooden rack holding a slender silver fishing rod.
Panel 4 (tier 3): six koi including one golden koi, a little three-legged fishing stool on the pier, a mossy stone frog sitting on a post in the water.
Panel 5 (tier 4): a small boathouse 3 by 2.5 metres beside the pier with a tiled roof and open water door, a wooden rowing boat tied with rope, eight koi.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), mossy brown shingles (#5a3a2a with moss #5f6c34), deep teal-green pond water (#041314 to #0d332e), koi with a soft teal spirit glow (#a8fff0), honey-amber lantern glow (#ffb066), slightly chubby storybook proportions, autumn meadow greens (#566f2c to #8d8439), high detail, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, shiny clay, horror, gore, text, letters, numbers, watermark, logo, signature, UI, people, modern objects, motorboat
--ar 21:9
```

### 06b · Cầu qua suối, bậc 0 → 3
**Tên tệp:** `06b_bridge_tier0-3.png`
```
A 4-panel horizontal progression sheet, identical camera angle in every panel: three-quarter view from the south of a crossing over a stream 1 metre wide, just south-west of a witch cottage on a floating island, the waterwheel visible on the cottage wall behind; a 1.6-metre human silhouette for scale.
Panel 1 (tier 0): a fallen mossy tree trunk lying across the stream, ferns at both ends.
Panel 2 (tier 1): a simple plank footbridge 2.5 metres long and 0.9 metres wide.
Panel 3 (tier 2): the plank bridge with wooden handrails painted brick red, slightly arched.
Panel 4 (tier 3): the bridge with a small shingle roof on four posts, two amber lanterns hanging under the roof and flowering vines climbing the posts.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), muted brick red paint, mossy brown shingles (#5a3a2a with moss #5f6c34), clear stream water over pebbles, honey-amber lantern glow (#ffb066), slightly chubby storybook proportions, autumn meadow greens (#566f2c to #8d8439), high detail, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, shiny clay, horror, gore, text, letters, numbers, watermark, logo, signature, UI, people, modern objects, stone arch bridge
--ar 21:9
```

---

## 07 — Lối đi, đèn tinh thể và cối xay gió

### 07a · Lối đi và đèn, bậc 0 → 4
**Tên tệp:** `07a_paths_lamps_tier0-4.png`
```
A 5-panel horizontal progression sheet, identical camera angle in every panel: three-quarter view from the south at dusk, looking along the path from a witch cottage's front porch south-east across the meadow toward a chicken coop and pond, with dark iron lamp posts 2 metres tall each holding a small caged crystal; a 1.6-metre human silhouette for scale.
Panel 1 (tier 0): a faint worn dirt trail through knee-high grass, the lamp posts wrapped in ivy with dull dark crystals, only one lamp glowing weakly.
Panel 2 (tier 1): flat stepping stones near the porch, grass cleared one metre either side, two lamps glowing soft violet.
Panel 3 (tier 2): a cobblestone path 1.2 metres wide with a stone edge, all visible lamps glowing soft violet and teal.
Panel 4 (tier 3): the cobble path branching toward a windmill and a ring of standing stones in the distance, more lamps along each branch.
Panel 5 (tier 4): the path edged with small flowers and little glowing mushrooms, each lamp post with a hanging flower basket.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, soft dusk light, matte materials only: warm grey cobbles (#8f8880), dark iron, weathered wood (#a0704c), crystal light soft violet and teal (#c9a8ff, #a8fff0), honey-amber cottage windows (#ffb066), dusk sky (#4b5582 to #f5a066), slightly chubby storybook proportions, autumn meadow greens (#566f2c to #8d8439), high detail, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, shiny clay, horror, gore, text, letters, numbers, watermark, logo, signature, UI, people, modern objects, electric street lights
--ar 21:9
```

### 07b · Cối xay gió, bậc 0 → 3
**Tên tệp:** `07b_windmill_tier0-3.png`
```
A 4-panel horizontal progression sheet, identical camera angle in every panel: three-quarter view from the west of a small round stone windmill 5.5 metres tall on the south-east meadow of a floating island, above a pond and close to the rim with clouds below; a tapering tower of pale warm stone courses 1.2 metres wide at the base, a conical wooden cap, a small door and one round window; four lattice sails 3 metres long with cream cloth; a 1.6-metre human silhouette for scale.
Panel 1 (tier 0): two of the four sails snapped and hanging, the sail cloth torn into strips, the windmill still, grass growing against the door.
Panel 2 (tier 1): the broken sails replaced with new pale wood and patched cloth in mismatched colours, turning slowly.
Panel 3 (tier 2): turning steadily, two flour sacks and a small cart by the door, the round window glowing warm.
Panel 4 (tier 3): colourful triangular pennants on the cap, a garland of flowers spiralling around the tower, small sparrows perched on the sail lattice.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: pale warm stone (#c8bca6, #b5a890), weathered wood (#6b4a30, #7a5636), cream sail cloth (#efe6d2), honey-amber window glow (#ffb066), slightly chubby storybook proportions, autumn meadow greens (#566f2c to #8d8439), high detail, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, shiny clay, horror, gore, text, letters, numbers, watermark, logo, signature, UI, people, modern objects, wind turbine
--ar 21:9
```

---

## 08 — Thiên nhiên

### 08a · Đồng cỏ và cây, bậc 0 → 4
**Tên tệp:** `08a_meadow_trees_tier0-4.png`
```
A 5-panel horizontal progression sheet, identical camera angle in every panel: three-quarter view from the south of the south-west meadow of a floating island, an old maple tree 10 metres tall with a wide crown of orange leaves in the middle, the cottage corner at the right edge, the island rim and clouds on the left; a 1.6-metre human silhouette for scale.
Panel 1 (tier 0): shaggy knee-high grass, only a few wildflowers, two cut tree stumps 0.6 metres wide on the meadow.
Panel 2 (tier 1): grass trimmed near the cottage, more wildflowers, a small sapling 1 metre tall beside the porch, tied to a stake with a red ribbon.
Panel 3 (tier 2): young saplings about 1.5 metres tall growing from beside the two old stumps, a rope swing with a plank seat on a low branch of the maple.
Panel 4 (tier 3): a little round wooden tea table with two stools on the high point of the meadow, twice as many wildflowers, small mushrooms glowing softly teal in the grass shade.
Panel 5 (tier 4): the saplings grown into young trees about 4 metres tall, a plaid picnic blanket with a wicker basket and teapot on the grass.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered wood (#a0704c), tree bark (#54392a), autumn meadow greens (#566f2c to #8d8439), orange and gold maple leaves, soft teal mushroom glow (#a8fff0), slightly chubby storybook proportions, high detail, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, shiny clay, horror, gore, text, letters, numbers, watermark, logo, signature, UI, people, oversized mushrooms, modern objects
--ar 21:9
```

### 08b · Vòng đá, vòng nấm và đài ngắm sao, bậc 0 → 3
**Tên tệp:** `08b_stones_fairyring_stardeck_tier0-3.png`
```
A 4-panel horizontal progression sheet, identical camera angle in every panel: three-quarter view at twilight of the west and north-west of a floating island: in front a ring of seven standing stones about 1.8 metres tall in a circle 5 metres across on the west meadow; behind it the pine-covered north-west hill about 4 metres high with a flat spot on its slope for a stargazing deck; a small fairy ring of pale mushrooms at the edge of the pines; a 1.6-metre human silhouette for scale.
Panel 1 (tier 0): only three stones standing, four lying fallen in the grass covered in moss, three pale mushrooms, the hill spot empty grass.
Panel 2 (tier 1): five stones standing with faint carved runes glowing very softly, a complete ring of eight pale mushrooms.
Panel 3 (tier 2): all seven stones upright with softly glowing violet runes, a small wooden plank deck 3 by 2 metres built on the hill slope.
Panel 4 (tier 3): the deck with a brass telescope on a wooden tripod, a bench, and a canvas awning painted with a star map, a few stars connected by faint light lines in the sky as a constellation.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, soft twilight, matte materials only: warm grey stone (#7d766e), moss (#5f6c34), weathered planed wood (#a0704c), brass, rune glow soft violet (#c9a8ff), twilight sky (#4b5582 to #f5a066), pines dark green, slightly chubby storybook proportions, high detail, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, shiny clay, horror, gore, text, letters, numbers, watermark, logo, signature, UI, people, oversized mushrooms, modern objects, observatory dome
--ar 21:9
```

---

## 09 — Sân trước cửa và dây phơi (3 bậc)

### 09a · Bậc 0 → 2
**Tên tệp:** `09a_yard_laundry_tier0-2.png`
```
A 3-panel horizontal progression sheet, identical camera angle in every panel: three-quarter view from the south-east of the front of a witch cottage on a floating island: the porch steps and front door on the left, and on the right in the north-east yard a laundry line 5 metres long between two wooden posts 2 metres tall; a 1.6-metre human silhouette for scale.
Panel 1 (tier 0): an empty sagging laundry line, a pair of muddy boots by the door, nothing else.
Panel 2 (tier 1): a patchwork quilt, a dress, socks and a tea towel hanging on the line with wooden pegs, a wicker laundry basket below, potted herbs (rosemary, thyme, basil) on the steps.
Panel 3 (tier 2): a teapot and cup beside the porch bench, a basket of garden cuttings, brass and glass wind chimes under the eaves, a tray with a honey jar, and a long string of about twenty small folded paper cranes in cream and pale colours hanging under the porch roof.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, cozy witch homestead, warm soft natural daylight from the south-west, matte materials only: weathered planed wood (#a0704c, dark beams #4d3221), cream lime plaster (#e4d8bf), linen and wool in muted rust, mustard and sage, honey-amber glow (#ffb066), slightly chubby storybook proportions, autumn meadow greens (#566f2c to #8d8439), high detail, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, shiny clay, horror, gore, text, letters, numbers, watermark, logo, signature, UI, people, modern objects, plastic pegs
--ar 21:9
```

---

## 10 — Gầm đảo và đảo xa (4 bậc)

### 10a · Bậc 0 → 3
**Tên tệp:** `10a_underside_far_isles_tier0-3.png`
```
A 4-panel horizontal progression sheet, identical camera angle in every panel: looking slightly upward from the side at the underside of a floating island 42 metres across, an upside-down dome of rock 19 metres deep with old roots hanging from the rim and a few small rocks floating below, above a sea of clouds at dusk; far in the background, 70 to 100 metres away, two small floating islands shaped like rock cones with grassy tops and a few trees.
Panel 1 (tier 0): bare brown-grey rock underside, a few small dull violet crystals poking out, a dark round heart stone at the very bottom wrapped in thin roots, the distant islands grey and hazy with no lights.
Panel 2 (tier 1): bigger crystal clusters about 1 metre long in violet and teal, thin glowing veins running down the rock to the heart stone, one tiny warm window lit on a distant island.
Panel 3 (tier 2): the heart stone glowing softly with a slow pulse, the old roots near the rim carrying glowing moss, several warm windows lit on the distant islands.
Panel 4 (tier 3): the underside blooming with large violet and teal crystal clusters up to 3 metres long, two thin waterfalls falling from beneath the pond area into the clouds, the distant islands dotted with many warm lit windows and a small lantern boat between them.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, soft dusk light, matte rock (#4a3a2e, #725845), roots (#4a3322), moss (#5f6c34), crystals violet (#c9a8ff, #7a3dff) and teal (#a8fff0, #1fc8b0) with gentle glow, cloud sea in pink and lavender, slightly chubby storybook proportions, high detail, clean readable silhouettes
AVOID: sci-fi, neon, hexagon grids, glossy plastic, shiny clay, horror, gore, text, letters, numbers, watermark, logo, signature, UI, people, modern objects, spaceship
--ar 21:9
```

---

## 11 — Phòng thủ

### 11a · Tháp, vòm và chiến lợi phẩm
**Tên tệp:** `11a_defence_towers_wards.png`
```
A concept sheet on a neutral dark blue-grey background with a 1.6-metre human silhouette for scale. Top row: three versions of a small magical defence pillar 2.5 metres tall for a cozy floating island: 1) a plain hand-stacked warm grey stone pillar with a small floating violet crystal above it; 2) the same pillar with a carved ring of softly glowing runes around its middle and a bigger crystal; 3) the same pillar 3 metres tall with a pointed aged copper cap, two rune rings and a large bright crystal. Middle row: three swatches of a soft transparent dome of moonlit runes and mist that covers a floating island, the runes in silver, then teal, then warm gold. Bottom row: a cluster of small paper-and-glass lanterns, each holding a captured swirl of pale mist, hanging under wooden eaves; and a wooden porch post with fourteen small carved notches glowing faintly.
STYLE: hand-crafted tabletop miniature, matte warm grey stone (#8f8880), aged copper, weathered wood (#a0704c), rune glow violet and teal (#c9a8ff, #a8fff0) and warm gold (#e9b872), gentle protective magic not combat technology, slightly chubby storybook proportions, clean readable silhouettes
AVOID: sci-fi, neon, laser beams, guns, cannons, glossy plastic, horror, text, letters, numbers, watermark, logo, signature, UI, people, modern objects
--ar 16:9
```

---

## 12 — Sinh vật dọn về

### 12a · Tờ chân dung các sinh vật
**Tên tệp:** `12a_creatures_arrivals.png`
```
A creature lineup sheet for a cozy floating island diorama, neutral light background, a 1.6-metre human silhouette at the left edge for scale, creatures in a row at their true sizes, matte handmade miniature style (felt, painted wood, soft fur): a small black cat 45 centimetres long with a crescent-moon charm on its collar; a round fluffy cream-and-russet hen 30 centimetres tall with ember-glowing tail feathers; a glowing teal spirit koi 50 centimetres long; a sparrow 15 centimetres made of soft wind swirls; a moon-blue morpho butterfly; a fire salamander 25 centimetres long curled like an ember; a small white cloud 1 metre wide with a sleepy sheep's face and little legs; a shy moss spirit 30 centimetres tall with a leaf on its head; a round grey-brown tower owl 35 centimetres tall; a pale luminous moon moth with long tail streamers; a sleepy baby dragon 1.5 metres long, mossy green with amber belly, curled up with a small puff of smoke.
STYLE: hand-crafted tabletop miniature, felt and painted-wood look, matte materials, soft warm light, slightly chubby storybook proportions, gentle magic glow violet and teal (#c9a8ff, #a8fff0), clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, horror, gore, text, letters, numbers, watermark, logo, signature, UI, people, characters from any existing franchise, designs resembling any known monster-collecting game
--ar 21:9
```

---

## 13 — Phụ kiện Linh và Mun

### 13a · Mũ phù thủy và vòng cổ của Mun
**Tên tệp:** `13a_hat_collar_accessories.png`
```
A small prop sheet on a neutral light background, matte handmade miniature style. Top row: three versions of the same old felt witch hat, brim 45 centimetres wide, crown 40 centimetres tall with a bent tip, dusty charcoal-brown: 1) faded with a sewn square patch and a sprig of lavender in the band; 2) the same with a new deep violet ribbon band; 3) the same with a softly glowing pale feather tucked into the ribbon. Bottom row: a small black leather cat collar shown three times with one, two and then four tiny brass charms: a crescent moon, a star, a leaf and a little key.
STYLE: hand-crafted tabletop miniature, felt, leather and brass, matte materials, soft warm light, slightly chubby storybook proportions, clean readable silhouettes
AVOID: sci-fi, neon, glossy plastic, horror, text, letters, numbers, watermark, logo, signature, UI, people, characters from any existing franchise
--ar 16:9
```

---

## 14 — Khoảnh khắc mở khóa

### 14a · Hiệu ứng vật mới hiện ra
**Tên tệp:** `14a_reveal_effect.png`
```
A 3-frame sequence in one image, identical camera angle: three-quarter view of the front of a cozy miniature witch cottage where a covered porch roof appears by gentle magic. Frame 1: soft golden-violet dust motes swirling in a spiral where the porch roof will be, a few dry leaves lifting from the old stone steps. Frame 2: the porch roof and posts growing up from half size to full size with a trail of sparkles, an old canvas scrap and dry leaves blowing away. Frame 3: the finished porch with bench and lantern, the last few sparkles fading, a small paper crane flying past.
STYLE: hand-crafted tabletop miniature diorama, tilt-shift photo look, warm soft natural daylight from the south-west, matte materials: weathered planed wood (#a0704c, dark beams #4d3221), cream lime plaster (#e4d8bf), mossy shingles (#5a3a2a with moss #5f6c34), gentle everyday magic with soft violet and gold sparkles (#c9a8ff, #e9b872), slightly chubby storybook proportions, clean readable silhouettes
AVOID: sci-fi, neon, explosions, heavy lens flare, glossy plastic, horror, text, letters, numbers, watermark, logo, signature, UI, people
--ar 21:9
```

---

## Thứ tự nên tạo và danh sách tệp

| Lượt | Tệp | Dùng cho mốc |
|---|---|---|
| 1 | `00b_island_day30.png` (ảnh chuẩn), `00a_island_day01.png`, `00c_island_topdown_map.png` | Toàn bộ |
| 2 | `01a_house_exterior_tier0-2.png`, `01b_house_exterior_tier3-5.png`, `01c_house_details.png`, `02a_house_interior_tier0-4.png` | V1 căn nhà |
| 3 | `03a_waterwheel_stream_tier0-4.png`, `06a_dock_pond_tier0-4.png`, `06b_bridge_tier0-3.png` | V2 nước |
| 4 | `04a_garden_tier0-4.png`, `05a_woodshed_tier0-3.png`, `05b_coop_tier0-3.png`, `07a_paths_lamps_tier0-4.png`, `07b_windmill_tier0-3.png`, `09a_yard_laundry_tier0-2.png` | V3 trang trại |
| 5 | `08a_meadow_trees_tier0-4.png`, `08b_stones_fairyring_stardeck_tier0-3.png`, `12a_creatures_arrivals.png` | V4 thiên nhiên |
| 6 | `10a_underside_far_isles_tier0-3.png`, `11a_defence_towers_wards.png`, `13a_hat_collar_accessories.png`, `14a_reveal_effect.png` | V5 và hiệu ứng |

Tạo xong lượt nào thì báo Claude. Claude sẽ xem ảnh và đối chiếu với số đo của đảo. Bản nào lệch kích
thước hoặc lệch phong cách, Claude sẽ ghi lại để tạo lại. Bản đạt thì Claude chép phần mô tả hình vào
brief cho worker.
