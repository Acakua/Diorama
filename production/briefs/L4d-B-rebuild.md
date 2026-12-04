# L4d giai đoạn B: làm lại asset theo kiểu AAA (Vector)

Đọc trước:
- `production/briefs/L4d-low-draws-tris.md` (mục tiêu, kỹ thuật, "Xong khi");
- hai bảng giai đoạn A của bạn;
- nhận xét của Gemini: `production/qa/evidence/L4d/gemini-audit-review.md`. Đọc hết; mục 2 là hướng mỹ thuật cho từng
  nhóm, bắt buộc theo.

## Gemini sửa điểm (dùng điểm này làm mốc "trước")
| Asset | Điểm |
|---|---|
| Nhà + tháp | 6.5 |
| Cối nước | 6.5 |
| Cầu | 4.5 |
| Lối sỏi | 5 |
| Đá tảng | 4.5 |
| Vòng đá | 4.5 |
| Đáy đảo | 3.5 |
| Lòng đảo | 4 |
| Lều | 4 |
| Vườn | 5.5 |
| Trụ phòng thủ | 3 |
| Tấm lá | 6.5 |

Lỗi kèm theo cần sửa khi chạm tới chỗ đó:
- cỏ đâm xuyên mái cầu, chân cối nước, mép trại;
- gà chồng lên nhau;
- Tomori lẹm vào khúc gỗ ở trại.

## Thứ tự (theo Gemini; mỗi mục là một vòng riêng: Blender → trang → đo → ảnh → Gemini → sửa tới PASS)
1. **Nhà + tháp (bậc 1–5):** lập atlas kiến trúc chung và mẫu bản bóng nhẹ mà các công trình nhỏ sẽ dùng lại.
2. Lối sỏi cuội.
3. Thông + cây non.
4. Công trình nhỏ xấu nhất + vật giữ chỗ: nhà thuyền, cầu, chuồng gà, cối xay gió, trụ phòng thủ, lều trại. Dùng
   chung atlas của mục 1; mặt nạ không cho cỏ mọc xuyên.
5. Đáy đảo + lòng đảo: bỏ ống xanh lơ kiểu sci-fi, thay bằng khe đá có tinh thể.
6. Gộp lượt vẽ sinh vật: koi, gà, hạc giấy, chim, Mun (khoảng 125 → khoảng 12 lượt vẽ).
7. Công trình nhỏ còn lại, đá và đạo cụ: cối nước, vườn, kho gỗ, sân, vòng đá, đá tảng, nấm.
8. Mây, khói, sương: còn 2–3 lượt vẽ.
9. LOD mặt đất ở mức Cao; giảm lưới đồ vải.

## Công nghệ: KHÔNG làm (Gemini, mục 4)
1. Không giảm đèn điểm xuống 1–2. Giữ ít nhất 3–4 đèn chính (trong nhà, hiên, lối/bếp). Mọi thay đổi về đèn phải có ảnh
   18h và 22h trước/sau.
2. Không đổi `rtScene` sang RGBA8 ở mức Thấp. Giữ HalfFloat.
3. Không bỏ AO (`aoQ`) ở mức Vừa trước khi mọi asset đã có AO nướng. Có thể chạy AO ở nửa độ phân giải.
4. Không tắt `bumpMap` toàn cục. Chỉ bỏ ở từng asset sau khi asset đó đã có atlas nướng.
5. Không đổi đồ vật ngoài trời sang Lambert (nó bỏ qua ánh trời PMREM). Giảm lượt vẽ bằng gộp và atlas.
6. Không thu bloom xuống 3 tầng nửa độ phân giải khi chưa có ảnh A/B lúc 22h chứng minh quầng sáng vẫn mềm.
7. Không tắt DOF ở mức Vừa. Được giảm DOF khi máy quay vào gần, và giữ mờ xa nhẹ ở Vừa.
8. `refreshEnv` không làm mới theo bước giờ cố định. Làm mới khi màu trời đổi quá một ngưỡng.

Được làm ngay:
- MeshPhysical (sheen) → MeshStandard;
- sprite → hạt instancing;
- gộp mây;
- bản bóng nhẹ cho nhà.

## Vòng B1: Nhà + tháp
Hướng mỹ thuật (Gemini):
- **Dáng:** bầu bĩnh kiểu truyện cổ, nóc võng nhẹ, xà gỗ vát cạnh, đầu hồi gọn. Bỏ 4 khối nêm trắng nhô khỏi mái.
  Ống khói đá thon và không đều, không phải lưới gạch đều.
- **Màu:**

  | Phần | Màu |
  |---|---|
  | Gỗ khung | `#4d3221` / `#432c1d` |
  | Ván | `#a0704c` |
  | Vữa | `#e4d8bf` |
  | Ngói | `#5a3a2a`, rêu `#5f6c34` |
  | Tháp đá phiến | `#3d4250` / `#454a59` |
  | Đèn cửa sổ | `#ffb35c` |

  Độ nhám 0.85–0.92, một atlas chung.
