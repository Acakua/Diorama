# L4d P2a — tự chấm (Vector, thay Gemini)

Chấm theo art bible mục 8 trên ảnh `compare-*.jpg` trong thư mục này, xem ở cỡ đầy đủ. Tôi là người dựng nên chấm chặt tay; người điều phối nên soát lại ảnh.
Phạm vi: bốn P2 của đáy đảo (B5: 1, 2, 3, 6) và ba P2 của thông (B3: 1, 2, 3). Cách chụp và các đường tắt: xem `perf.md`.

## Điểm

| Hạng mục | Trước (B5 / B3) | Sau | Chênh |
|---|---:|---:|---:|
| Đáy đảo (mặc định, ngang, dưới lên, cận mép) | 7.0 | 7.6 | +0.6 |
| Thông, mức Cao | 7.0 | 7.5 | +0.5 |
| Thông, mức Thấp | 6.0 | 6.8 | +0.8 |

Không hạng mục nào tới 8. Không có P0/P1 mới trong ảnh đã chụp.

## Đáy đảo

| P2 của B5 | Kết quả | Bằng chứng |
|---|---|---|
| 1. Khối đá phẳng như tấm lát | Đỡ rõ: khối có vành vát bắt sáng, góc bẻ, mặt phồng, khối nhô khối lùi | `compare-rim-high.jpg`, `compare-blocks-high.jpg`, `compare-vine-high.jpg` |
| 2. Lớp thành vòng đều ("bánh tầng") | Đỡ rõ: lớp nghiêng và đứt, có đoạn đổi loại đá, trụ đá cắt ngang 2–3 lớp | `compare-side-high.jpg`, `compare-below-b-high.jpg`, `compare-far-side-high.jpg` |
| 3. Mảnh treo cùng cỡ, cùng màu, rải đều | Hết: thành cụm, cỡ và màu khác nhau, có mảnh gãy cụt, có đoạn gờ trống | `compare-side-high.jpg`, `compare-blocks-high.jpg` |
| 6. Lá dây leo là thẻ phẳng | Đỡ: lá gập theo gân, hai nửa sáng tối khác nhau, mũi rủ, mọc đôi; dây vắt qua đá | `compare-vine-high.jpg` |

Vì sao 7.6 chứ không 8:
1. Mặt khối vẫn là một mặt gần phẳng với vết nứt vẽ trong atlas; khối thật mới chỉ ở vành vát và góc bẻ. Ở `after-vine-high.jpg` khối lớn vẫn đọc là "hộp vát cạnh" hơn là đá vỡ tự nhiên.
2. Nhìn từ dưới lên, nửa dưới vẫn còn dải sáng tối đọc được là lớp, và các khối ở hai lớp cuối là những tấm lớn nằm nghiêng (`after-below-b-high.jpg`, `blender-under-after-below.jpg`). Hết "bánh tầng" ở nửa trên, chưa hết ở nửa dưới.
3. Ở cự ly rất xa (LOD2, `compare-far-side-high.jpg`) đáy đảo giờ lốm đốm hơn bản cũ có dải gọn; tôi thấy hợp với "tảng đá trôi" hơn nhưng nó kém sạch.
4. Lá vẫn là hai mảnh tứ giác góc cạnh, chỉ một mặt; rất gần vẫn thấy là hình gấp giấy. Một lá già to ở vài dây hơi quá cỡ.
5. Đệm rêu trên gờ là đĩa dẹt màu lục tươi, có chỗ trông như miếng đệm dán dưới chân khối (`after-vine-high.jpg`, góc dưới trái). Vật cũ của B5, tôi chỉ dời chỗ và bỏ những cái bị trụ đá che.
6. Dây leo nổi cách mặt đá vài phân ở chỗ khối lùi (để chắc không xuyên đá).

Cái giá: `dao-under.js` +137 587 byte (1,15 → 1,29 MB; B5 P2 9 nặng thêm), L0 +2 230 tam giác, **L1 (mức Thấp) +656 tam giác** (+0,2 % cả khung). L2 và bản bóng nhẹ đi 294.

## Thông

