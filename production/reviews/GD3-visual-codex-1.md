## Nhận định

Đảo nhìn **khá thống nhất từ xa**, nhưng cận cảnh lộ rõ độ lệch giữa cảnh nền thủ công, giàu chi tiết và nhân vật anime có bề mặt sạch, hình khối đơn giản hơn. Theo tiêu chí art bible §8: màu theo mùa và giờ nhìn chung có chủ ý; độ nổi nhân vật ở tầm gần/tầm trung và khả năng đọc chi tiết ban đêm chưa đạt. Ảnh tĩnh không đủ để chấm chuyển động, hiệu ứng theo thời gian hay độ rõ trong mọi trạng thái thời tiết.

## Các điểm lệch, nặng trước

1. **Đảo bị sập tối vào ban đêm — ảnh `04-s0-h22`, `07-s1-h22`, `10-s2-h22`, `13-s3-h22`.**  
   Cỏ, cây và phần lớn đảo thành một mảng gần đen; nhà và sinh vật khó đọc. Điều này trái với §1, §3 và tiêu chí §8(a,b,d): đêm cần giữ xanh lam sâu nhưng còn chi tiết. Art bible nêu `env` ban đêm khoảng `0.78`, song ảnh cho thấy phần đảo vẫn thiếu độ tách khối. **Sửa nhỏ:** trong `applyTime` (quanh `STOPS`), nâng nhẹ `env` hoặc `fill` riêng cho đêm; kiểm tra lại tỷ lệ với ánh trăng và giữ đèn cửa sổ/đèn đường làm điểm ấm.

2. **Tomori chưa hòa vào chất liệu và bảng màu của đảo — ảnh `final-front-close.jpg`, `merged-mid.jpg`; ở ảnh toàn cảnh như `02-s0-h10` cô quá nhỏ để nhận diện.**  
   Cận cảnh cho thấy nhân vật VRoid toon có bề mặt phẳng, viền và màu sạch hơn hẳn nền cỏ, gỗ và đá nhiều texture; ánh tím quanh phép thuật càng làm cô giống một lớp asset riêng. Ở tầm trung cô dễ lẫn vào cảnh, còn tầm toàn đảo hầu như không đọc được. Điều này chạm §5 và §8(a,d), vốn yêu cầu chất toon dịu, viền ấm mảnh và nhân vật tách nền ở tầm cận lẫn tầm trung. **Sửa nhỏ:** trong `styleLinh`, giữ viền kem ấm nhưng giảm cảm giác viền đều/nhân tạo nếu nổi quá rõ; chỉnh cardigan sáng hơn nền gỗ như art bible yêu cầu. Phần cô quá nhỏ ở góc toàn đảo chủ yếu là giới hạn khung hình, không thể giải quyết chỉ bằng chỉnh vật liệu.

3. **Tán cây mới vẫn sắc và đều hơn cỏ, nền — ảnh `02-s0-h10`, `05-s1-h10`, `08-s2-h10`, `11-s3-h10`.**  
   Các cụm tròn có nhiều lá card nhìn thành hoa văn lặp, nhất là khi đặt cạnh cỏ dày, nhuyễn và nhiều biến thiên. Cây thông lại là khối nón tối, ít chuyển sắc; ba kiểu thảm thực vật trông như được dựng theo ba mức chi tiết khác nhau. Đây là điểm cần cân bằng theo §1, §2 và §4: lá có thể thành cụm tròn mềm, nhưng tổng thể vẫn cần chất liệu tiểu cảnh thủ công. **Sửa nhỏ:** trong vật liệu và shader của `buildTrees`, hạ tương phản/độ sắc của leaf-card shell, tăng biến thiên màu giữa cụm và giảm cảm giác hoa văn lặp; cân nhắc làm mặt thông bớt đen ở ban ngày. Không cần thay hình dáng tán.

4. **Màu thu và đông nổi bật nhưng ánh chiều tối làm màu bị bùn — ảnh `09-s2-h18-6`, `12-s3-h18-6`.**  
   Màu lá thu cam đỏ hợp bảng mùa, tuyết đông cũng tạo khác biệt rõ. Nhưng lúc hoàng hôn, đảo chuyển thành nâu tím tối, khiến sắc mùa khó đọc; ban đêm hiện tượng tối nặng hơn. So với §2–3 và §8(b), chuyển sắc giờ nên giữ được màu mùa và khối đảo. **Sửa nhỏ:** tinh chỉnh điểm `STOPS` gần 18–19h trong `applyTime` để giữ thêm sáng môi trường và giảm ám bùn; không cần tăng bão hòa lá.