- **Chi tiết:** ngói lệch nhẹ từng viên, con sơn chạm dưới mái, khung cửa sổ lõm có chậu hoa, AO nướng dưới mái.
- **Kỹ thuật:**
  - mỗi bậc 1–3 lượt vẽ (khoảng 60 lượt hiện nay);
  - LOD0/LOD1/LOD2;
  - một bản bóng nhẹ (khoảng 44 vật đổ bóng hiện nay);
  - kính cửa sổ phát sáng giữ được giá trị > 1 cho bloom.
- **Giữ nguyên:**
  - từng bậc nâng cấp hiện và ẩn đúng như cũ (`GrowArt`);
  - mở mái để xem nội thất;
  - các dấu I1 trên hiên và trong tháp;
  - đèn trong nhà và đèn hiên.
- **Ảnh (mỗi bậc 1–5):**
  - trước/sau ở cự ly gần, mức Cao;
  - góc mặc định ở mức Thấp và mức Cao;
  - 18h và 22h ở bậc 5;
  - ảnh mở mái.
- **Số:** `drawReport` và `perfReport(['low','high'])`, đo khi đảo dựng hết và khi save mới.
- Ghi vào `production/qa/evidence/L4d/B1/`. Báo STATUS khi xong vòng B1; người điều phối cho Gemini chấm rồi mới sang B2.

## B1 kết quả (2026-12-03)
Gemini PASS 8.8/10 (cũ 6.5). Smoke PASS. P2 để lại: mây sau chóp tháp ở góc mặc định; nón tháp không nhận tuyết; LOD0 bậc 5
27,5k (hơn mốc 38%, chấp nhận vì LOD1/LOD2 gọn); cỏ xuyên thềm hiên và mái chuồng gà (sửa ở B4).

## Vòng B2: Lối sỏi cuội
Hiện tại: 2 715 viên × 80 tam giác = 217 200 tam giác (đắt nhất trên đảo dựng hết). Gemini chấm 5: "như sỏi đổ vãi viền một
tấm đất be nhạt, cỏ đâm xuyên".
Hướng mỹ thuật (Gemini): dải lát đá cuội/đá phiến lượn nhẹ gắn phẳng vào viền đất, chỉ 4–6 viên nổi mỗi mét; đá xám ấm
`#8f8880`/`#7d766e` nằm trong khe đất `#4d3221`, rêu mép `#5f6c34`; độ nhám ~0.9; atlas nướng (màu + AO + pháp tuyến) từ bản
chi tiết dựng trong Blender; cỡ đá khác nhau, mép vát mềm, mép lối hòa vào đất sân và cỏ (không cắt cứng).
Kỹ thuật: dải lát là lưới mỏng theo đúng đường lối hiện tại (mọi bậc `paths`), dùng atlas mới hoặc dải trong trim sheet B1;
viên nổi là `InstancedMesh` có LOD; cỏ không mọc trên mặt lối (mặt nạ cỏ). Đích ≤ 12k tam giác cho cả lối, 1–3 lượt vẽ.
Giữ: lối đi theo đúng chỗ, bậc nâng cấp hiện/ẩn đúng, Tomori đi trên lối không lơ lửng hay lún, đá bước và hoa ven lối (gộp
nếu được), đèn đường.
Ảnh trước/sau: cận lối trước nhà và sân (mức Cao), cận ở mức Thấp, góc mặc định Thấp/Cao, 18h có đèn, mùa đông, mỗi bậc
`paths`. Số: `drawReport` và `perfReport(['low','high'])` đảo dựng hết và save mới. Ghi vào `production/qa/evidence/L4d/B2/`.

## B2 kết quả (2026-12-03)
Vòng 1 Gemini 6.5 FAIL; vòng 2 sửa hết P0/P1, smoke PASS, commit `10586c0`. Gemini hết hạn mức trước khi chấm vòng 2.

## Người chấm từ B3 trở đi
Gemini hết hạn mức (~6 ngày). Mỗi vòng: **Vector tự chấm** theo art bible mục 8 trong một file `self-review.md` (điểm cũ/mới
trên 10, P0/P1/P2, những gì giữ), nhìn ảnh như người lạ, khắt khe như Gemini (Gemini đã chấm thấp hơn Vector ở hầu hết asset
trong `L4d/gemini-audit-review.md`; lấy độ khắt khe đó làm chuẩn). Người điều phối soát ảnh và có thể trả lại.
Chỉ báo DONE khi tự chấm không còn P0/P1 và mới ≥ cũ + 1,5 điểm.

