# L3b — đáy đảo nhẹ hơn, bóng đổ rẻ hơn ở mức Thấp

Kế hoạch: `production/plans/P-lowend.md`. Người làm: Vector. Người soát: Claude Code.

## Objective
1. Đáy đảo (`buildBowl`) đang là nửa khối cầu 240×96 phân đoạn = 45 840 tam giác, vẽ ở mọi mức.
   Độ gồ của nó chỉ ±5 % bán kính, nên 120×40 phân đoạn (~9 600 tam giác) đủ mịn.
2. Mức Thấp: bóng đổ 1024 thay 2048, vẽ lại 6 lần/giây thay 10, và dùng `PCFShadowMap`
   (ít mẫu hơn `PCFSoftShadowMap`). Các mức khác giữ `PCFSoftShadowMap` như cũ.

## Read first (grep)
- `function buildBowl(){` (khoảng dòng 602–613): `const sw=240,sh=96`, đoạn vá pháp tuyến đường nối
  dùng `sw`.
- Dòng `renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;` (~435).
- `const QUAL=` và `function applyQ(o)` (~4843–4850).

## Files you may change
`dao-coi-nuoc.html`: `buildBowl` (chỉ hai số `sw`, `sh`), `QUAL`, `applyQ`.

## Spec
1. `buildBowl`: `const sw=120,sh=40`. Không đổi gì khác trong hàm (UV nhân 9/5 vẫn giữ).
2. `QUAL.low`: `shadow:1024`, `shadowHz:6`, thêm `soft:0`; các mức khác thêm `soft:1`.
3. `applyQ`: nếu `Q.soft` đổi kiểu so với `renderer.shadowMap.type` hiện tại thì đặt
   `renderer.shadowMap.type = Q.soft ? THREE.PCFSoftShadowMap : THREE.PCFShadowMap`, hủy
   `sun.shadow.map` (dispose, gán null) và đánh dấu mọi vật liệu cần biên dịch lại:
   `scene.traverse(o=>{const ms=Array.isArray(o.material)?o.material:[o.material];for(const m of ms)if(m)m.needsUpdate=true})`.
   Chỉ làm khi kiểu thật sự đổi (không làm mỗi lần gọi `applyQ`).
4. Không đổi `sun.shadow.bias`/`normalBias` hay khung camera bóng.

## Constraints
- Mức Vừa/Cao/Tối đa: hình như cũ, trừ đáy đảo ít phân đoạn hơn (không được thấy góc cạnh từ
  góc nhìn thường).
- Không commit, không sửa file khác.

## Done when
1. `node tools/orchestra/check-page.mjs` → `0 failed`.
2. Báo lại diff.
