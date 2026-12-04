# L4d / B9: đề xuất đưa cả khung về ≤ 150 lượt vẽ ở mức Thấp

**Chưa làm gì trong file này.** Đây là danh sách và đề xuất theo mục 3 của vòng B9. Mọi con số "sau" là ước tính từ số lượt vẽ đo được, chưa có ảnh, chưa đo lại.

Trạng thái đo: trang sau B9, đảo dựng hết, mức Thấp, góc mặc định, 12h, trời quang, khung 1584×805 (`numbers-after.json`, khoá `max.draw.default-low`).

## Hiện tại

\[ \underbrace{155}_{\text{lượt vẽ cảnh}} + \underbrace{42}_{\text{lượt vẽ bóng}} + \underbrace{1}_{\text{màu cuối}} = 198 \ \text{lượt vẽ} \]

- 198 là `perfReport().levels.low.calls`. `bench` vẽ lại bản đồ bóng ở **mọi** khung; khi chơi thật mức Thấp vẽ lại bóng 6 lần một giây,
  nên ở 30 khung/giây chỉ khoảng một khung trong năm có đủ 198 lượt, các khung còn lại là 156.
- Trong 42 lượt vẽ bóng, 34 là của các vật cũng hiện trong cảnh (cột "bóng" dưới đây); khoảng 8 còn lại là các lưới chỉ dùng để đổ bóng (mặt đất, đáy đảo, nhà).
- Save mới ở cùng điều kiện: 98 + 26 + 1 = 125, đã dưới 150. Vấn đề chỉ nằm ở đảo dựng hết.

## 20 owner tốn lượt vẽ nhất (cảnh + bóng)

| # | owner | cảnh | bóng | tổng | tam giác | phần lớn nhất (số lượt vẽ cảnh) |
|---|---|---|---|---|---|---|
| 1 | `loadVRM` | 29 | 6 | 35 | 35 696 | 18 mesh của Tomori; 11 mesh vẽ hai lần (lượt viền) |
| 2 | `loadProps` | 24 | 7 | 31 | 11 759 | 22 đạo cụ, mỗi cái một lượt; flytrap 3 |
| 3 | `buildHouse` | 16 | 4 | 20 | 1 976 | house 1+ 5, house 5+ 5, house 2+ 3, house 4+ 3 |
| 4 | `buildPerson` | 16 | 1 | 17 | 11 944 | 16 mesh phụ kiện gắn theo Tomori (7 mesh một màu, 6 mesh màu đỉnh, 3 mesh có texture) |
| 5 | `loadSmall` | 10 | 7 | 17 | 3 810 | cầu 2, bến, cối xay, cánh quạt, chuồng gà, trụ, mũ trụ, rune, tinh thể |
| 6 | `buildTrees` | 11 | 5 | 16 | 112 266 | tán và thân 4; năm dải cây non của đồng cỏ 7 |
| 7 | `buildPlaces` | 7 | 0 | 7 | 1 014 | house 1+ 4 (trong đó 1 sprite), paths 1+ 2 (trong đó 1 points) |
| 8 | `loadCritters` | 6 | 0 | 6 | 13 187 | gà, sẻ, koi, mandrake, mèo, hạc: mỗi loài một lượt |
| 9 | `buildMagic` | 6 | 0 | 6 | 54 | 3 mesh, 2 sprite, 1 points |
| 10 | `loadPines` | 3 | 3 | 6 | 1 720 | ba kiểu thông |
| 11 | `loadUnder` | 4 | 0 | 4 | 15 764 | đáy đảo, hai nhóm tinh thể, tim đá |
| 12 | `buildLife` | 2 | 1 | 3 | 2 272 | 2 instanced |
| 13 | `buildGrass` | 2 | 0 | 2 | 46 720 | cỏ, hoa dại |
| 14 | `buildWater` | 2 | 0 | 2 | 11 560 | |
| 15 | `loadPaths` | 2 | 0 | 2 | 3 951 | dải lát, hoa ven lối |
| 16 | `loadHouse` | 2 | 0 | 2 | 2 703 | thân nhà, mái |
| 17 | `buildZones` | 2 | 0 | 2 | 388 | |
| 18 | `buildCreatures` | 2 | 0 | 2 | 116 | |
| 19 | `buildDepths` | 2 | 0 | 2 | 6 | |
| 20 | `buildTerrain` | 1 | 0 | 1 | 16 830 | |

Sáu owner còn lại (`Seas.build`, `setup`, `buildYard`, `loadFar`, `buildBowl`, `buildAtmos`) mỗi cái một lượt.
Sáu owner đầu chiếm 136 trong 197 lượt vẽ cảnh và bóng.

## Đề xuất, xếp theo lợi ích trên rủi ro

