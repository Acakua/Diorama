## 1. Direction and identity

### C1: Phòng thủ ban đêm đang chiếm quá nhiều chỗ trong tiến trình

- Severity: MAJOR
- Pillar / priority: Serenity / core loop
- Evidence: `design/game-brief.md` §Phạm vi v2 xác định phòng thủ AFK là một phần của game; `production/plans/GD1-experience-audit.md` nói một nửa 10 mục tiêu là về phòng thủ và dặn “Night defence | KEEP as is | AFK, no loss, cozy enough. Do not grow it.” Trong `PT-GD1-R2.md`, người chơi báo khoảng 2 giờ đảo mỗi đêm chủ yếu chờ thanh sáng chạy, dù có nút nâng vòm và tháp (`13-12-night1.jpg`, `production/qa/playtests/PT-GD1-R2.md`).
- Why it matters for the player: Phòng thủ đã thành một trụ tiến trình lớn, nhưng khoảng thời gian chơi thực tế lại ít quyết định. Điều đó kéo nhịp game khỏi việc chăm Linh và phát triển đảo.
- Smallest fix: Giữ phòng thủ ở mức AFK hiện tại; rút ngắn đoạn đêm ít tương tác hoặc để người chơi kết thúc đêm sau khi đã chuẩn bị. Không thêm lớp chiến đấu hay chuỗi nâng cấp mới.

### C2: Các hệ thống mở ra nhiều hơn khả năng giải thích của chúng

- Severity: MAJOR
- Pillar / priority: Growth / core loop
- Evidence: `production/plans/GD1-experience-audit.md` ghi nhận danh sách dự án nở lên 7 món sau lần lên cấp đầu, và nhiều hiệu ứng chỉ là con số. `PT-GD1-R2.md` cho biết lên cấp 2 cùng lúc mở cối nước, chuồng gà, cầu tàu, cột cờ, bạn mới, đơn hàng mới và thêm chỗ đơn; lên cấp 3 tiếp tục mở nhiều dự án và hiệu ứng. Ảnh `.orchestra/playtest/PT-GD1-R2/16-15-gui-don-crane.jpg` cho thấy bảng Sổ đang mở cùng lúc nhiều thông tin mục tiêu và đơn hàng.
- Why it matters for the player: Tiến trình có nhiều thứ để khám phá, nhưng các lần mở khóa dồn cụm khiến người chơi phải đọc một danh sách dài để tìm quyết định thực sự quan trọng.
- Smallest fix: Giãn các mốc mở khóa đầu game hoặc chỉ đưa dự án mới vào danh sách khi người chơi đủ khả năng cân nhắc chúng. Ưu tiên các công trình mở hoạt động mới, như vườn, chuồng và cầu tàu.

## 2. Core loop and progression

### C3: Nhiều giờ chơi đầu tiên vẫn có khoảng chờ không tạo quyết định

- Severity: MAJOR
- Pillar / priority: Serenity / core loop
- Evidence: `production/qa/playtests/PT-GD1-R1.md` ghi khoảng 5 giờ đảo chờ trà và việc; `PT-GD1-R2.md` ghi các đoạn chờ khoảng 2 giờ đảo trước khi có thể giao việc, và khoảng 2 giờ mỗi đêm gần như chỉ xem thanh sáng. Báo cáo R2 cũng ghi người chơi thử hỏi Linh nhiều lần nhưng chỉ nhận cùng một lý do “mai” dù bối cảnh thay đổi.
- Why it matters for the player: Thời gian trôi nhanh không tự tạo cảm giác tiến triển. Nếu người chơi không có quyết định mới, nhịp “xem đảo, giao việc, xem Linh làm” biến thành đợi đồng hồ.
- Smallest fix: Dùng thời lượng ngày/đêm để gom phản hồi và mốc hoàn thành rõ hơn; khi không còn việc hữu ích để giao, cho người chơi biết cụ thể điều gì đang chờ. Tránh thêm hệ thống chỉ để lấp thời gian.

### C4: Lên cấp dồn vào nửa đêm khiến nhiều thay đổi khó được cảm nhận

