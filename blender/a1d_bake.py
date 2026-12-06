"""A1d: one background-only bake. Writes scratch outputs, not the shipping bundles.

From the project root (PowerShell):
    & D:/Blender/blender.exe -b --python-exit-code 1 -P blender/a1d_bake.py

Run the two plain-Python packers only after this script finishes. See the A1d notes.
"""
import json
import runpy
import shutil
import sys
from pathlib import Path

import bpy

if not bpy.app.background:
    raise RuntimeError('A1d must run in background Blender; refusing to reset an interactive file')

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STAGE = ROOT / 'production/qa/evidence/L4d/A1d/stage/bake'
UNDER = STAGE / 'under'
UNDER.mkdir(parents=True, exist_ok=True)
for filename in ('under_layout.json', 'under_albedo.png', 'under_mask.png', 'under_normal.png'):
    shutil.copyfile(HERE / 'out' / 'under' / filename, UNDER / filename)

bpy.ops.wm.read_factory_settings(use_empty=True)
under = runpy.run_path(str(HERE / 'under.py'))
report = under['main'](str(UNDER), occlusion=True)
(STAGE / 'under-report.json').write_text(json.dumps(report, indent=2), encoding='utf8')

# Reuse the released cloth simulation. Only the four affected pieces are exported;
# no second simulation or rig state can leak into the table runner, sleeping quilt, or chair.
sys.argv = ['blender', '--', str(HERE / 'soft.glb'), str(STAGE / 'soft-patch.glb'), 'a1d']
runpy.run_path(str(HERE / 'soft_lod.py'), run_name='__main__')
print('A1d native bake finished:', STAGE)