| # | việc | gộp gì, bỏ gì | cảnh | bóng | rủi ro về hình |
|---|---|---|---|---|---|
| A | Viền của Tomori theo khoảng cách | 11 mesh của VRM có vật liệu viền (mặt sau phồng ra). Ở góc mặc định Tomori cao khoảng 30 điểm ảnh, nên viền gần như chắc chắn mỏng dưới một điểm ảnh (ước tính, chưa đo bề dày viền). Tắt nhóm viền khi máy quay xa hơn khoảng 25 đơn vị; không bao giờ cho nhóm viền vào lượt vẽ bóng (hiện 3 mesh đổ bóng hai lần). | −11 | −3 | Thấp. Cần ảnh ở 20, 25, 30 đơn vị để chọn ngưỡng không thấy viền bật tắt. |
| B | Phụ kiện của Tomori (`buildPerson`) | Trong mỗi nhóm cha cứng (mũ, chổi, đồ cầm tay), nướng 7 mesh một màu thành màu đỉnh rồi gộp với 6 mesh màu đỉnh; 3 mesh có texture giữ riêng. 16 → khoảng 6. | −10 | 0 | Trung bình. Phải biết nhóm nào tự chuyển động; không gộp qua xương khác nhau. |
| C | Phần nhà còn lẻ (`buildHouse`) | Ba tấm kính 2 tam giác thành một; hai tấm trong suốt của bậc 2 thành một; các thanh sắt `#2a2624` cùng dải thành một; đưa phần còn lại vào atlas của `loadHouse`. 16 → khoảng 8. | −8 | −2 | Thấp. Thứ tự vẽ của kính trong suốt phải giữ. |
| D | Cây non của đồng cỏ (`buildTrees`) | Năm dải `meadow 0+…4+` lồng nhau (bậc t hiện dải 0…t): xếp chỉ số theo dải, một mesh cho mỗi vật liệu, bậc đổi thì đổi `drawRange`. 7 → 2. | −5 | −1 | Thấp. Hoạt cảnh mọc lên của từng dải phải làm lại bằng uniform. |
| E | Phép và ánh đèn lối đi | `buildMagic` (2 sprite, 1 points, 3 mesh nhỏ) và sprite/points của `buildPlaces`: đưa vào lượt `air` của B8 hoặc ẩn khi không có phép đang chạy. | −6 | 0 | Thấp, nhưng hạt phép là chỗ I1 dùng: cần thử từng sự kiện. |
| F | Đạo cụ và công trình nhỏ, bản dè dặt | Khi một khu đã ở bậc cuối, gập các đạo cụ tĩnh cùng vật liệu của khu đó vào một mesh (kiểu `foldRigid`), giữ riêng thứ đang quay hay nở (bánh xe, cánh quạt, flytrap). `loadProps` + `loadSmall`: 34 → khoảng 12; bóng 14 → khoảng 6. | −22 | −8 | Trung bình. LOD theo khoảng cách của từng đạo cụ thành LOD của cả nhóm; mặt nạ cỏ không đổi. |
| G | Như F, bản mạnh: `BatchedMesh` | Một `BatchedMesh` cho mọi đạo cụ và công trình nhỏ dùng atlas chung; bậc và LOD thành bật/tắt từng hình; bánh xe quay bằng ma trận riêng. 34 → khoảng 4; bóng 14 → khoảng 2. | −30 | −12 | Cao. three r170 cần `WEBGL_multi_draw`; thiếu thì three vẽ từng hình như cũ (không tệ hơn hiện tại). Phải thử trên Iris Xe thật. Tuyết và các `onBeforeCompile` phải chạy được trên vật liệu của batch. |
| H | Mặt phụ của Tomori ở xa | Lông mày, mi, viền mắt, đốm sáng mắt (4 mesh, mỗi cái vài điểm ảnh ở góc mặc định): ẩn khi xa hơn khoảng 35 đơn vị. | −4 | 0 | Trung bình. Mặt là nơi người chơi nhìn; chỉ làm nếu ảnh cận không lộ. |
| I | Thông | Ba kiểu thành một lưới gộp (hoặc vào batch của G). | −2 | −2 | Thấp. |
| J | Tinh thể đáy đảo | Hai nhóm tinh thể cùng vật liệu thành một. | −1 | 0 | Thấp. Phiên 2 đang sửa `dao-under.js`; làm cùng lúc đó. |

## Cộng lại

| gói | lượt vẽ cảnh | lượt vẽ bóng | cả khung có vẽ bóng | khung không vẽ bóng |
|---|---|---|---|---|
| hiện tại | 155 | 42 | 198 | 156 |
| A + B + C + D + E | 115 | 36 | 152 | 116 |
| thêm I + J | 112 | 34 | 147 | 113 |
| thêm F (dè dặt) | 90 | 26 | 117 | 91 |
| thay F bằng G | 82 | 22 | 105 | 83 |

Cách tính, ví dụ dòng hai: \( 155 - (11 + 10 + 8 + 5 + 6) = 115 \) và \( 42 - (3 + 0 + 2 + 1 + 0) = 36 \), cộng một lượt màu cuối là 152.

Đề nghị thứ tự: **A, C, D, E, B** (năm việc nhỏ, rủi ro thấp, tới sát 150), rồi **I, J** để xuống dưới 150, rồi **F** nếu muốn có khoảng dư cho khách và sự kiện
(đủ bạn đảo cộng thêm vài lượt). **G** chỉ đáng làm sau khi F đã chứng minh số lượt vẽ là nút cổ chai thật trên Iris Xe, vì trên máy phát triển
tôi không đo được khác biệt khung hình từ việc bớt lượt vẽ hay tam giác ở cỡ này (xem `perf.md`, mục benchMs).

## Ngoài lượt vẽ: hai việc còn dở của LOD mặt đất
- Cỏ theo múi: chia cỏ thành 8–12 múi (mỗi múi một `InstancedMesh`) thì cận cảnh ở Cao bớt được nửa số túm ngoài khung, và mỗi múi tự thưa theo khoảng cách của nó.
  Giá: +7…11 lượt vẽ ở mức nào bật nó, nên chỉ nên bật ở Cao và Tối đa. Chưa làm vì đi ngược mục tiêu lượt vẽ ở Thấp.
- Ngưỡng bước của mặt đất (`Ground.PX`, `Ground.ERR`) đang đặt theo ảnh tĩnh; nếu video cho thấy chỗ đổi bước, nới ngưỡng ra trước khi nghĩ tới chuyển tiếp mượt (geomorph).
