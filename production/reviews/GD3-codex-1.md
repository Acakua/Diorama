## Phạm vi và lăng kính

Đánh giá **toàn bộ game tại HEAD `530915a`**, không phải diff. Đọc brief, game-craft, GD1 audit, game-v1, tài liệu UX/concept, HANDOFF §7, code và bốn báo cáo PT-GD1-R1/R2, PT-GD2-R3/R4. Áp dụng các lăng kính `game-design-analysis` (core loop, MDA, Flow, SDT), `mechanics-review`, `economy-review`, `feedback-loop-review`, `fun-review`, `cursed-problems`, `scope-review` và intuition audit. Bằng chứng trải nghiệm đến từ các playtest; tôi không tự chạy game.

## Game thực sự chạy như thế nào

**Phút này:** Mun xem kho, chọn tối đa ba việc trong ngày, gửi đơn hạc giấy, bán đồ, nấu món, dựng hoặc nâng công trình, chọn bữa cho đêm và nhận quà mục tiêu. Linh tự chạy lịch, nên phần lớn trải nghiệm trực tiếp là quan sát kết quả, không điều khiển nhân vật. Task có các khung giờ cố định; task trễ có thể bị dời sang ngày sau. Lịch và giới hạn nằm ở `SLOTS`, `TASK`, `schedule()` và `Mun` (`dao-coi-nuoc.html:2657`, `2680`, `3716–3719`).

**Ngày:** đêm tự xử lý phòng thủ; bình minh trao tinh thể, thêm tài nguyên từ một số nâng cấp và tạo đơn mới. Ban ngày người chơi thường có hai đợt quyết định: lúc đơn/tài nguyên sẵn sàng và lúc task hoàn thành. PT-GD2-R4 ghi các khoảng chờ dài giữa những đợt này; nút tua nhanh giúp bỏ thời gian chờ nhưng không tạo thêm quyết định.

**Tuần và dài hạn:** mở công trình theo cấp đảo, nhận bạn đồng hành và thưởng mục tiêu, tích tinh thể để nâng phòng thủ. Cấp đảo tăng từ công trình, đơn đã gửi, đêm trụ vững, món đã nấu, tháp, mục tiêu và ngày sống (`Grow.points()`, `Grow.level()`, `dao-coi-nuoc.html:2950` trở đi). Những mở khóa hữu ích nhất là công trình bậc 1 đưa thêm hoạt động, đơn và công thức. Sau khi mở và nâng xong các dự án người chơi muốn, vòng lặp không có đích mới hoặc một hệ thống lựa chọn cuối game tương ứng với lời hứa “chơi trọn vẹn”.

### Core loop — game-design-analysis: Core Loop, MDA, Flow; cross-domain: Cognitive Load và Peak-End

- **Core loop tốt nhất:** dùng tài nguyên để đáp ứng đơn → nhận xu → chọn công trình mở hoạt động hoặc cải thiện sản lượng → tài nguyên mới làm được đơn/công thức khác → đêm trao tinh thể cho nhánh phòng thủ.
- **Điểm hụt:** task và lịch có nhịp riêng, đơn có nhịp riêng, xây dựng/cấp đảo có nhịp riêng. Chúng chưa luôn tạo thành một quyết định nối tiếp: nhiều lúc người chơi đã giao việc và chỉ chờ đồng hồ.
- **Peak-End:** các khoảnh khắc được playtest yêu thích là Linh chuyển vào nhà, chọn trà cho Linh trước đêm và đoạn nhật ký về đời sống của cô. Những khoảnh khắc này tạo cảm giác gắn bó thực sự. Ngược lại, camera bị kéo sát sau khi xây và phải cuộn rất xa mới thấy toàn đảo làm đỉnh điểm tiến triển bị mất; PT-GD1-R1 ghi gần hai giờ đảo thời gian cho thao tác thoát góc nhìn.
- **SDT:** tự chủ có ở lựa chọn đơn, công trình, món ăn, chuẩn bị phòng thủ; cảm giác thành thạo giảm khi task báo “để mai” mà nguyên nhân không khớp với Linh đang làm gì, hoặc khi công trình mở hoạt động mà danh sách việc không giải thích quan hệ đó. Gắn kết với Linh là điểm mạnh rõ nhất.

## Có quyết định nào thực sự quan trọng?

**Có**, nhưng phần lớn nằm ở những bước mở khóa và những tài nguyên dùng chung:

- Dùng củi cho đơn hay giữ cho công trình là đánh đổi thật. PT-GD1-R1 thấy rõ lựa chọn gửi củi lấy xu hay để dành dựng nhà.
- Chọn công trình bậc 1 có thể mở một verb, món ăn và loại đơn mới. Đây là lựa chọn progression tốt nhất, nhưng giá trị đó cần được nhìn thấy trước khi mua.
- Dùng món cho Linh hay bán lấy xu là quyết định có ý nghĩa cảm xúc và kinh tế; playtest chọn trà cho Linh dù có thể bán được 40 xu.
- Tinh thể có cạnh tranh giữa nâng tháp/vòm, mua túi 10 tinh thể giá 40 xu và một số công trình gầm đảo. Đêm thắng không làm mất kho, nên phòng thủ tạo mục tiêu chuẩn bị chứ không phải rủi ro trừng phạt.

**Quyết định yếu hoặc giả:**

- Ba slot task không đồng nghĩa ba lựa chọn chiến lược nếu chỉ có một task đang cần hoặc các task khác bị khóa bởi công trình. Khi đủ ba việc, người chơi bị khóa tới khi qua ngày; PT-GD1-R1/R2 ghi người chơi không hiểu hoặc thử lại task đã trễ.
- Các công trình chỉ tăng số liệu thường là lựa chọn “đủ tiền thì mua”, không phải đánh đổi lâu dài. Kho củi tăng sức chứa nhưng không hữu ích khi kho chưa đầy; một số bonus chiến đấu khó đánh giá vì đêm không làm mất tài nguyên.
- Chọn bữa có nghĩa tình cảm, nhưng hiệu quả vật chất cạnh tranh với bán món. Khi economy dư thừa, lựa chọn này dễ thành biểu cảm hơn là chiến lược.
- Đơn mới sinh ngẫu nhiên 1–2 món/ngày (`Orders.newDay()`, `dao-coi-nuoc.html:3823`). Nếu người chơi không thể chuẩn bị trước theo thông tin rõ ràng, lựa chọn là phản ứng với kết quả ngẫu nhiên, không phải lập kế hoạch.

## Kinh tế

| Loại | Nguồn / sink trong code |
|---|---|
| **Xu: nguồn** | Đơn hạc giấy trả `o.pay` xu khi gửi (`Orders.send`, `dao-coi-nuoc.html:3829`); thuyền chợ bán theo đơn giá cơ bản: củi 1, trứng 2, cá 3, bí 4, thuốc 7, súp 13, bánh 17, trứng chiên 11, trà 20 xu/món (`Market.P`, `4240`); quà mục tiêu; các phần thưởng khác theo trạng thái game. |
| **Xu: sink** | Công trình có giá cụ thể trong `GROW.zones`: bậc 1 từ 10 xu (đồng cỏ) đến 40 xu + 12 củi (nhà); các bậc sau từ 45 đến 260 xu, đôi khi thêm củi/tinh thể (`dao-coi-nuoc.html:2924–3013`). Mua 10 tinh thể giá 40 xu (`Market.buy`, `4249`). |
| **Tinh thể: nguồn** | Thưởng đêm thắng là `round((5 + 2 × min(số đêm, 20)) × bonus)` tinh thể (`3995`): 7 đêm đầu trước bonus khác, rồi tối đa cơ sở 45 mỗi đêm sau đêm 20. Có cơ hội 15% nhận lõi khi thắng. Quà mục tiêu cũng cấp tinh thể. |
| **Tinh thể: sink** | Nâng tháp/vòm/bùa và công trình gầm đảo. Ví dụ các tier gầm đảo giá 40, 80 và 150 tinh thể; phòng thủ có nhiều cấp, giá tăng theo cấp (`Def.cost`, khoảng `4057` trở đi). |
| **Củi: nguồn** | Task chặt củi, củi sáng từ nâng cấp, mô phỏng khi vắng mặt; kho cơ sở 18 và một số nâng cấp tăng trần (`woodMax`, `2930`, `3913–3916`). |
| **Củi: sink** | Nhà 12, vườn 6, chuồng gà 8, bến câu 10, cầu 10 và nhiều tier khác. Dùng củi cho đơn cũng tiêu thụ tài nguyên. |
| **Bí, cá, trứng, thuốc: nguồn** | Bí từ vườn/thu hoạch và mô phỏng khi vắng mặt; cá từ câu cá; trứng từ chuồng và thu nhập sáng; thuốc từ pha thuốc và các nguồn nâng cấp/simulate-away. Các công trình cổng hoạt động tương ứng (`dao-coi-nuoc.html:2970–3000`, `3918–3920`). |
| **Thực phẩm: sink** | Gửi đơn, bán chợ, nấu món (nguyên liệu bị trừ lúc xếp hàng), và chọn món dùng cho đêm. Chợ nhận tối đa 15 món/ngày cơ sở (`Market.room()`, `4239–4249`); công trình có thể tăng hạn mức. |

