# L4d / B10: tự chấm (khắt khe)

Người chấm: Vector (phiên B10; không có Gemini). Chấm trên 51 tờ `compare-*.jpg`, `outline-on-off-14-22-30.png` và các số trong `perf.md`, `measures.json`, `lod-sweep.json`.
Lăng kính: art bible mục 8 (tiểu cảnh thủ công ấm áp, Thấp không xấu đi, đúng bảng màu) và game-kit mục 5 "bằng chứng trung thực".
Phần 1 là vòng ngân sách: đích là **hình không đổi**, nên điểm "mới" tốt nhất chỉ bằng điểm "cũ". Phần 2 là sửa lỗi nên được phép lên điểm.
Điểm "cũ" là tôi chấm lại bản trước B10 trên chính các ảnh `BEFORE`. Mọi ảnh là ảnh tĩnh; **chưa xem video nào**.

## Đích số
| tiêu chí | kết quả |
|---|---|
| Thấp, dựng hết, góc mặc định, `perfReport(['low']).calls` ≤ 150 (khung có vẽ bóng) | **122** (trước 197). Đạt, dư 28 |
| save mới | 77 (trước 125) |
| đủ bạn đảo | 126 (trước 199) |
| các giờ 6h/19h/22h, quang và mưa, đủ bạn đảo | 124–134 (trước 189–209) |
| smoke | PASS, console sạch |
| `check-page` | `0 failed` |

Ngoại lệ đã thấy: một khung 157 lượt vẽ trong 45 giây chạy 30× (không rõ sự kiện nào). Tôi coi đích là đạt ở trạng thái brief nêu, **không** coi là "không bao giờ quá 150".

## Điểm, phần 1 (hình phải giữ nguyên)

| nhóm | cũ | mới | vì sao |
|---|---|---|---|
| góc mặc định và góc rộng, Thấp và Cao, ba trạng thái | 8,2 | 8,3 | Không phân biệt được ngoài hai thứ cố ý của phần 2: mây không còn nằm sau chóp tháp, và ban đêm thấy đảo xa. |
| đạo cụ và công trình nhỏ đã gập (vườn, bến, cầu, chuồng, cối xay, kho củi, vòng đá, bánh xe; Cao và Thấp) | 7,5 | 7,5 | Cùng đỉnh, cùng vật liệu. Cặp ảnh bật/tắt `Fold` trên trang đứng yên chỉ khác ở vật đang động. Mái cầu lúc đang mờ vẫn đúng. |
| nhà (kính, sắt, gỗ lẻ) | 7,8 | 7,8 | Không đổi ở 12h, 22h, mùa đông. |
| đồng cỏ + hoạt cảnh reveal | 7,0 | 7,0 | Reveal vườn và đồng cỏ ở 1,1 s / 1,3 s / lúc yên giống bản cũ (quầng tím, hạt, hạc). |
| Tomori cận cảnh (mũ, áo, tạp dề, váy) | 8,0 | 8,0 | Sáu góc quanh người ở Cao và Thấp: nỉ còn vân dệt, khoá bạc còn ánh kim, dây và túi đúng màu, miếng vá đúng chỗ. Quầng đầu đũa giống cũ. |
| Tomori ở xa (viền tắt) | 8,0 | 8,0 | Bật/tắt viền ở 14–30 đơn vị không tạo khác biệt lớn hơn hai khung liên tiếp. Chưa xem lúc viền bật lại khi zoom vào. |
| thông | 7,5 | 7,5 | Không đổi ở ảnh tĩnh, Cao và Thấp. **Chưa xem** đung đưa trong gió: hướng nghiêng của từng cây nay tính từ attribute. |
| tinh thể đáy đảo | 6,5 | 6,5 | Không đổi ở ảnh ban ngày. Chưa chụp nhịp đập ban đêm. |

## Điểm, phần 2

