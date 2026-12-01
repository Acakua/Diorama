## Phê bình AD4

1. **Khung mặc định, ngày — `02-spring-10-default.jpg`, `06-summer-10-default.jpg`, `10-autumn-10-default.jpg`, `16-winter-10-default.jpg` | P1.** Đảo có dáng diorama rõ, nhưng Tomori chỉ là một chấm khoảng 20 px; ở góc mặc định khó nhận ra nhân vật mà art bible muốn làm điểm neo. **Đề xuất:** thử giảm `startDist` từ `67` xuống khoảng `54–58`, giữ `fov: 26°` và góc nhìn hiện tại. Soát lại để toàn đảo vẫn nằm gọn trong khung.

2. **Cận Tomori — `14-autumn-10-tomori-follow-clear.jpg`, `15-autumn-10-ledger-open.jpg` | P1.** Ở shot 14, mũ mận, áo sáng và váy tím giúp Tomori tách khỏi nền cỏ; bộ đồ cũng hợp với phép tím của đảo. Nhưng vòng phép chiếm diện tích lớn quanh người, còn shot 15 có một quả cầu tím trong suốt phủ lên cả nhân vật và lều, trông như khiên khoa học viễn tưởng hơn phép đời thường. **Đề xuất:** giảm độ phủ và độ sáng của lớp cầu trong `Place.ward`/shader liên quan; giữ tím làm điểm nhấn quanh chân hoặc tay, tránh một mặt cầu lớn che hình nhân vật. Shot 15 là trạng thái sổ mở, nên không dùng nó để đánh giá độ nhận diện ở khung mặc định.

3. **Hoàng hôn — `05-spring-1836-default.jpg`, `12-autumn-1836-default.jpg` | P1.** Hai cảnh tối đến mức phần lớn mặt đất, lều và nhân vật chìm vào vùng tối; shot 05 đặc biệt khó đọc, còn shot 12 chỉ thấy được vài đốm đèn. Màu trời hồng/tím tạo chuyển giờ, nhưng chưa giữ được độ rõ cần cho một tranh sống. **Đề xuất:** nâng `env` quanh `18.6h` từ mức hiện tại khoảng `.64` lên `.72–.76`; thêm fill xanh tím nhẹ, không nâng đèn ấm đến mức làm mất cảm giác chiều. Ngưỡng `fireOn` hiện tại `hour>18.7` cũng khiến cảnh 18:36 chưa có lửa trại rõ — cần art owner cân nhắc cùng người phụ trách logic.

4. **Ban đêm — `09-summer-22-default.jpg`, `13-autumn-22-house.jpg`, `18-winter-22-default.jpg` | P1.** Đêm hè và thu tối sâu: ở shot 13, lều và cây gần như hòa vào nền; shot 09 còn đọc được đường đất nhờ ánh sáng nền, còn shot 18 mùa đông sáng hơn nhờ tuyết. Đèn lửa ấm có mặt nhưng diện tích nhỏ, chưa cân được mảng tối. **Đề xuất:** giữ `env` ban đêm tối thiểu `.78` như art bible; tăng fill trăng nhẹ trên vùng trung cảnh, giữ `inLight`/`porch` ở `#ffb066` và không tăng độ sáng toàn cảnh. Đánh giá này chỉ dựa trên các góc máy trong ảnh; chưa thấy trạng thái khác của đêm.

5. **Tán lá và cỏ — các ảnh mặc định và `03-spring-10-house.jpg`, `04-spring-10-garden.jpg`, `17-winter-10-house.jpg` | P2.** Tán lá có cụm khối và màu mùa rõ, nhưng các lá dạng thẻ lớn thấy rõ ở shot 03 và 07, tạo cảm giác phẳng, khác chất liệu với cụm tán tròn. Cỏ dày, cao và tương phản mạnh quanh vùng cận khiến lều và khu sinh hoạt bị lấn. **Đề xuất:** trong `buildTrees`, giảm kích thước lá-card lớn khoảng 20–30% và tăng độ chồng lớp trong silhouette; trong `buildGrass`, giảm chiều cao/độ tương phản tại vùng camp, garden, dock và coop, giữ cỏ dày ở rìa đảo.