5. **Các góc cận lộ những vật liệu/chi tiết giản lược cạnh nền quá dày — ảnh `14-view-house`, `15-view-garden`, `16-view-dock`, `17-view-coop`.**  
   Cỏ phủ dày và có texture mạnh; dây rào mảnh, mặt sân tuyết gần như trống, bến gỗ và chuồng có các khối đơn giản. Chênh lệch này làm một số khu vực giống placeholder hơn là cùng một mô hình hoàn thiện. Nó ảnh hưởng §4 và tiêu chí §8(c). **Sửa nhỏ:** ưu tiên chỉnh màu và độ dày cỏ ở sát khu chức năng trong `buildGrass`; với góc bến/chuồng, thống nhất màu gỗ và độ nhám các vật liệu hiện có thay vì thêm chi tiết mới.

6. **Tuyết còn trên sân hè ở ảnh `14-view-house` là artefact của thử mùa; có thể xuất hiện thoáng qua trong lượt chơi bình thường khi tuyết vừa ngừng.**  
   `Sea.apply` đổi mùa và `Sea.step` đặt tuyết về tan khi không còn mùa đông hay tuyết đang rơi; `U.snow` được `damp` về 0 với tốc độ `0.05`. Vì vậy, lớp tuyết **không biến mất tức thì** sau khi nhảy mùa debug. Mùa bình thường kéo dài một tuần game, nên người chơi không thường xuyên thấy tuyết tồn tại lâu trong hè; tuyết tan sau thời tiết tuyết vẫn có thể lưu lại một đoạn ngắn. Đây là chuyển tiếp được mã hỗ trợ, không phải bằng chứng lỗi theo mùa. Nếu muốn kiểm tra trạng thái hè ổn định, cần chờ uniform tuyết tan hết.  
   Dù vậy, ảnh `14` có tuyết phủ rộng làm khu hè trông sai mùa; caveat của người giao việc phù hợp với mã. **Sửa nhỏ nếu muốn giảm vết chuyển mùa:** tăng tốc độ tan của `U.snow` trong `Sea.step`, hoặc giữ nguyên vì chuyển tiếp tan chậm hợp lý về hình ảnh.

7. **UI và cảnh không xung đột mạnh — ảnh `02`–`13`, `merged-mid.jpg`.**  
   HUD dùng nền kính tối và chữ sáng, đọc được trên trời sáng lẫn tối; bảng Sổ của Mun có cấu trúc riêng. Màu hổ phách trong UI cũng không lấn át bảng màu cảnh. So với §7 và §8(g), đây là phần thống nhất tốt. Chưa thấy bằng chứng trong ảnh rằng các bảng chồng lên nhau gây hòa lẫn; không đề xuất thay đổi.

## Nên giữ

- Bố cục đảo từ xa: nhà, sân, suối và cây tạo được một mô hình diorama đọc nhanh.
- Màu lá thu và cảnh tuyết đông tạo khác biệt mùa rõ ràng.
- Đèn ấm trên đảo có tiềm năng làm điểm nhìn ban đêm; nên cải thiện độ sáng vùng tối xung quanh thay vì làm đèn chói hơn.
- Hướng tạo tán cây thành cụm tròn mềm tốt hơn phiên bản đa diện nhựa đã ghi trong ghi chú review.
- HUD kính tối và bố cục tổng thể ăn nhập với cảnh, giữ được tính đọc rõ.

## Xếp hạng sửa đề xuất

1. **[code] S —** Nâng độ đọc khối đảo ban đêm trong `applyTime`: tăng nhẹ fill/`env` tại các điểm đêm, soát lại cả bốn mùa.
2. **[code] M —** Cân bằng độ chi tiết cây–cỏ trong `buildTrees`: giảm độ gắt và tính lặp của leaf-card shell; kiểm tra tương phản thông.
3. **[art] M —** Đưa Tomori gần hơn với bảng màu và chất liệu cảnh theo §5; ưu tiên tách cô khỏi nền ở góc trung/cận.
4. **[code] S —** Giữ màu mùa dễ đọc lúc chạng vạng bằng chỉnh nhỏ các điểm `STOPS` trong `applyTime`.
5. **[code] S —** Giảm tuyết sót sau khi đổi mùa bằng chỉnh tốc độ tan ở `Sea.step`, nếu muốn chuyển mùa debug gọn hơn.
6. **[code] M —** Giảm độ lấn của cỏ sát các khu chức năng trong `buildGrass` để sân, vườn, bến và chuồng cùng đọc như một tiểu cảnh hoàn thiện.
7. **[art] S —** Đánh giá lại framing mặc định nếu muốn Tomori có thể nhận ra ở góc toàn đảo; ảnh hiện tại cho thấy giới hạn kích thước nhân vật trên màn hình, không phải lỗi màu riêng.