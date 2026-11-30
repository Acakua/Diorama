### C1: Phòng thủ ban đêm đang chiếm quá nhiều chỗ trong tiến trình
- **DOWNGRADE — MAJOR → MINOR**
- **Evidence:** `production/qa/evidence/GD2-N1-check.md` ghi nút “Ngủ tới sáng” đưa đêm đã chuẩn bị lên tốc độ 30×; đêm kết thúc sau 7,75 giây thực. Nếu người chơi đổi tốc độ sang 6× trong lúc ngủ, tốc độ đó được giữ lại lúc bình minh.
- **Why it matters for the player:** Thay đổi này giải quyết khoảng chờ ban đêm đã nêu trong finding. Báo cáo ban đầu vẫn ghi một số khoảng ban ngày ít quyết định, nhưng phần đó thuộc C3.
- **Smallest fix:** Chưa cần sửa riêng; đánh giá thời gian rảnh ban ngày cùng C3.

### C2: Các hệ thống mở ra nhiều hơn khả năng giải thích của chúng
- **AGREE**
- **Evidence:** Commit `29e2568` thu gọn danh sách nâng cấp còn nhà và hai lựa chọn, phần còn lại được gấp lại.
- **Why it matters for the player:** Đây là phản hồi trực tiếp với tình trạng nhiều công trình cùng xuất hiện trước khi người chơi biết nên chọn gì.
- **Smallest fix:** Không cần sửa thêm theo bằng chứng hiện có. Ảnh `GD2-U1-level2.jpg` được viện dẫn trong defense; tôi chưa xác minh được ảnh này trong thư mục bằng chứng hiện có.

### C3: Nhiều giờ chơi đầu tiên vẫn có khoảng chờ không tạo quyết định
- **MAINTAIN — MAJOR**
- **Evidence:** `production/qa/playtests/PT-GD1-R2.md` ghi khoảng chờ ban ngày và buổi tối còn dài; báo cáo `GD2-N1-check.md` chỉ kiểm tra rút ngắn ban đêm. Playtest PT-GD2-R3 vẫn đang chạy theo defense.
- **Why it matters for the player:** Nút ngủ giúp người chơi bỏ qua đêm nhanh hơn, nhưng chưa giải quyết thời gian chờ ban ngày mà playtest đã ghi nhận. Đây vẫn là vấn đề nhịp chơi của core loop.
- **Smallest fix:** Chờ kết quả playtest R3 để xác định phần chờ ban ngày còn xảy ra ra sao; không thêm hệ thống chỉ để lấp thời gian.

### C4: Lần cấp độ dẫn vào nửa đêm khiến nhiều thay đổi khó được cảm nhận
- **AGREE**
- **Evidence:** `production/qa/evidence/GD2-N1-check.md` ghi các lần lên cấp được giữ lại đến sau bình minh; thứ tự toast là bình minh rồi cấp 2 và cấp 3.
- **Why it matters for the player:** Người chơi có thể thấy thay đổi mở khóa trong ngữ cảnh ban ngày, thay vì bị gộp vào chuỗi sự kiện ban đêm.
- **Smallest fix:** Không cần sửa thêm theo bằng chứng hiện có.

### C5: Gửi đơn vẫn thiếu khoảnh khắc phản hồi nhìn thấy được
- **AGREE**
- **Evidence:** Defense viện dẫn commit `636bba2` và ảnh `GD1-R8-day-late.jpg`, `GD1-R8-night.jpg`. Đây là bằng chứng phù hợp với thay đổi cần kiểm tra: hạc giấy rời đảo sau khi gửi đơn. Tôi chưa xem trực tiếp được các ảnh này trong lượt đối chiếu.
- **Why it matters for the player:** Nếu cảnh hạc bay xuất hiện trong tầm nhìn sau khi gửi, hành động có phản hồi trực quan thay vì chỉ được xác nhận bằng xu và nhật ký.
- **Smallest fix:** Không cần sửa thêm nếu ảnh GD1-R8 xác nhận hạc bay rõ trong cảnh gửi đơn.

### C6: Người mới được giới thiệu quá nhiều quyết định trước khi hiểu mục tiêu gần nhất
- **AGREE**
- **Evidence:** Commit `29e2568` ghim nhà và hai lựa chọn, gấp các mục còn lại. Defense viện dẫn `GD2-U1-level2.jpg`; ảnh chưa có trong thư mục bằng chứng tôi kiểm tra.
- **Why it matters for the player:** Danh sách ban đầu bớt dồn dập hơn, trong khi vẫn để lại lựa chọn tiến trình gần.
- **Smallest fix:** Không cần sửa thêm theo bằng chứng hiện có.

### C7: “Để mai” chưa giải thích đúng vì sao hành động bị trì hoãn
- **AGREE**
- **Evidence:** `production/qa/evidence/GD1-R7b-mun-state.md` kiểm tra ba trường hợp: Linh bận, mọi khung giờ khả dụng đã kín, và tình huống nhân tạo có khung giờ trống. Mỗi trường hợp cho lý do khác nhau.
- **Why it matters for the player:** Thông báo nêu lý do trì hoãn phù hợp hơn với trạng thái được kiểm tra.
- **Smallest fix:** Không cần sửa thêm theo bằng chứng hiện có. Đây là kiểm tra trạng thái có chèn dữ liệu, không tự nó chứng minh toàn bộ hành trình chơi bình thường.