- Severity: MAJOR
- Pillar / priority: Growth / meaningful progression
- Evidence: `PT-GD1-R2.md` ghi lên cấp 2 lúc 03:35 ngày 2, ngay khi giao đơn và kết thúc đêm; lên cấp 3 lúc 00:03 ngày 3, ngay sau khi dựng nhà. Cả hai mốc đều kéo theo nhiều mở khóa và thông báo. Ảnh `production/qa/evidence/GD1/06-benchmark-developed-island.jpg` minh họa lợi ích của tiến trình khi công trình thực sự thay đổi cảnh đảo.
- Why it matters for the player: Người chơi có thể nhận một loạt mở khóa khi đang nhìn giao diện đêm và không thấy rõ đảo vừa đổi ra sao. Tác động của công trình và của cấp độ cũng bị nhập làm một.
- Smallest fix: Tách nhịp trao mốc cấp khỏi các sự kiện đang kết thúc, hoặc gom thông báo mở khóa vào lúc người chơi quay lại ban ngày.

### C5: Gửi đơn vẫn thiếu khoảnh khắc phản hồi nhìn thấy được

- Severity: MAJOR
- Pillar / priority: Growth / core loop
- Evidence: `PT-GD1-R2.md` ghi đã gửi ba đơn nhưng không thấy hạc giấy bay; người chơi chỉ xác nhận giao dịch qua xu HUD và nhật ký. `production/plans/GD1-experience-audit.md` cũng đánh dấu đây là phần thưởng bị che khuất. Ảnh `.orchestra/playtest/PT-GD1-R2/16-15-gui-don-crane.jpg` cho thấy trạng thái sau gửi đơn, nhưng không có hình hạc đang bay.
- Why it matters for the player: Giao đơn là hành động cốt lõi và nguồn thu chính. Khi chỉ có số xu đổi, việc làm cho Linh và các đảo khác cảm thấy như một thao tác trong bảng.
- Smallest fix: Bảo đảm hoạt ảnh hạc giấy xuất hiện trong tầm nhìn từ trạng thái gửi đơn, không bị bảng che; giữ phần thưởng xu hiện ngay như hiện tại.

## 3. Experience and onboarding

### C6: Người mới được giới thiệu quá nhiều quyết định trước khi hiểu mục tiêu gần nhất

- Severity: MAJOR
- Pillar / priority: Core loop
- Evidence: `production/plans/GD1-experience-audit.md` ghi người chơi bắt đầu với hướng dẫn 5 dòng và 3 mục tiêu, rồi gần như ngay sau đó thấy nhiều dự án bị khóa do thiếu nguyên liệu. `PT-GD1-R2.md` cho biết người chơi ngày đầu hơi bối rối khi chỉ có 10 xu trong khi nhà cần 40 xu và 12 củi (`03-02-xay-dao-tab.jpg`, `04-03-buon-ban-tab.jpg`).
- Why it matters for the player: Game nói rõ có nhiều thứ để làm, nhưng chưa luôn chỉ ra bước gần nhất có thể hoàn thành và lý do nên làm bước đó.
- Smallest fix: Đưa một mục tiêu mở đầu có thể làm ngay lên trước; giữ các lựa chọn khác nhưng làm nổi bật công trình hoặc đơn hàng khả thi đầu tiên.

### C7: “Để mai” chưa giải thích đúng vì sao hành động bị trì hoãn

- Severity: MAJOR
- Pillar / priority: Core loop / Companionship
- Evidence: `PT-GD1-R2.md` ghi lúc 09:24 sáng, khi Linh đang bận củi, người chơi vẫn nhận lý do “hết giờ rảnh”; lúc trời mưa, lý do cũng không nhắc thời tiết. Báo cáo R1 ghi việc pha thuốc ở trại không hoạt động do lệch tên hoạt động trong `Mun.step`; GD1 audit đề nghị đối chiếu `fitAct` với `Mun.step`.
- Why it matters for the player: Thông báo trì hoãn là phản hồi trực tiếp về lịch Linh. Lý do không khớp khiến lịch của cô có vẻ tùy ý và làm người chơi đoán sai khi nên thử lại.
- Smallest fix: Chỉ hiện lý do phù hợp với trạng thái đang chặn việc đó, chẳng hạn bận việc, đã đủ giới hạn việc trong ngày, đang ngủ hoặc thời tiết. Giữ kiểm tra khớp hoạt động của các việc pha thuốc.