| P2 của B3 | Kết quả | Bằng chứng |
|---|---|---|
| 1. Cành là lưỡi rộng có sọc, tầng như cánh atisô | Đỡ rõ từ trên và ngang; từ thấp mới đỡ một phần (xem dưới) | `compare-pines-close-high.jpg`, `compare-pines-lowangle-high.jpg` |
| 2. Chồi ngọn là gai trơ | Hết: nụ thon + hai vòng chồi non | `compare-pines-top-high.jpg` |
| 3. LOD1 là váy low-poly, ngọn nón mập | Đỡ: hai váy mỗi tầng, ngọn thon; tam giác 1 734 → 1 720 | `compare-pines-close-low.jpg`, `compare-pines-top-low.jpg` |
| 4. Mùa đông viền xanh quá tươi | Đỡ ở Cao (tuyết phủ sống lá, chỉ còn mũi xanh nhỏ); ở Thấp viền xanh còn nhưng hẹp hơn | `compare-pines-close-high-winter.jpg`, `compare-pines-close-low-winter.jpg` |
| 5. Hai cây sau tháp là khối xanh đen | **Không đỡ**, hơi tối hơn (trung bình kênh lục vùng thông 59,7 → 57,2 trong ảnh đó) | `compare-pines-right-high.jpg` |

Vì sao Cao 7.5 chứ không 8:
1. Từ góc thấp (`after-pines-lowangle-high.jpg`) mỗi nhánh đọc là một chiếc lá to có gân giữa (hơi giống lá chuối hay lá cọ) hơn là chùm lá kim; hết "atisô" nhưng chưa thành lá kim thật. Muốn tới đó cần mép răng cưa, tốn thêm khoảng 12 tam giác mỗi nhánh.
2. Tầng cành mỏng hơn bản cũ: thân lộ nhiều hơn giữa các tầng khi nhìn ngang, cây kém bồng. Từ góc mặc định không thấy khác.
3. Cây tối hơn bản cũ khoảng 6 % ở ảnh cận (kênh lục 91,8 → 85,9), gần `#2c4f33` hơn nhưng kém nổi trong bóng (P2 5).
4. Mùa đông ở Cao cây gần như trắng hẳn từ góc mặc định (`compare-default-high-winter.jpg`); đẹp nhưng mất bớt nhịp xanh trắng của bản cũ.

Vì sao Thấp 6.8:
1. Hai váy mỗi tầng cho bóng hình nhiều lớp, sát với mức Cao hơn; nhưng mỗi váy là nón thẳng không có vòng giữa, nên từ góc thấp tầng trông như những chiếc đĩa mỏng xếp chồng (`after-pines-lowangle-low.jpg`).
2. Mép váy vẫn là răng cưa lớn (3–9 mũi mỗi váy).

Cái giá: `dao-pines.js` +85 271 byte; ở Cao +6 194 tam giác cho 6 cây (15 402 → 21 596). Ở Thấp −14.

## Giữ nguyên, không đụng

Atlas đáy đảo, dải đất, mạch tinh thể và điểm neo tim đá, 7 móng vuốt, môi đá dưới hai thác mảnh, rễ lớn; ba biến thể thông và dáng từng cây (số tầng, độ nghiêng, phía ngắn quay ra mép đảo), LOD2 và bản bóng của thông; toàn bộ mã trang.

## Art bible mục 8

- Bóng hình đọc được từ xa: đạt, đáy đảo lồi lõm hơn (trụ đá, mảnh treo to nhỏ); thông giữ dáng cũ.
- Bảng màu: đạt; mảnh treo thêm sắc son và xám lạnh trong họ đá ấm / đá phiến, không có màu mới ngoài bảng.
- Vật liệu vẽ tay, không nhựa: đạt ở cự ly vừa; cận cảnh mặt đá còn phẳng (mục 1 ở trên).
- Không lặp máy móc: đạt ở nửa trên đáy đảo, đạt một phần ở nửa dưới.
- Mùa và giờ: chỉ kiểm thu, đông, 12h, 18h, 22h.

## Kết luận

Bốn P2 đáy đảo và ba P2 thông được giao đều đỡ, hai cái hết hẳn (mảnh treo, chồi ngọn). Còn lại là P2 nhẹ hơn, ghi ở trên. Tôi coi P2a đạt ở mức "đánh bóng", chưa phải mức 8, chờ người điều phối soát ảnh.
