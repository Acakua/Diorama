# B3 tự chấm: thông + cây non

Người chấm: Vector, thay Gemini (hết hạn mức). Chấm trên ảnh `after-*.jpg` trong thư mục này, theo art bible mục 8,
lấy độ khắt khe của `production/qa/evidence/L4d/gemini-audit-review.md` làm chuẩn.

## Điểm

| Asset | Cũ (Gemini) | Mới | Chênh | Đích |
|---|---|---|---|---|
| Thông | 4.5 | 7.0 | +2.5 | ≥ 6.0 và ≥ 7 |
| Cây non | 3 | 7.0 | +4.0 | ≥ 4.5 và ≥ 7 |

Điểm thông theo từng cảnh: góc mặc định Cao 7.5; cận Cao 7; mùa đông 7.5; 18h 7; Thấp 6.
Điểm cây non: Cao 7.5; Thấp 6.5; mùa đông 6.

**Kết luận: không còn P0/P1; cả hai tăng hơn 1,5 điểm và chạm mốc 7. Cả hai đều vừa đủ, không dư.**

## Thông

Giữ được:
- Bóng hình đọc ngay là cây lá kim nhiều tầng, không còn là chồng nón răng cưa. Ba dáng khác nhau thấy rõ ở góc mặc định.
- Khe giữa các tầng lộ thân nâu; ngọn nghiêng; tầng trong tối và lạnh, mép trên bắt sáng.
- Màu trung bình vùng thông trong ảnh cận Cao là rgb(42, 79, 49), sát `#2c4f33` (44, 79, 51).
- Chân gọn: ở góc mặc định bản cũ chìa hẳn ra ngoài mép đảo, bản mới đứng trong mép (`compare-default-max-high.jpg`).
- Mùa đông tuyết nằm trên mặt trên từng tầng, mép rủ còn xanh, không phủ trắng cả cây.

P0: không.

P1: không.

P2:
1. Nhìn rất gần (`after-pines-lowangle-high.jpg`), mỗi cành là một lưỡi rộng có sọc, nên tầng cành hơi giống cánh hoa atisô
   hay váy xếp nếp hơn là chùm lá kim. Từ góc mặc định không thấy. Sửa được bằng cách chia mỗi lưỡi thành 2–3 nhánh hẹp, tốn
   thêm khoảng 1 000 tam giác mỗi cây ở LOD0.
2. Chồi ngọn là một gai mảnh, trơ so với các tầng mập bên dưới.
3. Mức Thấp (LOD1) là các váy tầng low-poly có sọc, ngọn nón hơi mập. Hơn nón cũ nhưng chưa đẹp ngang mức Cao.
4. Mùa đông: viền xanh ở mép dưới tuyết hơi tươi so với phần còn lại của cảnh tuyết.
5. Hai cây phía sau tháp (`after-pines-right-high.jpg`) đứng trong bóng nên gần như một khối xanh đen, ít đọc được tầng.

## Cây non

Giữ được:
- Không còn hai đĩa xanh dẹt trên que: giờ là một cây nhỏ có thân cong, hai cành, một đầu lá cùng họ với tán lớn và đổi màu
  theo mùa cùng chúng.
- Mùa đông trơ cành mảnh, hợp với cây lớn trụi lá phía sau.

P0: không.

P1: không.

P2:
1. Mức Thấp lá to và sẫm hơn mức Cao, mép tán hơi lởm chởm (`after-sapling-close-low.jpg`).
2. Mỗi tán vẫn là một vòm rộng dẹt, nên nhìn rất gần cây giống hai chiếc ô nhỏ hơn là chùm lá non. Vòng đầu tôi chấm 6.5 vì ba
   tán dính thành một đầu "kẹo mút"; đã tách tầng (một tán ngọn, hai tán trên hai cành thấp) và nâng cây lên.
3. Mùa đông chỉ còn ba que chẽ, không có tuyết đọng trên cành.
4. Chưa xem mùa xuân và mùa hạ.

## Kỹ thuật (so với brief)

| Yêu cầu | Kết quả |
|---|---|
| Giữ instancing, 2–3 biến thể | Đạt: 3 `InstancedMesh`, 2 cây mỗi cái |
| LOD0/LOD1, Thấp lùi một bậc | Đạt: 3 bậc, Thấp lùi một bậc |
| Tam giác thông không tăng ở Thấp | Đạt: 2 126 → 1 734 |
| Bóng dùng bản nhẹ | Đạt: lượt bóng luôn LOD2 (628 tam giác) |
| Cây non instancing, dùng chung tán L4a | Đạt |
| Thông "nằm chung bốn `InstancedMesh` với tán L4a" | Không: thông có vật liệu riêng (tuyết, sọc kim), thành 3 lượt vẽ thay vì 1 |

Cái giá: lượt vẽ cả khung tăng 4–8, tam giác ở Cao tăng khoảng 13 000. Ở Thấp tam giác giảm nhẹ.