## 4. Linh and the living world

### C8: Phản ứng của Linh sau khi xây tốt, nhưng lịch sinh hoạt vẫn dễ bị đọc như lời kể chung

- Severity: MINOR
- Pillar / priority: Companionship / Linh
- Evidence: `PT-GD1-R2.md` ghi các phản ứng cụ thể sau khi xây nhà, kho củi và cột cờ; cùng báo cáo đó cũng ghi nhật ký lặp “ngắm vườn” trước khi có vườn và một số hành động không khớp điều kiện hiện có. `production/plans/GD1-experience-audit.md` ghi các dòng nhật ký chung “Linh đang …” là điểm yếu cần cải thiện.
- Why it matters for the player: Những khoảnh khắc cụ thể là lý do Linh có vẻ đang sống trên đảo. Dòng nhật ký không đúng trạng thái làm giảm độ tin cậy của các khoảnh khắc có thật.
- Smallest fix: Ràng buộc các dòng nhật ký với công trình, nguyên liệu và hoạt động hiện có; bỏ hoặc thay câu khi điều kiện của nó chưa đúng.

## 5. UI

### C9: Màu hổ phách đang dùng cho cả giá và lợi tức, không chỉ trạng thái hoặc hành động

- Severity: MINOR
- Pillar / priority: Serenity / core loop
- Evidence: `dao-coi-nuoc.html` HEAD, CSS `#ledger .row .meta` và `#nightHud .nhGain` đặt màu `var(--glass-on)` cho giá/chi phí và phần thu được. `design/ui-taste.md` §3 quy định hổ phách nghĩa là “đang bật” hoặc “bấm ở đây”; `production/reviews/UI1-defense-1.md` cũng đã ghi nhận giá dùng màu này. Tôi không lặp lại các phát hiện về cỡ chữ vì UI1 đã bao phủ.
- Why it matters for the player: Màu nhấn mất khả năng chỉ đường khi cùng lúc tô cả trạng thái, hành động, giá và lợi tức.
- Smallest fix: Dùng màu chữ thường cho giá và lợi tức; giữ hổ phách cho tab đang chọn, hành động chính và trạng thái bật.

## 6. Visual cohesion and performance

### C10: Chi tiết lá và hoa không tạo đủ giá trị ở góc nhìn mặc định để xứng với chi phí

- Severity: MAJOR
- Pillar / priority: Visual cohesion / performance
- Evidence: `production/reviews/GD2-perf-data.md` đo khoảng 23.504 quad lá alpha-test và 224 khối hoa trên đảo mới. `dao-coi-nuoc.html` HEAD `buildTrees` tạo InstancedMesh lá; `buildGrass` tạo 41.800 blade cỏ và 224 hoa. Ảnh overview như `production/qa/evidence/GD1/06-benchmark-developed-island.jpg` cho thấy cảnh đảo được đọc qua mảng tán cây và màu tổng thể; ảnh `.orchestra/playtest/PT-GD1-R2/02-01-day1-morning.jpg` chụp từ góc rộng, nơi vi chi tiết của lá/hoa khó phân biệt.
- Why it matters for the player: Nhiều hình học alpha-test và cỏ được xử lý dù ở góc xa người chơi chủ yếu nhận silhouette, màu mùa và khối đảo. Báo cáo đo GTX 1660 SUPER ở khoảng 13,9 ms Vừa, nhưng 9,8 ms khi ẩn cỏ, lá và hoa; suy luận của báo cáo cho rằng GPU tích hợp yếu có thể xuống dưới 15 fps.
- Smallest fix: Vừa nên dùng khoảng một nửa số quad lá và hoa, bỏ lá khỏi shadow map, và giảm cỏ từ 85% hiện tại xuống khoảng 50%. Thấp có thể xuống khoảng một phần tư lá/hoa và 25–35% cỏ. Giữ số lượng và bóng lá đầy đủ ở Cao.