## Vòng B3: Thông + cây non
Hiện tại: thông là các tầng nón xếp chồng, mép răng cưa phẳng (Gemini 4.5); cây non là hai đĩa xanh dẹt trên que (3).
Hướng mỹ thuật (Gemini): thông có 3–5 tầng cành rủ bất đối xứng, có khe hở thấy thân, ngọn hơi cong; lá kim `#2c4f33` sẫm
trong, sáng ở mép trên; vỏ `#54392a`; AO tầng trong tối; mép tầng lượn sóng mềm; chân gọn không chìa ra ngoài mép đảo.
Mùa đông: tuyết `#eef2f7` trên mặt trên từng tầng. Cây non: tán L4a thu nhỏ trên cành mảnh uốn cong.
Kỹ thuật: thông nằm chung bốn `InstancedMesh` với tán L4a: giữ instancing, 2–3 biến thể, LOD0/LOD1 (+ mức Thấp lùi một bậc),
tổng tam giác thông không tăng so với hiện tại ở mức Thấp (đo bằng `drawReport`); bóng dùng bản nhẹ. Cây non: instancing,
dùng chung tán L4a.
Ảnh trước/sau: cận rừng thông (Cao), cận ở Thấp, góc mặc định Thấp/Cao, mùa đông, 18h, cây non cận. Số: `drawReport` và
`perfReport(['low','high'])` đảo dựng hết và save mới. Ghi vào `production/qa/evidence/L4d/B3/` (perf.md + self-review.md).

## B3 kết quả (2026-12-03)
Vector tự chấm: thông 4.5 → 7.0, cây non 3 → 7.0; không P0/P1. Claude soát ảnh: đồng ý. Smoke PASS. Thông 3 `InstancedMesh` (lượt vẽ +2…3), tam giác thông ở Thấp 2 126 → 1 734. P2 để lại: cành gần nhìn như lưỡi rộng, chồi ngọn trơ, LOD1 ở Thấp còn thô, cây non chưa xem xuân/hạ.

## Vòng B4: Công trình nhỏ xấu nhất + vật giữ chỗ
Gồm: nhà thuyền/bến, cầu (Gemini 4.5), chuồng gà, cối xay gió, trụ phòng thủ (3), lều trại (4). Mỗi thứ mọi bậc nâng cấp.
Hướng mỹ thuật: cùng ngôn ngữ với nhà B1 (bầu bĩnh truyện cổ, gỗ `#4d3221`/`#a0704c`, vữa `#e4d8bf`, ngói `#5a3a2a` + rêu
`#5f6c34`, đá `#8f8880`, độ nhám 0.85–0.92); xà vát cạnh, ván lệch nhẹ, AO nướng dưới mái và chân cột. Trụ phòng thủ: cột đá
cổ có khắc rune và tinh thể phát sáng nhẹ, không sci-fi. Lều: vải bạt `#c9b48a` võng giữa cọc, dây néo, có miếng vá.
Kỹ thuật: **dùng chung atlas kiến trúc B1** (màu + pháp tuyến) để gộp; mỗi công trình mỗi bậc 1–2 lượt vẽ; LOD0/LOD1/LOD2
(Thấp lùi một bậc); bản bóng nhẹ; bỏ `bumpMap` ở asset nào đã có atlas. **Mặt nạ cỏ**: cỏ không mọc xuyên mái cầu, sàn bến,
mái/sân chuồng gà, chân cối nước, mép trại, thềm hiên nhà (P2 từ B1). Sửa luôn: Tomori lẹm khúc gỗ ở trại.
Giữ: `GrowArt` hiện/ẩn đúng từng bậc, dấu I1, đèn, đường đi của Tomori và gà, cánh cối xay quay.
Ảnh trước/sau mỗi công trình: cận Cao, cận Thấp, góc mặc định Thấp/Cao (đảo dựng hết), 18h có đèn, mùa đông. Số: `drawReport`
và `perfReport(['low','high'])` save mới + dựng hết. Ghi vào `production/qa/evidence/L4d/B4/` (perf.md + self-review.md, tự chấm
từng công trình, DONE khi không còn P0/P1 và mỗi cái mới ≥ cũ + 1,5).

## B4 kết quả (2026-12-04)
Vector tự chấm: cầu 4.5→7.5, nhà thuyền 4→7, bến 6.5→8, chuồng gà 5→7.5, cối xay 5.5→7.5, trụ 3→7.5, lều 4→7, trại 5→7; không P0/P1. Claude soát ảnh: đồng ý. Smoke PASS. Đảo dựng hết, Thấp: −10 lượt vẽ, −67k tam giác. P2 để lại: mái cầu cao che tiền cảnh khi cận trại; mặt nạ cỏ sân gà hiện cả khi chưa dựng sân; cỏ quanh trại cắt thành túm dẹt; ba trụ rune giống nhau.

