# L4d giai đoạn A: kiểm kê công nghệ render (Vector, 2026-12-03)

Máy đo: GTX 1660 SUPER, Chrome không đầu, canvas 1904×985, save mới, 12h, góc rộng. Chi phí lấy từ
`await __dao.perfReport(['low','mid','high','max'])` (bộ đếm thời gian GPU theo từng bước, trung bình trượt).

Giới hạn của số đo, đọc trước khi dùng bảng:
- Trên máy này cả khung chỉ 4-6 ms, và cùng một bước dao động khoảng ±1 ms giữa các lượt. Chênh lệch nhỏ hơn thế **không
  kết luận được**. Laptop Iris Xe chưa đo.
- Chi phí của đèn điểm, bản đồ môi trường, bump, sheen, shader nước **chưa đo riêng**: chúng nằm trong bước "cảnh".
  Cột chi phí ghi "trong pass cảnh, chưa tách" cho những dòng đó; đề xuất dựa trên cách three.js tính, cần A/B ở giai đoạn B.
- `perfReport` in cả các bước hậu kỳ ở mức Thấp (ao, dof, bloom) dù mức Thấp không chạy chúng: đó là số còn lại từ mức
  trước trong bộ trung bình, không phải chi phí thật ở Thấp.

Số nền (save mới): Thấp 4.3 ms/khung, 250 lượt vẽ, 434 231 tam giác; Vừa 5.27 ms, 323,
849 461; Cao 5.84 ms, 321, 1 210 837; Tối đa 6.29 ms, 321, 1 210 837.
CPU: logic game 1.125-1.112 ms; dựng lệnh pass cảnh 2.775-3.73 ms. Đảo dựng hết: Thấp 488 lượt vẽ,
CPU pass cảnh 3.596-4.14 ms; Cao 589 lượt vẽ, 4.779 ms.
Bộ nhớ GPU theo `renderer.info`: 179 chương trình shader, 444 geometry, 98 texture.

## 1. Pass và render target

| Công nghệ | Mức bật | Chi phí đo được (1660) | Cho ra gì trên hình | Đề xuất |
|---|---|---|---|---|
| Pass cảnh vào `rtScene` (HalfFloat, có depth texture) | mọi mức | GPU 4,0-7,1 ms; CPU 2,6-3,7 ms (save mới), tới 4,8 ms (dựng hết) | Toàn bộ hình | **Giữ**; đây là nơi tốn gần hết, giảm bằng lượt vẽ, tam giác và vật liệu (mục 3, 4) |
| MSAA 4× trên `rtScene` | Cao, Tối đa | chưa tách | Mép mượt | **Giữ** ở Cao; Thấp/Vừa đã tắt |
| Tỉ lệ render (`scale`, trần `mp` megapixel) | Thấp .75 và ≤ 1,0 MP; Vừa .9 và ≤ 1,6 MP; Cao 1 và ≤ 2,4 MP | giảm điểm ảnh tuyến tính | Thấp ở 1080p chỉ vẽ khoảng 1335×751 rồi phóng lên (tính từ công thức trong `applyQ`, chưa so ảnh) | **Thay**: khi pass cảnh đã rẻ hơn thì nâng trần Thấp lên 1,6 MP; đo trên Iris Xe trước |
| AO (`aoQ` → `rtAO`) | Vừa trở lên | 0,02-0,05 ms | Bóng tiếp xúc nhẹ dưới mái, chân tường | **Giữ** ở Cao; ở Vừa thay bằng AO nướng vào màu đỉnh của asset mới |
| DOF (`prepQ` + `dofQ` → `rtPrep`, `rtDof`) | Vừa trở lên | 0,33-0,69 ms | Cảm giác mô hình thu nhỏ; nhưng ở cự ly gần làm mờ cả chủ thể (thấy trong `audit-deep-t3.jpg`) | **Thay rẻ hơn**: chỉ bật ở Cao/Tối đa và giảm khi máy quay vào gần; bỏ ở Vừa |
| Bloom (`UnrealBloomPass`, 5 tầng mip, mỗi tầng 2 lượt làm mờ) | Vừa trở lên | 0,24-0,80 ms | Quầng sáng đèn, lửa, tinh thể | **Thay rẻ hơn**: 3 tầng ở nửa độ phân giải; giữ ngưỡng hiện tại |
| Tia nắng (`shQ` → `rtSh`, 12/18 mẫu) | Vừa 12, Cao 18; chỉ khi mặt trời ở trước máy quay | chưa tách (không chạy ở góc đo) | Vệt nắng xuyên tán | **Giữ** ở Cao; đo riêng ở giai đoạn B |
| Pass màu cuối (`finalQ`) | mọi mức | 0,11-0,22 ms | Tone, màu, lóa nắng, viền tối | **Giữ** |
| Thấp vẽ thẳng cảnh → màu cuối (L3a) | Thấp | tiết kiệm 3 pass | Hình gần như y hệt | **Giữ** |
| `rtScene` kiểu HalfFloat ở Thấp | mọi mức | chưa tách (băng thông gấp đôi RGBA8) | Giữ giá trị sáng > 1 cho bloom, mà Thấp không có bloom | **Thay** ở Thấp: thử RGBA8, cần kiểm màu phát sáng không bị cắt |