**Đánh giá economy-review — taps, inventories, converters, drains, traders:** loop đơn tạo converter tốt khi nguyên liệu khan và có công trình cần đúng nguyên liệu. Nhưng nếu một món bán được đều, chợ tạo nguồn xu lặp lại; 15 món/ngày cơ sở cho phép bán tối đa 300 xu/ngày nếu toàn bộ là trà ở giá cơ sở, hoặc 255 xu/ngày nếu toàn bộ là bánh cá. Đây là trần lý thuyết, không phải cam kết sản lượng: cần nguyên liệu và công trình/công thức tương ứng. Sau khi mua hết công trình người chơi quan tâm và nâng phòng thủ đủ, xu vẫn vào từ đơn/chợ/quà nhưng hầu hết sink tùy chọn đã cạn. Khi ấy xu không còn tạo quyết định.

**Feedback-loop-review:** tăng sản lượng giúp gửi thêm đơn, nhận thêm xu và mua thêm tăng sản lượng; tinh thể tăng đều theo số đêm thắng. Vì không có mất mát khi thua và đêm về sau cho nhiều tinh thể hơn, đây là vòng dương êm, phù hợp “không trừng phạt”, nhưng không tự tạo chiều sâu: khi đã đủ nâng phòng thủ, vòng này tiếp tục cấp tài nguyên mà không mở quyết định mới.

## Có phục vụ các trụ cột và hướng đi không?

- **Belonging:** đảo có ngày đêm, mùa, thời tiết và nhật ký tạo cảm giác nơi chốn. Playtest chấm cao trải nghiệm về lại đảo, nhưng các đoạn HUD/kho và camera đôi lúc giành sự chú ý khỏi thế giới.
- **Growth:** mạnh nhất qua nhà, vườn, chuồng, bến và các thay đổi cảnh quan. GD1/R2 ghi nhận nhà chuyển vào và phản ứng của Linh là khoảnh khắc đáng nhớ. Nhưng level có thể tăng từ nhiều nguồn song song; người chơi có thể mở nhiều lựa chọn trước khi hiểu chúng.
- **Companionship:** đây là thành công thiết kế nổi bật. Nhật ký cá nhân, Linh dùng nhà và lựa chọn chăm sóc bằng món ăn khiến cô giống người sống cùng đảo hơn là một thanh sản lượng.
- **Serenity:** không phạt khi vắng mặt và không thua trong phòng thủ phù hợp chỉ thị. Tuy nhiên, chờ task và lịch cố định chiếm nhiều phút; tua nhanh giúp giảm chờ nhưng biến tương tác thành thao tác đẩy đồng hồ.
- **Discovery:** có khám phá công trình, bạn đồng hành, sự kiện và công thức. Một phần discovery hiện là mở khóa số liệu hoặc nội dung đã liệt kê, chưa thường xuyên đổi điều người chơi suy luận hay chọn.

**Cursed-problems:** “không deadline/không phạt” và “mỗi ngày có lịch cố định, task hữu hạn” không hoàn toàn bất tương thích, nhưng xung đột khi UI dùng trạng thái “để mai” như thất bại mà không nêu nguyên nhân hữu ích. Workaround nhỏ: coi lịch là lời mời, nói rõ giờ sớm nhất và việc gì đang chiếm lịch; cho phép xóa hoặc thay task chưa bắt đầu. Điều này giữ lịch sinh hoạt của Linh mà không biến slot thành hình phạt.

**Scope-review:** v2 thêm phòng thủ, bếp, mục tiêu, thời tiết, thú và nhiều tier. Phần lớn đã hiện diện; rủi ro cốt lõi giờ là mỗi hệ thống thêm tài nguyên/tiến trình mà không thêm quyết định thường xuyên. Không cần thêm chuỗi công trình hay currency; trước hết sửa nhịp hiện có và điểm dừng cuối game.

## Intuition audit cho người chơi lần đầu

Chấm 0–2 theo game-craft §2. **8 trong 10 mục được đánh giá từ code và playtest; tổng 9/16, quy đổi 11.25/20.** Không có kiểm thử đầu vào/quan sát trực tiếp mới trong lượt review này.

