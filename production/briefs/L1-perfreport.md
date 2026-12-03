# L1 — `__dao.perfReport()`: một cách đo chung cho mọi vòng tối ưu

Kế hoạch: `production/plans/P-lowend.md`. Người làm: Vector. Người soát: Claude Code.

## Objective
Có một hàm gọi từ console trả về số đo hiệu năng đầy đủ của trang, để mọi vòng tối ưu sau đo
cùng một cách và so được với mốc.

## Read first
`dao-coi-nuoc.html` — chỉ đọc các đoạn sau (file 670 KB, đừng đọc cả file):
- `const Perf=(()=>{` (khoảng dòng 4811): `Perf.gpu`, `Perf.cpu`, `Perf.logic`, `Perf.poll()`, `Perf.reset()`.
- `const QUAL=` và `function applyQ` (khoảng dòng 4843–4850).
- `window.__dao.bench=` (khoảng dòng 5235) và khối `perf:` trong `window.__dao` (có `setQ`, `Perf`).

## Files you may change
Chỉ `dao-coi-nuoc.html`, và chỉ **thêm** một hàm ngay sau dòng `window.__dao.bench=...`.
Không đổi gì khác.

## Spec
`window.__dao.perfReport = async (levels=['low','mid','high','max']) => {...}` trả về object:
```
{ canvas:{w,h,dpr,pr}, levels:{ low:{ benchMs, calls, tris, gpu:{scene,sceneS,ao,dof,bloom,shafts,final}, cpu:{...}, logic, gpuFrame, cpuFrame }, ... },
  top:[ {name, type, mat, tris, inst, cast} ... 15 mesh nhiều tam giác nhất, tính ở mức cuối cùng đo ] , meshes, totalTris, shadowCasters, shadowTris, mats:{MeshStandardMaterial:n,...} }
```
Cách đo mỗi mức:
1. Nhớ mức đang dùng (`qWant`/`qLevel`) để trả lại khi xong.
2. `__dao.perf.setQ(level)`; `__dao.bench(10)` để làm ấm.
3. `Perf.reset()`; lặp 12 lần: `__dao.bench(10)`, `Perf.poll()`, `await new Promise(r=>setTimeout(r,30))`.
4. `benchMs, calls, tris` lấy từ một lần `__dao.bench(60)` cuối; `gpu`/`cpu` là `Perf.gpu`/`Perf.cpu`
   làm tròn 3 số lẻ; `gpuFrame`/`cpuFrame` từ `Perf.gpuFrame()`/`Perf.cpuFrame()`.
Kiểm kê `top`: duyệt `scene` (biến `scene` trong module), chỉ mesh/points/line đang hiện (cả cha
đều `visible`); tam giác = (index.count hoặc position.count)/3 × `count` nếu là InstancedMesh;
`name` lấy tên của mesh hoặc tổ tiên gần nhất có tên, không có thì `'?'` kèm `geometry.type`.
Cuối hàm trả mức cũ về (`setQ('auto')` nếu trước đó là auto).

## Constraints
- Không đổi hành vi trang khi không gọi hàm.
- Không dùng thư viện mới. Giữ phong cách code một dòng dài như các hàm quanh đó.
- Không commit, không sửa file khác.

## Done when
1. `node tools/orchestra/check-page.mjs` in `0 failed`.
2. Báo lại: đoạn code đã thêm (nguyên văn) và số dòng.