| mục | cũ | mới | vì sao |
|---|---|---|---|
| 1. ba trụ rune | 5,5 | 7,0 | Ba trụ nay quay ba bộ rune khác nhau về cùng một phía. Trừ: dây thường xuân và mũ trụ quay theo nên ba trụ vẫn cùng một dáng, chỉ khác chữ. |
| 3. nón tháp mùa đông | 6,0 | 7,5 | Nón phủ tuyết, vẫn thấy từng hàng ngói, hợp với mái nhà. Trừ: phủ đều tay quá, không có vệt ngói lộ hay tuyết dồn ở diềm; mất điểm tương phản tối duy nhất của cảnh đông (Gemini từng coi nó "hợp lý về vật lý"). |
| 4. mây và chóp tháp | 6,0 | 7,5 | Trăng lưỡi liềm đứng trên nền trời ở góc mở trang, cả 12h, 22h, đông. Trừ: chỉ bảo đảm cho góc mở trang; góc khác mây vẫn có thể che. |
| 5. đảo xa ban đêm | 4,0 | 6,5 | Đọc được hình đảo, thác, cây. Trừ: viền sáng trên các chóp nhọn thành vạch chéo mảnh, và dọc mép cỏ thành nét đứt; nhìn gần giống nét vẽ hơn là ánh trăng. |
| 6. koi | 5,5 | 7,0 | Không còn con nào chồng lên con nào trong 30 giây đo (trước: 83 % số khung). Trừ: cá đổi bên rẽ nhiều hơn hẳn; ở ao 8 con có thể trông bồn chồn. Phải xem video mới chấm được. |
| 7. salamander | 5,0 | 7,0 | Màu than hồng, đốm đọc được, hết quầng trắng. Trừ: ảnh của tôi chụp chật, không đúng góc ảnh B6. |
| 8. đèn lồng suối | 5,0 | 7,0 | Ban ngày là giấy vàng ấm với hai đai kem; ban đêm sáng như cũ. Trừ: màu giấy do tôi chọn (`#e8be85` xấp xỉ), chưa ai duyệt theo bảng màu. |
| 9. lá trong bóng nhà | 6,5 | 7,0 | Lá sát tường khuất nắng tối đi. Trừ: chỉ nhà và tháp đổ bóng lên lá; tia lửa phép (tự phát sáng) không đổi, đúng ra cũng không nên đổi. |
| 10. LOD nhảy cấp | 6,0 | 6,5 | Mỗi lần zoom còn nhiều nhất 5 vật đổi cùng lúc (trước 16), và lảng vảng quanh ngưỡng không còn lật qua lại. Trừ: từng vật vẫn nhảy; không có chuyển mờ. |

## Còn lại, theo mức ảnh hưởng tới người chơi

**P1:** không thấy.

**P2**
1. `Fold` chép lại đỉnh mất tới 27 ms (riêng lưới trim sheet 13 ms) mỗi khi có nguồn mới: 22 lần trong vài giây đầu sau khi mở trang, rồi mỗi lần mua bậc mới. Trên Iris Xe có thể thành một nhịp khựng thấy được. Hướng sửa: chép nối thêm thay vì chép lại cả lưới.
2. Koi: nhịp lượn chưa được xem bằng mắt (0,57 lần đổi bên mỗi con mỗi giây).
3. Viền đêm của đảo xa hơi cứng ở chóp nhọn và mép cỏ.
4. Tuyết trên nón tháp phủ đều; nên có vệt lộ ngói.
5. LOD vẫn nhảy theo từng vật.
6. Việc C chưa trọn: 6 mesh nhỏ của nhà còn riêng, mỗi cái một vật liệu.
7. `Magic.pts` vẫn là một lượt vẽ gần như thường trực.
8. Tinh thể lục lam ở đáy đảo mất hoạt cảnh co giãn riêng khi mở bậc 2 của lòng đảo.
9. Khung 157 lượt vẽ chưa rõ nguyên nhân.

## Đang tốt, đừng đụng
- Bộ ảnh góc mặc định ở cả ba trạng thái: giữ nguyên bố cục và màu của B1–B9.
- Vật liệu trim sheet dùng chung: `Fold` dựa vào việc mọi đạo cụ dùng **đúng một** instance vật liệu. Tạo thêm vật liệu riêng cho một đạo cụ là mất lượt gập của nó.
- Cách đạo cụ giữ bậc và LOD bằng đoạn chỉ số (`art.show`): `Fold` đọc thẳng từ đó.
- Quy ước của three: chỉ `visible === false` mới là ẩn. Sprite đầu đũa được gán `visible = undefined` và vẫn phải hiện; tôi đã vấp chỗ này một lần trong vòng (quầng đầu đũa biến mất, thấy nhờ ảnh so sánh) và đã sửa.

## Bằng chứng: lối tắt đã dùng và điều nó không chứng minh
- Mọi trạng thái "dựng hết" và "đủ bạn đảo" là `GrowArt.apply` xem trước trên save mới, không phải đảo chơi tới đó. Bản xem trước không bền: hai lần trong lúc chụp, bến và bạn đảo tự về bậc đã lưu (thấy ở cả trang trước B10),
  nên `tiers.js` được chạy lại trước mỗi ảnh và mỗi phép đo.
- Giờ, mùa, thời tiết đặt bằng `setHour`, `seaWant`, `wxWant`; reveal bằng `revealTest`; Tomori được đưa tới vòng đá bằng `goto('practice')` + `settle` rồi giữ trang đứng yên để chụp.
- Ảnh koi, salamander, lá rơi dùng trạng thái ép (vị trí cá theo thời gian thật; salamander đặt góc trên vòng; 70 chiếc lá xếp thành hai hàng cạnh nhà).
- Ngưỡng viền chọn bằng đếm điểm ảnh khác nhau, không bằng mắt người trên màn hình thật.
- Tất cả đo trên GTX 1660 SUPER. Không có gì ở đây chứng minh khung hình trên Iris Xe tốt lên; nó chỉ chứng minh số lệnh vẽ giảm.