## Vòng B5: Đáy đảo + lòng đảo (+ sửa P2 từ B4)
Hiện tại: đáy đảo Gemini 3.5 (khối đất nâu trơn, "ống xanh lơ kiểu sci-fi" quấn quanh, rễ que), lòng đảo 4.
Hướng mỹ thuật (Gemini): đáy là khối đất đá phân tầng như vách núi lộn ngược — lớp đất mặt `#4d3221` có rễ, rồi đá phiến
`#3d4250`/`#454a59` và đá ấm `#8f8880` xen nhau, khe đá có cụm tinh thể tím nhạt phát sáng nhẹ (thay ống xanh lơ), rễ cây
thật thõng ra (cong, thon, nhánh nhỏ), vài mỏm đá treo và dây leo rủ; chóp dưới nhọn không đều. Lòng đảo (phần cắt ngang
thấy được) có vân đất phân tầng, đá lẫn, rễ. Thác nước và các vật treo dưới đảo giữ nguyên chỗ.
Kỹ thuật: một mesh đáy (LOD0/1/2) dùng atlas nướng riêng (màu + pháp tuyến + AO, 1024², có thể dùng lại ô đá trong atlas B1),
tinh thể là `InstancedMesh` phát sáng (> 1 cho bloom, nhẹ); giữ `underCull`/`underCollect` (L4c) hoạt động; đổ bóng bằng bản
LOD2; mức Thấp lùi một bậc. Mùa đông: tuyết chỉ ở mép trên, không trên đáy.
Sửa luôn (P2 từ B4): mái cầu không che tiền cảnh khi cận trại (hạ/thu mái hoặc làm mờ khi máy quay gần, nhưng Tomori vẫn đi
lọt); mặt nạ cỏ sân gà chỉ có hiệu lực khi sân đã dựng; cỏ quanh trại không thành túm dẹt sẫm.
Ảnh trước/sau: góc mặc định Thấp/Cao (dựng hết và save mới), góc thấp nhìn từ dưới lên đáy đảo (Cao, Thấp), 22h (tinh thể),
mùa đông, cận lòng đảo; ảnh cho từng mục sửa P2. Số: `drawReport` và `perfReport(['low','high'])` save mới + dựng hết.
Ghi vào `production/qa/evidence/L4d/B5/` (perf.md + self-review.md; DONE khi không còn P0/P1 và mới ≥ cũ + 1,5).

## B5 kết quả (2026-12-04)
Vector tự chấm: đáy đảo 3.5→7.0, gầm đảo 4→6.5; không P0/P1; 3 P2 của B4 đã sửa. Claude soát ảnh: đồng ý (đáy đảo có lẽ ~6.5). Smoke PASS. P2 để lại cho vòng đánh bóng: phiến đá phẳng như tấm lát khi nhìn gần, các lớp thành vòng đều ("bánh tầng"), mảnh đá treo cùng cỡ, đêm đá gần đen, tim đá kém nổi, lá dây leo là thẻ.

## Vòng B6: Gộp lượt vẽ sinh vật (+ gà chồng nhau)
Hiện tại: koi, gà, hạc giấy, chim, bướm/chuồn chuồn, Mun (mèo) và các sinh vật nhỏ khác tốn khoảng 125 lượt vẽ (đo lại bằng
`drawReport` theo owner trước khi làm). Đích: khoảng 12 lượt vẽ cho cả nhóm, không mất chuyển động hay vẻ đẹp.
Kỹ thuật: mỗi loài một `InstancedMesh` (hoặc `BatchedMesh`) với chuyển động trong vertex shader (vỗ cánh, vẫy đuôi, bơi lượn
theo `uTime` + pha riêng từng con qua thuộc tính instance) thay cho nhiều mesh/xương riêng; vật liệu dùng chung, màu khác
nhau qua `instanceColor` hoặc ô atlas. Có thể dựng lại mesh trong Blender cho đẹp hơn (gà bầu bĩnh, koi có vây mềm, hạc giấy
gấp nếp rõ) với LOD; sinh vật nhỏ (< 0,5) không đổ bóng ở mức Thấp. Mun giữ nguyên nếu đã là một mesh có xương; nếu nhiều
mảnh thì gộp. Không đụng mô hình Tomori (`dao-model-*.js`).
Sửa luôn: **gà chồng lên nhau** (tách vị trí/đường đi, khoảng cách tối thiểu giữa các con).
Giữ: hành vi I1 (gà đẻ trứng, koi theo mùa, chim theo giờ…), số lượng và chỗ xuất hiện theo bậc, đường đi của Tomori.
Ảnh trước/sau: cận từng loài (Cao, Thấp), góc mặc định Thấp/Cao (dựng hết và save mới), 18h, mùa đông. Số: `drawReport` theo
owner và `perfReport(['low','high'])` save mới + dựng hết. Ghi vào `production/qa/evidence/L4d/B6/` (perf.md + self-review.md;
DONE khi không còn P0/P1, lượt vẽ nhóm sinh vật giảm mạnh và hình không xấu đi).

## B6 kết quả (2026-12-04)
Vector tự chấm: sinh vật trung bình 5.6→7.2; gà hết chồng nhau; không P0/P1. Claude soát ảnh: đồng ý. Smoke PASS. Lượt vẽ cả khung: save mới Thấp 257→188, dựng hết Thấp 414→278, đủ bạn đảo Thấp 513→280. P2 để lại: koi bơi xuyên nhau, đệm rêu mossling khối, salamander cháy trắng, hạc thư sự kiện chưa gộp, còn 16–17 lượt (đích ~12).

