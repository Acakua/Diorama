# L4d: kiểm kê và chấm toàn bộ asset + công nghệ render, rồi làm lại theo cách game AAA (Vector)

Đọc trước:
- `AGENTS.md` (luật và khối báo cáo);
- `tools/orchestra/vector-skills/web-lowend-perf.md`;
- `tools/orchestra/vector-skills/blender-stylized-diorama.md` (vừa sửa: chi tiết được phép, mục 3 và 4);
- `production/plans/P-lowend.md`, mục "Mục tiêu đo được" và "Nhật ký".

## Yêu cầu của chủ dự án (nguyên văn ý)
"Chấm và cải thiện toàn bộ asset. Không nhất thiết phải low poly, có thể làm chi tiết, quan trọng là giảm bớt các
công nghệ không sử dụng và tối ưu như các game AAA: game AAA có asset chi tiết hơn mà vẫn chạy mượt."

Tức là: **đẹp và chi tiết hơn**, nhưng chi phí mỗi khung thấp nhờ kỹ thuật, không nhờ cắt bớt. Các kỹ thuật AAA dùng
được trên WebGL2 / three.js r170:
- **LOD chain** (2–3 mức mỗi asset, đổi theo khoảng cách màn hình) và **impostor** (thẻ ảnh) cho vật ở xa, như đảo xa
  ở L4c.
- **Instancing** (`InstancedMesh`, `BatchedMesh`) và **gộp hình tĩnh theo vật liệu** để ít lượt vẽ.
- **Atlas texture dùng chung** thay cho nhiều vật liệu; **nướng sẵn** AO / ánh sáng mềm / chi tiết cao vào màu đỉnh
  hoặc texture.
  - Normal map nướng từ bản chi tiết sang bản nhẹ được phép, nếu đo được là đáng.
- **Culling:** frustum (đã có), ẩn thứ bị che (như `underCull`), khoảng cách.
- **Bóng:** chỉ vật cần đổ bóng, dùng bản bóng nhẹ (đã làm ở L4b); bản đồ bóng cập nhật thưa.
- **Shader rẻ:** một vài vật liệu dùng chung; không biên dịch shader mới giữa phiên.
- **Bỏ công nghệ không dùng hoặc không đáng:** mỗi pass, hiệu ứng, vật liệu đắt (MeshPhysical, transmission,
  PCFSoft, render target thừa, ...) phải chứng minh nó đáng chi phí, không thì bỏ hoặc thay.

Trang vừa được gộp với bản gameplay I1 từ git (đảo chạy theo giờ thật, có dấu trên đảo, thẻ khu vực).
- Không đụng logic gameplay I1.
- Smoke mới (`tools/orchestra/smoke-page.js`) phải qua.

## Số hiện tại (Claude đo trên bản đã gộp)
Mức Thấp, góc rộng `[-41.5,37.5,46.2] -> [0,1.5,0]`, 12h, save mới:
- 228 lượt vẽ, 426k tam giác (`perfReport(['low'])`, canvas 1584×805).
- 208 mesh nhìn thấy:
  - 129 MeshStandard (phần lớn trong các Group);
  - 15 Sprite;
  - 21 ShaderMaterial;
  - 6 MeshPhysical.
- Hầu hết object không có tên.

## Giai đoạn A — kiểm kê và chấm (làm trước, báo lại rồi mới sang B)
1. Thêm `window.__dao.drawReport()`.
   - Liệt kê lượt vẽ nhìn thấy, gom theo hàm dựng / hệ thống (đặt `name` hoặc `userData.owner` khi dựng), kèm tam
     giác, loại vật liệu và có đổ bóng không.
2. `production/qa/evidence/L4d/asset-audit.md`: bảng **mọi asset** trên đảo (nhà các bậc, cối nước, tháp, cầu, bến,
   chuồng gà, vườn, kho gỗ, hàng rào, đá, cây, cỏ, hoa, nước, đáy đảo, mây, chim, động vật, Tomori, đồ vải, đạo cụ
   I1, ...). Mỗi dòng gồm:
   - tam giác; lượt vẽ; vật liệu; texture; đổ bóng;
   - tạo bằng code hay Blender;
   - **điểm đẹp 1–10** theo art bible mục 8, kèm một câu lý do;
   - đề xuất: giữ / làm lại trong Blender (chi tiết hơn + LOD) / gộp / impostor.
   - Chụp mỗi nhóm asset ở cự ly gần (mức Cao) vào `production/qa/evidence/L4d/audit-*.jpg` để chấm.
3. `production/qa/evidence/L4d/tech-audit.md`: mọi công nghệ render trong trang. Gồm:
   - các pass hậu kỳ;
   - render target;
   - kiểu bóng;
   - loại vật liệu và shader riêng;
   - hạt, nước, trời, mây, sương;
   - mọi thứ chạy mỗi khung trên CPU.
   Mỗi dòng ghi: mức nào bật, chi phí đo được, nó cho ra gì trên hình, và đề xuất **giữ / thay rẻ hơn / bỏ**.
4. Thứ tự làm lại cho giai đoạn B: asset xấu nhất và đắt nhất trước.
   - Báo STATUS: PARTIAL ở cuối giai đoạn A, kèm hai bảng.
   - Người điều phối cho Gemini xem rồi mới bắt đầu B.

## Giai đoạn B — làm lại từng nhóm (mỗi nhóm một vòng: Blender → trang → đo → ảnh → Gemini)
- Asset mới **đẹp hơn rõ** asset cũ ở góc gần và góc mặc định (đặt cạnh nhau trong một ảnh).
- Có LOD, và ít lượt vẽ hơn hoặc bằng bản cũ.
- Gộp vật liệu qua atlas; AO nướng sẵn.
- Vật tiến triển theo nâng cấp / mùa / I1 vẫn hiện và ẩn đúng.
- Các công nghệ trong `tech-audit.md` được đánh dấu "bỏ" hoặc "thay" thì làm luôn, kèm ảnh trước/sau.

## Ngân sách khung (mức Thấp, 1080p, đo bằng `perfReport`)
- Đích: ≤ 150 lượt vẽ và ≤ 250k tam giác **nhìn thấy sau LOD** ở góc mặc định.
- Mức Cao được nhiều hơn nhưng ghi rõ.
- Asset gốc được chi tiết bao nhiêu cũng được, miễn là LOD và culling giữ được ngân sách khung.

## Xong khi (mỗi vòng)
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` → `0 failed`.
- Smoke qua với `fail: []` và `errors: 0`.
- `production/qa/evidence/L4d/perf.md` có `drawReport` và `perfReport(['low','high'])` trước/sau, ở góc rộng và
  iso `[-3,13,21] -> [1,1,0]`, cùng một save.
- Ảnh trước/sau cùng góc.
- Tự chấm theo art bible mục 8. Báo cáo theo khối STATUS trong `AGENTS.md`.