| # | Mục | Điểm | Lý do |
|---|---|---:|---|
| 1 | 30 giây đầu | 1/2 | Hướng dẫn cho biết người chơi là Mun và mục tiêu, nhưng playtest thấy đoạn chữ dài; hành động đầu chưa lập tức tạo kết quả đáng kể. |
| 2 | Affordance giả | 1/2 | Nút việc có thể báo “để mai” dù Linh vẫn tự làm việc tương tự; trước đây task pha thuốc từng không tạo thuốc ở PT-GD2-R3, nhưng báo cáo này là lịch sử chứ không chứng minh lỗi còn ở HEAD. |
| 3 | Tối đa bốn thứ mới | 1/2 | Các tab và mục tiêu dồn nhiều hệ thống vào sớm; cấp 2 từ tiến triển đầu mở thêm dự án. |
| 4 | Mapping tự nhiên | 1/2 | Việc bấm giao việc map được với Linh và hoạt động; mapping thời gian/slot “để mai” khó hiểu nếu lý do chỉ là giờ rảnh. |
| 5 | Pre-feedback | 1/2 | Task có giờ dự kiến; đơn và thay đổi mùa/thời tiết có tín hiệu, nhưng tính ngẫu nhiên 1–2 đơn/ngày làm kế hoạch dài hơn khó đọc. |
| 6 | Immediate feedback | 1/2 | UI cập nhật và nhật ký/notification xác nhận hành động; gửi đơn tức thì cộng xu, nhưng playtest nhiều lần không thấy hạc bay rõ. |
| 7 | Post-feedback | 1/2 | Đảo và nhật ký ghi nhận công trình; playtest gặp camera chụp sát vào tường/đồ vật, che mất thay đổi vừa mua. |
| 8 | Coupling và chiều sâu quyết định | 1/2 | Củi nối đơn và công trình, món nối nguyên liệu/đêm; nhưng task, lịch, đơn và phòng thủ thường vận hành song song thay vì tạo chuỗi quyết định liên tục. |
| 9 | Phụ thuộc giải thích | 1/2 | Người chơi cần hướng dẫn để hiểu vai trò Mun và các tab; tên nút “Sổ của Mun” từng khiến người chơi chậm nhận ra đó là nút mở sổ. |
| 10 | Đọc được thất bại | **0/2** | “Để mai” không cho biết rõ hành động kế tiếp hoặc lý do cụ thể; PT-GD1-R1/R2 ghi người chơi thử lại task, bỏ đơn hoặc không hiểu slot bị khóa. |

Hai nguyên nhân gốc: **lịch task không giải thích mối quan hệ giữa giờ, trạng thái Linh và slot;** và **progression có phản hồi nhưng framing/camera có thể che kết quả**. Điểm 2–7 được chấm dè dặt vì dựa trên báo cáo, không phải lần quan sát UI trực tiếp ở HEAD.

## Findings

### C1: Vòng ngày có hai đợt quyết định rồi kéo dài bằng chờ

- Severity: MAJOR
- Pillar / priority: Serenity, Growth / core loop
- Evidence: `SLOTS`, `schedule()` và `Mun` (`dao-coi-nuoc.html:2657`, `2680`, `3716–3719`); PT-GD2-R4 §“Khoảng chờ không có quyết định” ghi hai cụm quyết định và hai khoảng chờ dài.
- Why it matters for the player: phiên chơi vài phút thường không có đủ một nhịp hoàn chỉnh nếu người chơi vào giữa các khoảng chờ. Tua nhanh giúp hoàn tất ngày nhưng không làm phút-to-minute loop hấp dẫn hơn.
- Smallest fix: ưu tiên sửa lịch/hiển thị dự kiến để mỗi lần vào có một quyết định gần kề; cho phép thay hoặc bỏ task chưa bắt đầu thay vì thêm hệ thống mới.

### C2: “Để mai” khiến giới hạn việc giống hình phạt mù

- Severity: MAJOR
- Pillar / priority: Serenity, Companionship / core loop
- Evidence: `SLOTS` và trạng thái task trong `Mun` (`dao-coi-nuoc.html:3716–3780`); PT-GD1-R1 §Nhật ký chơi và PT-GD1-R2 §Lúc bối rối ghi task bị dời, các slot bị khóa, và người chơi không hiểu vì sao.
- Why it matters for the player: giới hạn việc có thể giữ lịch Linh, nhưng nếu trạng thái không cho biết nguyên nhân và lựa chọn kế tiếp, nó đọc như nút không hoạt động hoặc game từ chối yêu cầu tùy tiện.
- Smallest fix: dùng trạng thái nói rõ “Linh rảnh từ [giờ]” hoặc tên hoạt động đang chiếm giờ; cho phép hủy task xếp hàng chưa bắt đầu.

### C3: Mua công trình đôi khi giấu mất phần thưởng tiến triển