### C11: Địa hình trên đảo giữ độ phân giải Cao ở mọi mức chất lượng

- Severity: MAJOR
- Pillar / priority: Visual cohesion / performance
- Evidence: `dao-coi-nuoc.html` HEAD `buildTerrain` dùng `rings=240,segs=680`, tức khoảng 327.080 tam giác cho mặt đảo. `applyQ` chỉ đổi số cỏ và thông số render; `QUAL.low` và `QUAL.mid` không thay địa hình. `production/reviews/GD2-perf-data.md` ghi nhận không mức nào giảm lưới địa hình.
- Why it matters for the player: Đây là một trong các khối hình học lớn nhất của cảnh, nhưng Thấp và Vừa vẫn trả chi phí địa hình của Cao. Giảm chi tiết hoa lá riêng lẻ mà giữ nguyên mặt đảo dày đặc sẽ bỏ lỡ một phần đáng kể ngân sách GPU.
- Smallest fix: Giữ lưới hiện tại ở Cao; dùng lưới xấp xỉ một nửa số tam giác ở Vừa (ví dụ 170×480, khoảng 163.000) và một phần tư ở Thấp (120×340, khoảng 81.600). Giữ shader tạo tuyết và màu đỉnh trên cả các mức.

### C12: Vừa hiện chưa có đường giảm tải cho GPU tích hợp yếu

- Severity: MAJOR
- Pillar / priority: Serenity / performance
- Evidence: `dao-coi-nuoc.html` HEAD `QUAL.mid` đặt grass `.85`, `mp:1.6`, MSAA 2, AO/DOF bật và 12 shafts; `applyQ` chỉ giảm grass. Lá không frustum-cull và có `castShadow`/`receiveShadow` theo `production/reviews/GD2-perf-data.md`; lá được vẽ lại vào shadow map. Báo cáo đo 13,9 ms ở Vừa trên GTX 1660 SUPER và dự đoán 70–110 ms trên GPU tích hợp yếu là ước tính, không phải phép đo thiết bị tích hợp.
- Why it matters for the player: Vừa giữ gần như toàn bộ foliage, bóng và hiệu ứng hậu kỳ. Bằng chứng hiện có không xác nhận chính xác tốc độ trên GPU tích hợp, nhưng cấu hình hiện tại không có cơ chế giảm tải đáng kể cho loại máy đó.
- Smallest fix: Ưu tiên một thay đổi có tác động lớn: tắt `castShadow` của lá ở Vừa và Thấp, đồng thời hạ foliage theo mức như C10. Nếu Vừa vẫn chậm sau đó, giảm các hiệu ứng hậu kỳ nặng ở Vừa trước khi hạ chất lượng Cao. Đây là thay đổi nhỏ nhất giữ nguyên hình ảnh ở Cao; tránh tái tạo địa hình mỗi khung hình.

## Những điểm tốt cần giữ

- Khung diorama, ánh sáng theo giờ và mùa tạo được cảnh có thể ngắm; ảnh đảo phát triển ở `production/qa/evidence/GD1/06-benchmark-developed-island.jpg` là chuẩn hình ảnh tốt.
- Linh tự sinh hoạt và có phản ứng cụ thể với nhà, kho và công trình mới; `PT-GD1-R2.md` ghi người chơi muốn tiếp tục vì các chi tiết đó.
- Đơn hạc giấy và trao đổi củi lấy xu tạo lựa chọn kinh tế dễ hiểu, có thể mở rộng từ kho ban đầu.
- Công trình mở hoạt động mới là tiến trình có ý nghĩa hơn tăng chỉ số đơn thuần; GD1 audit đánh giá vườn, chuồng và cầu tàu là lựa chọn đáng giữ.
- Sổ chia thông tin theo tab và bảng có phong cách kính tối nhất quán với art bible.

OPEN BLOCKER: 0
OPEN MAJOR: 11
OPEN MINOR: 1
VERDICT: CONTINUE