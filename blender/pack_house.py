"""Pack the Blender house into dao-house.js (plain Python with Pillow and numpy; run after trim_sheet.py and house.py).

    python blender/pack_house.py

window.__daoHouse = {bands, meshes, posScale, uvScale, colScale, bin (gzip, base64), albedo (WebP, alpha 0 = glowing glass),
normal (WebP)}. Indices are rewritten as Uint16 where a mesh has fewer than 65 536 vertices.
"""
import base64
import gzip
import io
import json
import struct
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "blender" / "out" / "house"


def webp(image, **options):
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", method=6, **options)
    return buffer.getvalue()


def main():
    header = json.loads((OUT / "house.json").read_text(encoding="utf-8"))
    source = (OUT / "house.bin").read_bytes()
    blob = bytearray()
    meshes = {}

    def push(data):
        while len(blob) % 4:
            blob.append(0)
        offset = len(blob)
        blob.extend(data)
        return offset

    for name, mesh in header["meshes"].items():
        verts, tris = mesh["verts"], mesh["tris"]
        entry = {"verts": verts, "tris": tris, "ranges": mesh["ranges"]}
        entry["p"] = push(source[mesh["p"]:mesh["p"] + verts * 6])
        entry["n"] = push(source[mesh["n"]:mesh["n"] + verts * 3])
        entry["uv"] = push(source[mesh["uv"]:mesh["uv"] + verts * 4])
        entry["c"] = push(source[mesh["c"]:mesh["c"] + verts * 3])
        indices = np.frombuffer(source, dtype="<u4", count=tris * 3, offset=mesh["i"])
        if verts < 65536:
            entry["i16"] = 1
            entry["i"] = push(indices.astype("<u2").tobytes())
        else:
            entry["i16"] = 0
            entry["i"] = push(indices.tobytes())
        meshes[name] = entry
    packed = gzip.compress(bytes(blob), compresslevel=9)

    albedo = Image.open(OUT / "trim_albedo.png").convert("RGB")
    mask = Image.open(OUT / "trim_mask.png").convert("L")
    alpha = Image.fromarray((255 - np.asarray(mask)).astype(np.uint8), "L")
    rgba = albedo.copy()
    rgba.putalpha(alpha)
    albedo_bytes = webp(rgba, quality=86, exact=True)
    normal_bytes = webp(Image.open(OUT / "trim_normal.png").convert("RGB"), quality=88)

    payload = {
        "bands": header["bands"], "posScale": header["posScale"], "uvScale": header["uvScale"], "colScale": header["colScale"],
        "meshes": meshes,
        "bin": base64.b64encode(packed).decode("ascii"),
        "albedo": "data:image/webp;base64," + base64.b64encode(albedo_bytes).decode("ascii"),
        "normal": "data:image/webp;base64," + base64.b64encode(normal_bytes).decode("ascii"),
    }
    text = "window.__daoHouse=" + json.dumps(payload, separators=(",", ":")) + ";\n"
    (ROOT / "dao-house.js").write_text(text, encoding="ascii")
    return {"file": len(text), "bin_raw": len(blob), "bin_gzip": len(packed), "albedo": len(albedo_bytes), "normal": len(normal_bytes),
            "tris": {k: v["tris"] for k, v in meshes.items()}}


if __name__ == "__main__":
    print(json.dumps(main(), indent=1))