- Severity: MAJOR
- Pillar / priority: Growth / meaningful progression
- Evidence: `Grow.build()`/`view()` trong code phần nâng cấp (`dao-coi-nuoc.html:3050` trở đi); PT-GD1-R1 §Nhật ký chơi ghi sau dựng đồng cỏ và nhà, camera phóng sát khiến người chơi phải cuộn rất xa mới thấy công trình.
- Why it matters for the player: thay đổi đảo là phần thưởng quan trọng nhất của progression; nếu camera che nó, chi phí xu/củi không được trả bằng cảm giác phát triển.
- Smallest fix: sau khi dựng, giữ camera ở góc nhìn toàn đảo hoặc khung vừa thấy công trình mới; để lựa chọn zoom chi tiết là thao tác riêng.

### C4: Xu mất ý nghĩa sau khi hoàn tất dự án mong muốn

- Severity: MAJOR
- Pillar / priority: Growth / meaningful progression; economy-review: sources, sinks, traders
- Evidence: nguồn và sink trong `Orders.send`, `Market.P`, `Market.sell`, `Market.buy` (`dao-coi-nuoc.html:3829`, `4240–4249`) và danh sách hữu hạn `GROW.zones` (`2924–3013`). Có 10 loại công trình với tier hữu hạn; chợ tiếp tục trả xu tối đa 15 món/ngày cơ sở.
- Why it matters for the player: nguồn lặp lại tồn tại lâu hơn sink hữu hạn. Khi nâng cấp đã mua đủ, xu dư không còn giúp chọn, mở khóa hay chuẩn bị cho mục tiêu mới.
- Smallest fix: trước khi thêm sink, xác định rõ điểm kết thúc progression và giảm/đóng nguồn xu lặp lại sau khi người chơi đã hoàn thành các mục tiêu xu hiện có, hoặc gắn số dư với một mục tiêu cuối game đã thuộc phạm vi. Không mở thêm chuỗi xây dựng chỉ để tiêu xu.

### C5: Phòng thủ tích lũy tinh thể nhưng thiếu quyết định khi đã đủ mạnh

- Severity: MINOR
- Pillar / priority: Serenity / core loop
- Evidence: phần thưởng đêm và cơ hội lõi tại `dao-coi-nuoc.html:3995`; nâng cấp tháp/vòm/bùa và gầm đảo tại vùng `Def`/`GROW.zones`.
- Why it matters for the player: an toàn khi vắng mặt và không có phạt là chủ ý đúng. Nhưng khi vòm/tháp đã đủ, tinh thể vẫn tiếp tục đến mà không cần một lựa chọn mới.
- Smallest fix: đặt một trạng thái hoàn tất/ổn định rõ ràng cho phòng thủ và làm phần thưởng đêm sau đó thiên về hình ảnh/tích lũy nhẹ; không tăng sức ép hay thêm chiến đấu điều khiển.

## Điều tốt và không được phá

- Linh tự sống theo lịch, ăn, nghỉ và dùng công trình; đừng biến cô thành avatar người chơi điều khiển trực tiếp.
- Nhật ký cá nhân và khoảnh khắc Linh dùng nhà, nhận món ăn; đây là nền tảng Companionship đã được playtest yêu thích.
- Không thua, không mất kho khi đi vắng, đêm tự chạy và trả tinh thể; giữ lời hứa Serenity.
- Đơn hạc giấy, củi dùng chung giữa bán và xây, và công trình bậc 1 mở hoạt động; đây là các quyết định kinh tế/progression có tiềm năng thật.
- Đảo thay đổi nhìn thấy được theo tier cùng nhịp mùa/ngày đêm; bảo vệ phần trình bày này khỏi việc thêm UI hoặc hệ thống chen lên.

**Hai thay đổi đòn bẩy cao nhất:** làm rõ/cho sửa lịch task để chấm dứt cảm giác chờ và bị khóa mù; giữ camera/frame để người chơi thấy ngay công trình mới. Sau đó xử lý điểm dư xu bằng một điểm kết thúc có chủ đích, không thêm nội dung chỉ để kéo dài.

**Giới hạn bằng chứng:** chưa xem trang chạy trực tiếp. Các playtest là bằng chứng trải nghiệm đã ghi lại, trong đó PT-GD2-R3 còn ghi lỗi pha thuốc; tôi không khẳng định lỗi đó vẫn tồn tại trong HEAD. Chưa mô phỏng economy qua toàn bộ chuỗi 30 ngày hay tới khi mua hết mọi nâng cấp; nhận định late-game là từ sink hữu hạn trong code và flow của nguồn xu, không phải một lượt chơi hoàn tất toàn bộ nội dung.

OPEN BLOCKER: 0
OPEN MAJOR: 4
OPEN MINOR: 1
VERDICT: CONTINUE