## Vòng B7: Công trình nhỏ còn lại, đá và đạo cụ
Gồm: cối nước (Gemini 6.5), vườn + luống + hàng rào (5.5), kho gỗ / đống củi, sân, vòng đá (4.5), đá tảng (4.5), nấm, đèn
đường, ghế/bàn/xô/thùng/giỏ và đạo cụ I1 còn dựng bằng code. Đo `drawReport` theo owner trước để biết thứ nào đắt và xấu nhất;
làm theo thứ tự đó.
Hướng mỹ thuật: cùng ngôn ngữ B1/B4 (bầu bĩnh, gỗ `#4d3221`/`#a0704c`, đá `#8f8880`/`#7d766e`, rêu `#5f6c34`, độ nhám 0.85–0.92).
Đá tảng và vòng đá: khối đá phong hóa mềm có mặt vát, rêu ở mặt trên và chân, cỡ khác nhau, không phải cầu méo một màu; vòng
đá có khắc nhẹ. Cối nước: bánh xe có gầu, trục, nước tung tóe ở chân (giữ quay). Vườn: luống đất có mép gỗ, cây trồng theo
mùa đọc được. Nấm: mũ có đốm, thân cong.
Kỹ thuật: dùng chung atlas kiến trúc B1 (đạo cụ gỗ/đá) để gộp; vật lặp (đá, nấm, đèn, cọc rào) là `InstancedMesh` có LOD; vật
tĩnh cùng vật liệu gộp thành một mesh theo bậc (`drawRange`/`groups` như B4); bỏ `bumpMap` ở asset đã có atlas; bóng bản nhẹ;
vật nhỏ < 0,5 không đổ bóng ở Thấp; mặt nạ cỏ dưới vật đặt trên đất.
Giữ: `GrowArt` từng bậc, hành vi I1 (thu hoạch, củi, dấu), đèn, đường đi Tomori, mùa (tuyết, lá).
Ảnh trước/sau: cận từng nhóm (Cao, Thấp), góc mặc định Thấp/Cao (dựng hết và save mới), 18h, mùa đông, mỗi bậc của cối nước và
vườn. Số: `drawReport` theo owner và `perfReport(['low','high'])` save mới + dựng hết. Ghi vào `production/qa/evidence/L4d/B7/`
(perf.md + self-review.md; DONE khi không còn P0/P1 và mỗi nhóm mới ≥ cũ + 1,5).

## B7 kết quả (2026-12-04)
Vector tự chấm: cối nước 6.5→8, vườn 5.5→8, vòng đá 4.5→7, đá tảng 4.5→6.5, kho củi, sân, nấm, đèn, bàn trà +1.5…2; không P0/P1. Claude soát ảnh: đồng ý. Smoke PASS. Dựng hết, Thấp: 276→233 lượt vẽ, 602k→416k tam giác. P2 để lại: bánh xe chạm góc tháp, đèn lồng suối ban ngày màu chàm, đá lối vòng đá chồng dải lát, LOD nhảy cấp không mượt, dao-props.js 1,27 MB, còn vài đạo cụ cũ chưa gộp.

## Vòng B8: Mây, khói, sương + đổi công nghệ đã được phép
Hiện tại: mây, khói ống khói, sương, lá bay, đom đóm, tia lửa… là nhiều `Sprite`/mesh rời (`buildAtmos` khoảng 27–30 lượt vẽ).
Đích: cả nhóm 2–3 lượt vẽ, đẹp bằng hoặc hơn.
Hướng mỹ thuật: mây bồng kiểu bông gòn vẽ tay, đáy phẳng hơi lạnh, đỉnh sáng ấm, mép mềm (không thẻ cứng, không thấy viền
vuông); khói ống khói cuộn mềm mảnh, tan dần, đổi màu theo giờ; sương sáng sớm mỏng sát mặt nước và gầm đảo.
Kỹ thuật:
- mây: một `InstancedMesh` thẻ (hoặc vài khối mềm) với shader mềm mép, sáng theo `uLight`/màu trời, LOD/số lượng theo mức;
- khói, lá bay, đom đóm, tia lửa, tuyết rơi, mưa: hệ hạt instancing chung (một geometry, chuyển động trong vertex shader theo
  `uTime` + pha instance), mỗi loại một đoạn hoặc chung một lượt vẽ;
- sương: một mặt/khối với shader, không chồng nhiều thẻ trong suốt.
Đổi công nghệ (Gemini cho phép, làm luôn, kèm ảnh trước/sau):
1. `MeshPhysicalMaterial` (sheen) → `MeshStandardMaterial` ở mọi chỗ còn dùng (đồ vải…), giữ cảm giác vải bằng màu/nhám.
2. DOF: giảm khi máy quay lại gần (vẫn giữ mờ xa nhẹ ở mức Vừa); không tắt DOF ở Vừa.
3. `refreshEnv`: làm mới khi màu trời đổi quá một ngưỡng, không theo bước giờ cố định; đo số lần làm mới trong một ngày chơi
   trước/sau.
