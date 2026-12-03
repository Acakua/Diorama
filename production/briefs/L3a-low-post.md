# L3a — mức Thấp: cảnh đi thẳng vào pass màu cuối, bỏ bloom

Kế hoạch: `production/plans/P-lowend.md`. Người làm: Vector. Người soát: Claude Code.

## Objective
Ở mức Thấp, mỗi khung chỉ còn **hai** lượt vẽ toàn màn hình: cảnh → `rtScene`, rồi `finalQ` đọc
thẳng `rtScene` ra canvas. Bỏ pass `prepQ` (sao chép), bỏ `bloom` (UnrealBloom ~10 pass nhỏ).
Laptop Iris Xe nghẽn băng thông bộ nhớ, mỗi pass toàn màn hình tốn ~0,5–1 ms ở đó.
Các mức Vừa, Cao, Tối đa giữ nguyên hình và hành vi.

## Read first (grep, đừng đọc cả file)
- `/* ---------- post stack ---------- */` (khoảng dòng 4627–4685): `rtScene`, `prepQ`, `dofQ`,
  `bloom`, `finalQ` (uniform `t`), `rtDof`, `rtPrep`, `resize()`.
- `const QUAL=` và `function applyQ(o)` (khoảng dòng 4843–4850).
- Đoạn render cuối `function frame` (khoảng dòng 5214–5223): `Perf.begin('dof')...`,
  `Perf.begin('bloom');bloom.render(...)`, `finalQ.render`.

## Files you may change
`dao-coi-nuoc.html`, chỉ: `QUAL`, `applyQ`, đoạn render cuối của `frame`. Không đụng shader nào.

## Spec
1. `QUAL` thêm khóa `bloom`: `low:0`, `mid:1`, `high:1`, `max:1`.
2. Trong `applyQ`, đặt biến `useBloom=!!Q.bloom` (khai báo `let useBloom=true` cạnh `useAO,useDof`).
3. Đường render:
   - Nếu `!useAO && !useDof && !useBloom` (đường "thẳng"): không chạy `prepQ`, `dofQ`, `bloom`;
     đặt `finalQ.material.uniforms.t.value=rtScene.texture` rồi chạy shafts (nếu có) và `finalQ`.
     Pass shafts đọc `rtDof` qua uniform riêng `shQ.material.uniforms.t`: ở đường thẳng cho nó đọc
     `rtScene.texture`.
   - Ngược lại: đặt lại `finalQ...t.value=rtDof.texture`, `shQ...t.value=rtDof.texture` và chạy như cũ;
     `bloom.render` chỉ khi `useBloom`.
4. `Perf.begin/end` giữ cho các pass còn chạy (không gọi begin cho pass bị bỏ).
5. Thứ tự gán uniform đặt mỗi khung (rẻ), không phụ thuộc lần gọi `applyQ` trước.

## Constraints
- Hình ở mức Vừa/Cao/Tối đa phải y hệt trước (cùng đường cũ).
- Mức Thấp: màu, phơi sáng, vignette, nhiễu hạt, quầng mặt trời vẫn từ `finalQ` như cũ; chỉ mất
  phần phát sáng bloom (vốn rất nhẹ, cường độ .2).
- Không commit, không sửa file khác.

## Done when
1. `node tools/orchestra/check-page.mjs` → `0 failed`.
2. Báo lại diff (nguyên văn các dòng đã đổi).