## 2. Bóng và ánh sáng

| Công nghệ | Mức bật | Chi phí đo được | Cho ra gì | Đề xuất |
|---|---|---|---|---|
| Một bản đồ bóng của mặt trời/trăng | Thấp 1024, PCF, 6 lần/giây; Vừa 2048 PCFSoft 15/giây; Cao 2048 PCFSoft 24/giây; Tối đa 4096 mỗi khung | Phần GPU của lần vẽ lại bóng không tách được khỏi nhiễu; tam giác bóng 150k (save mới, Thấp), 346k (dựng hết, Thấp), 474k (dựng hết, Cao) | Bóng đổ của nhà, cây | **Giữ** cách cập nhật thưa. **Thay** vật đổ bóng: nhà dựng hết có 44 mesh đổ bóng, cần một bản bóng nhẹ như tán cây ở L4b |
| Vật thay thế đổ bóng cho mặt đất và bát đá (layer 1) | mọi mức | 2 lượt vẽ | Bóng mép đảo | **Giữ** |
| `casterSweep` (mức Thấp chọn vật đổ bóng) | Thấp | mỗi 24 lần vẽ bóng | 24 vật thay vì 76 | **Giữ** |
| 2 `DirectionalLight` + 1 `HemisphereLight` | mọi mức | trong pass cảnh, chưa tách | Nắng, ánh phụ, trời | **Giữ** |
| 5 `PointLight` (trong nhà, hiên và ba đèn khác) | mọi mức, kể cả ban ngày khi cường độ 0 | trong pass cảnh, chưa tách; three.js tính cả 5 đèn cho **mọi điểm ảnh của mọi vật liệu Standard** dù cường độ 0 | Vùng sáng ấm quanh cửa, bếp lúc tối | **Thay rẻ hơn**: còn 1-2 đèn điểm (số đèn cố định để không biên dịch lại), phần còn lại là màu phát sáng + sprite quầng |
| Bản đồ môi trường PMREM từ `skyScene` (`refreshEnv`, tối đa 1 lần / 1,2 s) | mọi mức | chưa tách; mỗi lần làm mới là 6 mặt + các lượt làm mờ | Ánh trời phản xạ mờ trên vật liệu Standard | **Thay rẻ hơn**: làm mới theo bước giờ (ví dụ mỗi 0,25 giờ game) thay vì theo thời gian thật; đo chi phí một lần làm mới ở giai đoạn B |
| Sương (`scene.fog`) | mọi mức, chỉ rõ khi sương/tuyết/mưa | không đáng kể | Chiều sâu khi thời tiết xấu | **Giữ** |

## 3. Vật liệu và shader

Trong cảnh có khoảng 300 vật liệu riêng và 179 chương trình shader đã biên dịch: 65 biến thể MeshStandard,
38 ShaderMaterial, 23 MeshDepth (cho bóng), 19 MeshBasic, 6 MeshPhysical, phần còn lại của VRM.

| Công nghệ | Ở đâu | Chi phí đo được | Cho ra gì | Đề xuất |
|---|---|---|---|---|
| MeshStandard (PBR + môi trường + bóng) | phần lớn lượt vẽ của cảnh | trong pass cảnh, chưa tách; theo skill là khoản đắt nhất trên Iris Xe | Chất liệu mờ ấm | **Thay** dần: asset Blender mới dùng một vật liệu chung + atlas + AO nướng; vật nhỏ ở xa dùng Lambert ở Thấp (biên dịch sẵn lúc khởi động) |
| Texture gỗ/đá 512 px sinh bằng code + `bumpMap` | `woodMat`, `stoneMat`: nhà, cối, cầu, hàng rào, đá | chưa tách; bump tính đạo hàm trên mỗi điểm ảnh | Vân gỗ, hạt đá; nhưng vân to bị kéo giãn lộ rõ trên mái chuồng gà, mái cối xay, nhà thuyền | **Thay**: atlas nướng từ Blender; bỏ `bumpMap` ở Thấp |
| MeshPhysical có `sheen` | 5 vật liệu vải của Tomori (mũ, áo choàng, tạp dề), 6 lượt vẽ | chưa tách | Ánh nhung rất nhẹ, không thấy ở cự ly chơi | **Bỏ**: đổi sang MeshStandard |
| MToon của VRM + lượt viền | Tomori: 18 mesh, 29 lượt vẽ | chưa tách | Nhân vật toon có viền | **Giữ** (L4b đã yêu cầu không tắt viền) |
| Shader nước (2 mesh, 11 560 tam giác; nhiễu FBM, Fresnel, bọt, băng) | suối, ao, thác | chưa tách | Nước sống động | **Giữ** ở Cao; **thay rẻ hơn** ở Thấp bằng uniform giảm tầng nhiễu |
| Shader vòm trời | 1 mesh, 2 976 tam giác | chưa tách | Trời chuyển sắc, sao | **Giữ** |
| Shader mây (12 `InstancedMesh`, 372 bản) | 12 lượt vẽ | chưa tách | Mây bồng | **Thay**: gộp còn 1-2 lượt vẽ |
| Thẻ đảo xa (L4c) | 1 lượt vẽ | không tách được khỏi nhiễu (đã đo ở L4c) | 5 đảo xa | **Giữ** |
| Mạch sáng đáy đảo, vòm bảo vệ, cổ ngữ | ShaderMaterial riêng | chưa tách | Phép thuật ẩn | **Giữ** |
| Cỏ: MeshStandard vá `onBeforeCompile` (gió, tuyết), 76 000 bản | Thấp 30% × 2 lá = 45 600 tam giác; Cao 228 000 | chưa tách | Thảm cỏ | **Giữ** hình; thêm mật độ theo khoảng cách |
| Tấm lá alpha-test, 15 520 bản | Vừa trở lên | chưa tách; là vẽ chồng alpha | Lá hình sao | **Giữ** ở Vừa/Cao (L4a) |
| Sprite: 41 sprite khói/sương/lửa, 53 `SpriteMaterial` trong cảnh | mỗi sprite hiện là 1 lượt vẽ (12-20 lượt) | CPU theo lượt vẽ | Khói bếp, sương thác | **Thay**: một hệ hạt instancing |
| Hạt: mưa 1 600 đoạn, tuyết 2 600 điểm, phép 700 điểm, đom đóm 40, lá rơi 70, hạt bay 60 | theo thời tiết/mùa | mỗi loại 1 lượt vẽ | Thời tiết, phép | **Giữ** |