6. **Khu vườn — `04-spring-10-garden.jpg` | P2.** Luống đất lớn phẳng, nâu đồng nhất và gần như trống; các dây rào mảnh chia khung rất rõ nên khu vực đọc giống một ô placeholder hơn một vườn đang được chăm. **Đề xuất:** thêm biến thiên màu đất theo mảng nhỏ từ tông `#566f2c`/`#8d8439` pha đất nâu hiện có; hạ tương phản dây rào và làm cọc gỗ không đều nhẹ. Không thêm cây trồng chưa có trong trạng thái save.

7. **Khu nhà/camp — `03-spring-10-house.jpg`, `13-autumn-22-house.jpg`, `17-winter-10-house.jpg` | P2.** Lều và bếp lửa tạo được trung tâm sinh hoạt, nhưng tấm lều lớn, phẳng và kem sáng đồng đều; nền cỏ trống quanh lều khiến nó giống một đạo cụ tạm đặt. Đêm thu, lều và bếp lại chìm vào bóng tối. **Đề xuất:** dùng `cP()` quanh `#e4d8bf` với nhiễu vải rất nhẹ, giảm độ sáng mặt vải và thêm một đường nẹp/gờ vải mảnh bằng tông `#a0704c`; không thêm chi tiết mới nếu chưa có mesh hỗ trợ.

8. **Bến nước — `07-summer-10-dock.jpg` | P2.** Nước có màu và ánh phản chiếu hợp với hồ, nhưng lá tiền cảnh quá lớn che gần hết cảnh; các đường thẳng mảnh dựng đứng xuyên khung trông như đường debug hoặc dây lưới chưa hoàn thiện. **Đề xuất:** giảm kích thước lá gần camera trong `buildTrees`/cụm foliage tương ứng; kiểm tra nguồn các đường thẳng dựng đứng và ẩn chúng khỏi cảnh nếu là helper. Đây là đề xuất thẩm mỹ; ảnh không đủ để xác định chính xác object tạo đường.

9. **Chuồng gà — `08-summer-10-coop.jpg` | P2.** Vùng được gắn nhãn coop chủ yếu cho thấy cỏ cao, cọc và dây rào; trong khung này không thấy một cấu trúc chuồng đủ rõ để nhận diện. Cỏ lấn vật thể và các ô dây tạo cảm giác khu đất đang đánh dấu hơn là một góc chăn nuôi hoàn chỉnh. **Đề xuất:** giảm cỏ trong vùng coop, làm vật liệu gỗ của máng/chuồng cùng họ `woodMat` (`roughness: .85`) và tăng độ dày thị giác của các thanh gỗ hiện có. Chưa thể kết luận chuồng không tồn tại; ảnh chỉ không cho thấy nó rõ.

10. **Sân — `11-autumn-10-yard.jpg` | P2.** Mặt cỏ và đường đất tương phản vừa đủ, nhưng lều bị cắt một phần bởi bố cục và phần sân trống chiếm nhiều diện tích; các dây rào chéo tiếp tục lấn hình. **Đề xuất:** giảm tương phản rào và cỏ sát lối đi; nếu góc `viewTest yard` là chủ đích kiểm vật liệu thì dịch camera một chút để lều và điểm sinh hoạt nằm trọn hơn trong khung.

11. **Mùa đông — `16-winter-10-default.jpg`, `17-winter-10-house.jpg`, `18-winter-22-default.jpg` | P2.** Mùa đông phân biệt rõ với các mùa khác, nhưng tuyết trên mặt đất và lớp cỏ phủ tuyết cùng sáng gần trắng, làm mất chi tiết địa hình ở shot 17. Đảo xa và trời cũng nhạt, nên độ sâu giảm. **Đề xuất:** hạ màu tuyết mặt đất từ `vec3(.9,.93,.97)` về khoảng `vec3(.84,.88,.93)` và giữ cỏ phủ tuyết sáng hơn một chút; tăng tương phản nhẹ cho đảo xa bằng tông trời hiện có, không thêm màu mới.