Không làm: giảm đèn điểm, đổi `rtScene` khỏi HalfFloat, bỏ AO ở Vừa, thu bloom khi chưa có A/B 22h.
Giữ: thời tiết (mưa, tuyết, bão), giờ trong ngày, mùa, sự kiện I1 có hạt (đèn trời, phép…).
Ảnh trước/sau: góc mặc định 6h (sương), 12h, 18h, 22h, mưa, tuyết, bão; cận ống khói; cận đồ vải (trước/sau đổi vật liệu); cận
có DOF ở Vừa. Số: `drawReport` theo owner và `perfReport(['low','high'])` save mới + dựng hết. Ghi vào
`production/qa/evidence/L4d/B8/` (perf.md + self-review.md; DONE khi không còn P0/P1, nhóm khí quyển ≤ 3 lượt vẽ, hình không
xấu đi).

## B8 kết quả (2026-12-04)
Vector tự chấm: mây 6.5→7.5, khói 5→7.5, mưa 6→7, DOF cận 6→7.5, sương sáng mới 7; đồ vải sheen→Standard không đổi hình; refreshEnv 131→70 lần/ngày. Khí quyển 27–37 → 1–2 lượt vẽ. Cả khung Thấp: save mới 153→126, dựng hết 233→202. Claude soát ảnh: đồng ý. Smoke PASS. P2: lá/tia lửa không nhận bóng, bóng tím chân mây 18h mỏng, vành sương gầm đảo đều, Thấp vẫn 2 600 thẻ mưa.

## Vòng B9: LOD mặt đất + đồ vải (phiên 1)
Song song: phiên 2 đang làm P2a trong Blender (`blender/under.py`, `blender/pines.py`, `dao-under.js`, `dao-pines.js`). Không
đụng các file đó; nếu cần Blender thì chạy nền `D:\Blender\blender.exe -b --factory-startup -P ...`, không dùng cửa sổ Blender
đang mở. Playtest dùng `PT_PORT=9380`.
1. **Mặt đất ở mức Cao:** lưới đảo/cỏ/đất dùng LOD theo khoảng cách (vòng ngoài thưa hơn, hoặc chia ô có 2–3 bậc), cỏ ở xa giảm
   mật độ; mép đảo không nứt hở giữa các bậc. Đích: tam giác cả khung ở Cao, góc mặc định, đảo dựng hết giảm rõ (hiện ~1,2M).
2. **Đồ vải (`dao-soft.js`):** đo lưới hiện tại, làm LOD0/LOD1 (dựng lại hoặc decimate trong Blender chạy nền), Thấp lùi một bậc,
   không mất dáng mềm; vật nhỏ không đổ bóng ở Thấp.
3. **Nếu còn thời gian:** liệt kê 20 owner tốn lượt vẽ nhất ở mức Thấp, đảo dựng hết, góc mặc định (`drawReport`), và đề xuất cách
   đưa cả khung về ≤ 150 lượt vẽ (gộp gì, bỏ gì); chưa làm, chỉ ghi đề xuất.
Ảnh trước/sau: góc mặc định Cao/Thấp (dựng hết, save mới), cận mép đảo (Cao), cận đồ vải trong nhà (Cao, Thấp). Số: `drawReport`
và `perfReport(['low','high'])`. Ghi vào `production/qa/evidence/L4d/B9/` (perf.md + self-review.md + đề xuất ngân sách).

## Vòng P2b: đánh bóng chỉ bằng Blender (phiên song song)
Song song với phiên đang làm B9 (phiên đó là người duy nhất sửa `dao-coi-nuoc.html`). Luật: không sửa `dao-coi-nuoc.html`,
không commit, giữ nguyên định dạng file asset (trang nạp được không cần đổi code), playtest `PT_PORT=9390`; nếu bắt buộc phải
đổi code thì ghi patch vào `code-notes.md`.
Phạm vi (P2 trong các `self-review.md` cùng tên vòng):
- B4 (`blender/small.py` → `dao-small.js`): ba trụ phòng thủ rune giống hệt (khắc 2–3 bộ rune khác nhau nếu định dạng cho
  phép, không thì đổi mặt quay), rune ở Thấp không thành tam giác; chân cột nhà thuyền có đá kê + rêu; bao thóc chuồng gà
  không giống củ hành; vải lều có nếp gấp và đúng `#c9b48a`; mái cầu nóc võng nhẹ như nhà B1; dây leo cột cầu mềm hơn.
- B6 (`blender/critters.py` → `dao-critters.js`): đệm rêu mossling bớt khối; đốm ngực cú bớt lục giác; ria mèo ở L1.
- B7 (`blender/props.py` → `dao-props.js`): đá đổ vòng đá bậc 0–1 không giống phiến dẹt; mái kho củi không che đống củi động;
  ván sàn đài sao cùng tông lan can; giảm cỡ `dao-props.js` (1,27 MB) bằng dùng chung đỉnh nếu được.
Ảnh trước/sau từng mục (Cao, Thấp), tự chấm khắt khe; ghi vào `production/qa/evidence/L4d/P2b/` (perf.md + self-review.md
+ code-notes.md nếu có), báo STATUS khi xong.