## 4. Lượt vẽ và hình học

| Công nghệ | Trạng thái | Chi phí đo được | Đề xuất |
|---|---|---|---|
| `foldRigid` (gộp mesh tĩnh cùng nhóm, cùng vật liệu lúc khởi động) | bật | số trước/sau nằm trong `__dao.perf.fold`, vòng này chưa ghi lại | **Giữ** |
| `freezeStatic` (không dựng lại ma trận vật đứng yên) | bật | nằm trong CPU logic | **Giữ** |
| `underCull` (L4c) | bật | -7k đến -28k tam giác ở góc nghiêng | **Giữ** |
| Cắt theo khung hình | bật cho đa số; tắt (`frustumCulled=false`) cho cỏ, tán, hạt | góc iso loại 52-68 lượt vẽ | **Giữ** |
| LOD theo mức chất lượng (mặt đất, đá, thân cây, tán, cỏ) | bật | Thấp 342k so với Cao 917k (save mới) | **Giữ**, và thêm LOD theo **khoảng cách** cho asset mới |
| Sinh vật ghép từ nhiều mesh rời | koi 40, gà 26, chim 24, hạc giấy 21, Mun khoảng 15 lượt vẽ | khoảng 125 lượt vẽ, ước khoảng 1,5 ms CPU (pass cảnh tốn khoảng 10-12 µs mỗi lượt vẽ trên máy này) | **Thay**: gộp/instancing (mục 3 của thứ tự giai đoạn B) |
| Lối sỏi: 2 715 bản × 80 tam giác | khi `paths` ≥ 3 | 217 200 tam giác | **Thay** (mục 1 của thứ tự giai đoạn B) |

## 5. Việc chạy mỗi khung trên CPU

| Việc | Chi phí đo được | Đề xuất |
|---|---|---|
| Logic game mỗi khung (`stepAgent`, `stepHens`, `stepCreatures`, `stepLife`, `stepPlaces`, `stepDepths`, `Seas`, `Magic`, thời tiết, HUD) | 1.125-1.112 ms tổng; chưa tách từng hàm | **Giữ**; tách đo nếu sau khi giảm lượt vẽ nó thành phần lớn nhất |
| Dựng lệnh pass cảnh (three.js duyệt cảnh, sắp xếp, gửi lượt vẽ) | 2,6-3,7 ms cho 250-320 lượt; 3,6-4,8 ms cho 490-590 lượt | Giảm theo lượt vẽ |
| `healStaticSlice` (dò 1/30 số vật đã đóng băng mỗi khung) | nằm trong logic | **Giữ** |
| `Auto` (tự hạ/nâng mức), `Pace` (giới hạn khung/giây), tỉ lệ render động `dyn` | không đáng kể | **Giữ** |
| `refreshEnv` | chưa tách (xem mục 2) | **Thay** nhịp làm mới |

## Tóm tắt đề xuất

- **Bỏ:** MeshPhysical/sheen; DOF ở mức Vừa.
- **Thay rẻ hơn:** 5 đèn điểm → 1-2; bloom 5 tầng → 3 tầng; sprite → hệ hạt; mây 12 → 1-2 lượt vẽ; bump và texture sinh
  bằng code → atlas nướng; nhịp làm mới môi trường; nước ở Thấp; HalfFloat ở Thấp; vật đổ bóng của nhà.
- **Giữ:** pass cảnh và màu cuối, bóng cập nhật thưa, AO/tia nắng/MSAA ở Cao, shader trời, thẻ đảo xa, MToon của Tomori,
  `foldRigid`, `freezeStatic`, `underCull`, LOD theo mức.