12. **Giao diện trên cảnh — `02`, `03`, `04`, `07–09`, `11`, `13`, `17` | P3.** Kính tối và chữ kem nhìn thống nhất qua ngày đêm; tuy vậy sổ mở chiếm phần lớn chiều cao và che một mảng lớn cảnh, nhất là khi camera đang ở khu cận. **Đề xuất:** cân nhắc giảm độ rộng `#ledger` khoảng 5–8% ở khung 1600×900, giữ `--glass` và tương phản chữ như hiện tại. Không đánh giá được trạng thái UI khác ngoài ảnh đã cung cấp.

## Nên giữ

- Hình đảo tròn và phần đáy đất nâu thô ở các khung mặc định.
- Tương phản mùa rõ: hoa xuân, xanh hè, tán cam thu, mặt đảo phủ tuyết đông.
- Tông gỗ, đá và ánh lửa ấm quanh camp.
- Màu tím của phép làm dấu nhận diện Tomori.
- Kính tối và màu chữ kem của sổ Nao.

## Đề xuất cập nhật art bible

- Thêm tiêu chí mặc định: Tomori cần đọc ra là một nhân vật ở khung toàn đảo; thử `startDist: 54–58` trước khi chốt.
- Bổ sung quy tắc cho vùng cận: giảm lá-card lớn ở tiền cảnh và hạ mật độ/chiều cao cỏ quanh điểm sinh hoạt.
- Ghi rõ lớp cầu phép không được che phần lớn silhouette nhân vật; tím nên tập trung ở vòng phép hoặc điểm phát sáng nhỏ.
- Nêu ngưỡng đọc cảnh hoàng hôn: vật thể chính và lều vẫn nhận diện được ở `18:36`, không chỉ dựa vào HUD.
- Bổ sung kiểm tra cho shot khu chức năng: dock, coop, garden và yard phải cho thấy rõ vật thể đặc trưng của vùng trong ảnh kiểm tra.

STATUS: DONE  
SUMMARY: Đã xem đủ 17 ảnh AD4 theo thứ tự và đối chiếu với art bible cùng danh sách shot. Các vấn đề ưu tiên là Tomori quá nhỏ ở khung mặc định, hoàng hôn/đêm thu tối khó đọc, và một số vùng cận còn cảm giác placeholder hoặc bị lá/cỏ che.  
FILES CHANGED: Không có — review only.  
VERIFIED: Đã đọc `tools/orchestra/ART-DIRECTOR.md`, `design/art-bible.md`, `.orchestra/shots/AD4/shots.md` và mở đủ 17 ảnh JPG; không chạy lệnh kiểm tra vì không sửa mã.  
VERDICT: (a) fail — Tomori khó nhận ở khung mặc định; (b) fail — hoàng hôn tối và chưa có ảnh giông/mưa để đánh giá; (c) fail — lá-card lớn, vòng phép dạng cầu và vài vùng cận chưa đồng nhất vật liệu; (d) fail — Tomori đọc rõ ở cận, nhưng quá nhỏ ở mặc định; (e) pass — rìa và đáy đảo đọc được trong các khung toàn cảnh; (f) fail — không thấy lỗi bokeh rõ trong các ảnh, nhưng hoàng hôn quá tối; (g) pass — HUD và sổ Nao thống nhất, chữ dễ đọc trên nền kính.  
REQUESTS: Cần phối hợp người phụ trách logic để xem xét thời điểm bật lửa trại trước 18:36 nếu điều chỉnh art không đủ.  
QUESTIONS: Tạm đề xuất ưu tiên thử `startDist` 54–58; cần art owner quyết định mức zoom mặc định cân bằng giữa nhận diện Tomori và toàn cảnh đảo.  
RISKS: Đây là review ảnh tĩnh; chưa xem trang đang chạy và không thể xác minh chuyển động, chất liệu khi đổi góc, hay object tạo các đường thẳng trong shot bến nước.