## B9 kết quả (2026-12-04)
Vòng LOD: mặt đất Cao chia 170 ô 3 bước, đồ vải LOD0/1/2 (`dao-soft.js` −60%). Cả khung Cao dựng hết 1,22M → 0,88M tam giác (−28%); Thấp gần như không đổi (198 lượt vẽ). Hình không đổi (cỏ xa Cao −0,2). Smoke PASS. Đề xuất ngân sách ≤150 lượt vẽ ở `L4d/B9/budget.md`.

## Vòng B10: ép ngân sách ≤ 150 lượt vẽ + các P2 phải sửa code
Chỉ một phiên làm vòng này (sửa `dao-coi-nuoc.html`). Playtest `PT_PORT=9380`. Không commit.
**Phần 1, ngân sách** (theo `production/qa/evidence/L4d/B9/budget.md`): làm A, C, D, E, B, rồi I, J, rồi F (bản dè dặt). Không làm G.
Không sửa `dao-model-*.js` (VRM): việc A và H chỉ bật/tắt mesh và vật liệu lúc chạy. Bỏ H nếu cận mặt Tomori lộ. Đích: mức
Thấp, đảo dựng hết, góc mặc định, `perfReport(['low']).calls` ≤ 150 khung có vẽ bóng; save mới và "đủ bạn đảo" cũng ghi số.
Mỗi việc: ảnh trước/sau (Cao + Thấp, góc mặc định và cận chỗ đổi), hoạt cảnh/bậc/sự kiện I1 liên quan vẫn chạy.
**Phần 2, P2 phải sửa code** (gom từ các `self-review.md` và `code-notes.md`):
1. Xoay ba trụ `i × 120°` (patch ở `L4d/P2b/code-notes.md` mục 1) để mỗi trụ một bộ rune.
2. Thêm số phiên bản vào mọi `loadScript('dao-*.js')` (ví dụ `?v=` theo một hằng `ASSET_V`) để trình duyệt không dùng asset cũ.
3. Nón tháp nhận tuyết mùa đông (B1).
4. Mây không nằm sau chóp tháp ở góc mặc định (B1).
5. Đảo xa không chìm vào trời đêm (L4c): sáng viền nhẹ hoặc đèn cửa sổ.
6. Koi không bơi xuyên nhau (B6): tách đường bơi hoặc đẩy nhau.
7. Salamander không cháy trắng khi lửa to (B6).
8. Đèn lồng suối ban ngày không màu chàm (B7).
9. Lá rơi và tia lửa tối đi trong bóng nhà (B8), nếu rẻ.
10. Đổi LOD bớt "nhảy cấp" khi zoom: trễ (hysteresis) hoặc dither ngắn (B7, B9).
Ảnh trước/sau từng mục; smoke qua. Ghi vào `production/qa/evidence/L4d/B10/` (perf.md + self-review.md), báo STATUS khi xong.

### Kết quả B10 (2026-12-04)
Thấp, dựng hết, góc mặc định: 197 → **122** lượt vẽ (đích ≤150). Save mới 125 → 77, đủ bạn đảo 199 → 126; các giờ và mưa 124–134.
Mười P2 code đã sửa (trụ rune, cache-bust, tuyết nón tháp, mây sau chóp, đảo xa ban đêm, koi, salamander, đèn lồng suối, lá trong bóng, LOD hysteresis).
Smoke qua, `check-page` 0 failed. Còn P2: `Fold` chép lại đỉnh tới 27 ms khi có nguồn mới; viền đêm đảo xa hơi cứng; tuyết nón phủ đều;
LOD vẫn nhảy từng vật; 6 mesh nhỏ của nhà; một khung 157 lượt vẽ chưa rõ nguồn. Bằng chứng: `production/qa/evidence/L4d/B10/`.

## Vòng B11: dọn P2 của B10 (2026-12-04)
Đọc `production/qa/evidence/L4d/B10/self-review.md` và `perf.md` trước. Chỉ sửa `dao-coi-nuoc.html` (và Blender nếu mục 4 cần).
Không sửa `dao-model-*.js`. Không commit. `PT_PORT=9381`. Bằng chứng vào `production/qa/evidence/L4d/B11/`.
Song song có phiên gameplay sửa cùng file ở worktree khác: sửa bằng khối mới hoặc hàm mới, hạn chế sửa rải rác.
1. `Fold` không chép lại cả lưới mỗi khi có nguồn mới (27 ms, 22 lần lúc mở trang): chép nối thêm hoặc gom việc vào một lần. Đo lại khựng lúc mở trang và lúc mua bậc.
2. Tìm khung 157 lượt vẽ trong lúc chạy 30×; đưa về ≤150 nếu được.
3. Viền đêm đảo xa mềm hơn, giống ánh trăng hơn là nét vẽ.
4. Tuyết nón tháp: có vệt lộ ngói và tuyết dồn ở diềm.
5. LOD: chuyển mờ (dither/crossfade) nếu chi phí nhỏ; không thì ghi lý do.
6. Gộp 6 mesh nhỏ của nhà nếu không đổi hình.
Giữ đích ≤150 lượt vẽ ở Thấp. Smoke và `check-page` phải qua. Viết `perf.md` và `self-review.md` (tự chấm khắt khe, ảnh so sánh trước/sau).