### C8: Phản ứng của Linh sau khi xây tốt, nhưng nhật ký vẫn dễ dùng câu chung
- **MAINTAIN — MINOR**
- **Evidence:** `production/qa/playtests/PT-GD1-R2.md` vẫn ghi các dòng nhật ký chung hoặc không khớp trạng thái; defense cũng nói C8 còn mở.
- **Why it matters for the player:** Nhật ký là cách người chơi nhận biết Linh có để ý tới hòn đảo và những gì cô ấy làm. Câu không đúng ngữ cảnh làm giảm độ tin cậy của khoảnh khắc đó.
- **Smallest fix:** Ràng buộc từng dòng nhật ký với công trình, hoạt động và điều kiện đang có; bỏ câu nếu điều kiện không đúng.

### C9: Màu hổ phách đang dùng cho giá và lượng thu được
- **AGREE**
- **Evidence:** Defense viện dẫn commit `9c8e595`; trong mã hiện tại, `.row .meta` dùng `var(--ink)` và phần ghi chú giá không còn dùng màu hổ phách. `GD1-UI1` cũng được viện dẫn để kiểm cỡ chữ và bố cục ở hai kích thước.
- **Why it matters for the player:** Giá và số liệu không còn mang cùng tín hiệu màu với trạng thái bật hoặc hành động chính.
- **Smallest fix:** Không cần sửa thêm theo bằng chứng hiện có.

### C10: Lá và hoa nhiều chi tiết hơn mức cần thiết so với chi phí
- **AGREE**
- **Evidence:** `production/reviews/GD2-perf-data.md` ghi sau GD2-P1, số lá giảm còn một nửa ở Vừa và một phần tư ở Thấp; thời gian đo trên GTX 1660 SUPER ở Vừa giảm từ 13,9 ms xuống 6,8 ms. Báo cáo cũng nói hình dáng tán cây vẫn được giữ trong ảnh so sánh.
- **Why it matters for the player:** Mật độ foliage giảm theo mức chất lượng và phép đo trên máy được thử cho thấy cải thiện rõ.
- **Smallest fix:** Không cần sửa thêm theo bằng chứng hiện có. Số đo SwiftShader là trên renderer phần mềm, không chứng minh hiệu năng thực tế trên GPU tích hợp.

### C11: Địa hình vẫn giữ độ phân giải Cao ở mọi mức chất lượng
- **MAINTAIN — MAJOR**
- **Evidence:** `production/reviews/GD2-perf-data.md` ghi ở Thấp vẫn còn khoảng 1 triệu tam giác tổng cảnh và địa hình mặt đảo giữ 327.080 tam giác. Defense xác nhận đây là bước tiếp theo chưa thực hiện.
- **Why it matters for the player:** Các mức Thấp và Vừa đã giảm foliage, nhưng chi phí hình học địa hình vẫn cố định.
- **Smallest fix:** Đo và giảm độ phân giải địa hình ở Thấp/Vừa, rồi so sánh ảnh để đảm bảo đường viền đảo vẫn đạt chuẩn hình ảnh.

### C12: Vừa chưa có đường giảm tải cho GPU tích hợp yếu
- **AGREE**
- **Evidence:** Commit `0371f17` giảm lá ở Vừa và Thấp, tắt bóng lá; dữ liệu sau thay đổi cho thấy Vừa giảm từ 13,9 xuống 6,8 ms trên GTX 1660 SUPER. Báo cáo ghi rõ SwiftShader chỉ là thiết bị thay thế phần mềm, không phải phép đo GPU tích hợp.
- **Why it matters for the player:** Cấu hình Vừa hiện có các thay đổi giảm tải cụ thể. Tuy vậy, dữ liệu chưa chứng minh hiệu năng trên phần cứng tích hợp yếu.
- **Smallest fix:** Không cần mở lại finding như một thiếu sót đã xác nhận; dùng phép đo GPU yếu thực nếu muốn khẳng định mức hiệu năng đó.

## Finding mới

Không có finding mới đủ bằng chứng để báo cáo trong lượt này.

## Những điểm tốt cần giữ

- Khung diorama và ánh sáng theo thời gian vẫn là nền tảng hình ảnh tốt.
- Linh có các phản ứng cụ thể với công trình và nhịp sinh hoạt.
- Việc gửi đơn có phản hồi hạc giấy theo bằng chứng được defense viện dẫn.
- Công trình mở hoạt động mới là dạng tiến trình có ý nghĩa; giữ độ nổi bật của các lựa chọn này.
- Việc gấp danh sách nâng cấp giảm lượng thông tin ban đầu mà không cần thêm hệ thống.

OPEN BLOCKER: 0
OPEN MAJOR: 2
OPEN MINOR: 1
VERDICT: CONTINUE