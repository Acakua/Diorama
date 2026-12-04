"""Wrap the soft furnishings' GLB (blender/soft_lod.py) as dao-soft.js, the way the page reads it: window.__daoSoft="<base64 of the GLB>";

    python blender/pack_soft.py blender/out/soft/soft_lod.glb dao-soft.js
"""
import base64
import sys
from pathlib import Path

source, target = Path(sys.argv[1]), Path(sys.argv[2])
data = source.read_bytes()
if data[:4] != b"glTF":
    raise SystemExit(f"{source} is not a binary glTF")
target.write_text('window.__daoSoft="' + base64.b64encode(data).decode("ascii") + '";\n', encoding="ascii", newline="")
print(f"{target}: {target.stat().st_size} bytes from a GLB of {len(data)}")