## Vòng B12: laptop Iris Xe của chủ dự án (2026-12-04, làm sau B11)
Số đo chủ dự án gửi (artifact bản B10, laptop Iris Xe, màn 60 Hz, 1631×944, đêm 20h có sương mù, góc nhìn từ trên đảo, nút "Đo chi tiết"):

| mức | một khung | tối đa | GPU | CPU |
|---|---|---|---|---|
| Thấp | 16,8 ms | 60 | ≤ 11,9 ms | 9,6 ms |
| Vừa | 26,0 ms | 39 | ≤ 23,0 ms | 10,8 ms |
| Cao | 40,9 ms | 24 | ≤ 38,0 ms | 8,5 ms |
| Tối đa | 57,4 ms | 17 | ≤ 53,5 ms | 11,7 ms |

Ở Tối đa: cảnh + vẽ lại bóng 51,4 ms, độ sâu trường ảnh 6,4, phát sáng 3,9, chỉnh màu 1,7; bóng 4096 vẽ lại mỗi khung; 132 lệnh, 0,94 triệu tam giác.

Đích:
1. Thấp: một khung ≤ 13 ms trên máy này (dư cho 60 khung/giây). CPU 9,6 ms là phần lớn: tìm việc logic/gửi lệnh tốn nhất mỗi khung và cắt.
2. Vừa: đạt 60 khung/giây (GPU ≤ 14 ms) mà vẫn đẹp hơn Thấp rõ. Tìm xem Vừa thêm gì so với Thấp mà tốn 11 ms GPU (độ phân giải, bóng, MSAA, hậu kỳ) và đổi sang cách rẻ hơn.
3. Bóng đổ: không vẽ lại mỗi khung khi mặt trời gần như đứng yên (cache, cập nhật thưa, hoặc tách bóng tĩnh/động).
4. "Tự động" trên máy như thế này phải chọn mức đạt 60 khung/giây; mức Cao/Tối đa chọn tay trên máy yếu thì hiện một dòng nhắc nhẹ.
Mô phỏng Iris Xe trên máy phát triển bằng cách giới hạn (ví dụ độ phân giải ×1,5 hoặc đo theo tỉ lệ GPU), ghi rõ cách quy đổi. Không đổi hình ở Cao/Tối đa.
Bằng chứng vào `production/qa/evidence/L4d/B12/`, `perf.md` và `self-review.md`.

## Hàng chờ đồ họa sau B12
- Khách I3 (nhánh `gameplay-i2`, xem `production/qa/evidence/I3/notes.md` mục "Hình dựng bằng code"): thuyền mây, rương lạ, hạc đưa thư
  đang là hình tạm bằng code. Dựng lại trong Blender theo `blender-stylized-diorama.md`, thêm người lái buôn trên thuyền, lá thư trong mỏ hạc.

> 2026-12-04 18:00: B11 dừng giữa chừng theo lệnh chủ dự án. Bản làm việc `dao-coi-nuoc.html` giữ nguyên phần B11 sửa dở (chưa kiểm, chưa commit); bằng chứng dở ở `production/qa/evidence/L4d/B11/`. B12 chưa bắt đầu. Nhánh `gameplay-i2` (I2+I3, đã gộp B10) chờ gộp vào main sau B11.

## Vòng A1: sửa theo bảng chấm lại của Astra (2026-12-05, sau B11 và sau khi gộp nhánh gameplay)
Đọc `production/art/astra-regrade-L4d.md` (điểm thật 6,6/10, VERDICT FAIL) và phiếu `review-astra-1.md` của vòng liên quan.
Bản tự chấm của bạn **không** được tính; giám khảo Astra chấm lại sau vòng này. Làm theo đúng thứ tự mục "Sửa theo thứ tự này":
1. P1 vách đáy đảo chính lúc 22h (điều kiện đóng ghi trong bảng).
2. Nón tháp mùa đông (nếu B11 chưa đóng) và thông ở Thấp.
3. Đồ nông trại người chơi chạm mỗi lần ghé: chuồng gà 6,5, bao thóc 6, vườn rau, kho củi, sân và thềm 6.
4. Các asset dưới 6: mèo chỉ gió 4,5, đá tảng 5,5, bờ suối và sen 5,5, bọt chân thác 5,5, mây phép đầu đũa 5,5, đệm tròn 5,5,
   lòng đảo theo bậc 5,5, dây phơi 5,5, bướm đêm 5,5.
5. Rồi các P2 còn lại (rèm, chăn, mây, mưa, sương, tinh linh rêu, mandrake).
Dựng lại trong Blender khi cần (`blender-stylized-diorama.md`), giữ ngân sách ≤150 lượt vẽ ở Thấp. Mỗi asset: ảnh so sánh cùng góc với ảnh đối chứng
trong bảng, vào `production/qa/evidence/L4d/A1/`. Không commit. Xong thì viết `notes.md` (không tự chấm điểm) để người điều phối gửi giám khảo.
