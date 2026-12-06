"""A1e coordinator job. Native AO, cloth LOD reduction and normal/UV transfer only.
No render window, source GLB rewrite, page edit, or production bundle promotion.
"""
import hashlib
import json
import runpy
import shutil
import sys
from pathlib import Path

import bpy


if not bpy.app.background:
    raise RuntimeError('A1e is background-only; refusing to touch an interactive scene')

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parent / 'production/qa/evidence/L4d/A1e'
BAKE = EVIDENCE / 'stage/bake'
UNDER = BAKE / 'under'
UNDER.mkdir(parents=True, exist_ok=True)

baseline = EVIDENCE / 'stage/before/dao-under.js'
if hashlib.sha256(baseline.read_bytes()).hexdigest() != '68eabf3094842c34dc32fe07fc42a67afb89f23406704460315a009f71fd25a6':
    raise RuntimeError('A1e requires the committed A1d underside as baseline')
reference = json.loads(baseline.read_text(encoding='ascii').split('=', 1)[1].strip().rstrip(';'))

for name in ('under_layout.json', 'under_albedo.png', 'under_mask.png', 'under_normal.png'):
    shutil.copyfile(HERE / 'out/under' / name, UNDER / name)

bpy.ops.wm.read_factory_settings(use_empty=True)
under = runpy.run_path(str(HERE / 'under.py'))
report = under['main'](str(UNDER), occlusion=True)
packed = json.loads((UNDER / 'under.json').read_text(encoding='utf8'))
if packed['anchors'] != reference['anchors'] or packed['bands'] != reference['bands']:
    raise RuntimeError('crystal attachment or runtime tier contract changed')
if packed['verts'] >= 65536:
    raise RuntimeError('underside no longer fits the shipping Uint16 index budget')
(BAKE / 'under-report.json').write_text(json.dumps(report, indent=2), encoding='utf8')

# Import the original dense simulation, not the reduced A1d patch: do not bend twice.
# Upright pillow, QuiltSleep, Quilt and all other non-targets stay in the baseline bundle.
sys.argv = ['blender', '--', str(HERE / 'soft.glb'), str(BAKE / 'soft-patch.glb'), 'a1e']
runpy.run_path(str(HERE / 'soft_lod.py'), run_name='__main__')
cloth = json.loads((BAKE / 'soft_lod_report.json').read_text(encoding='utf8'))
if set(cloth) != {'Pillow1', 'Blanket', 'Curtains'}:
    raise RuntimeError('cloth bake is not the three-piece A1e patch')
print('A1e native bake finished:', BAKE, flush=True)
