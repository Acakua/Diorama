"""Pack the island's underside into dao-under.js (plain Python with Pillow and numpy; run after under_sheet.py and under.py).

    python blender/pack_under.py

window.__daoUnder = {bands, ranges, verts, tris, posScale, uvScale, colScale, anchors, offsets p/n/uv/c/i, bin (gzip,
base64), albedo (WebP; alpha 0 = glows fully), normal (WebP)}. Indices are Uint16 when the mesh has fewer than
65 536 vertices.
"""
import base64
import gzip
import io
import json
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "blender" / "out" / "under"


def webp(image, **options):
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", method=6, **options)
    return buffer.getvalue()


def main():
    header = json.loads((OUT / "under.json").read_text(encoding="utf-8"))
    source = (OUT / "under.bin").read_bytes()
    blob = bytearray()

    def push(data):
        while len(blob) % 4:
            blob.append(0)
        offset = len(blob)
        blob.extend(data)
        return offset

    verts, tris = header["verts"], header["tris"]
    entry = {key: header[key] for key in ("bands", "ranges", "verts", "tris", "posScale", "uvScale", "colScale", "anchors")}
    entry["p"] = push(source[header["p"]:header["p"] + verts * 6])
    entry["n"] = push(source[header["n"]:header["n"] + verts * 3])
    entry["uv"] = push(source[header["uv"]:header["uv"] + verts * 4])
    entry["c"] = push(source[header["c"]:header["c"] + verts * 3])
    indices = np.frombuffer(source, dtype="<u4", count=tris * 3, offset=header["i"])
    entry["i16"] = 1 if verts < 65536 else 0
    entry["i"] = push(indices.astype("<u2").tobytes() if entry["i16"] else indices.tobytes())
    packed = gzip.compress(bytes(blob), compresslevel=9)

    albedo = Image.open(OUT / "under_albedo.png").convert("RGB")
    mask = Image.open(OUT / "under_mask.png").convert("L")
    rgba = albedo.copy()
    rgba.putalpha(Image.fromarray((255 - np.asarray(mask)).astype(np.uint8), "L"))
    albedo_bytes = webp(rgba, quality=86, exact=True)
    normal_bytes = webp(Image.open(OUT / "under_normal.png").convert("RGB"), quality=88)

    entry["bin"] = base64.b64encode(packed).decode("ascii")
    entry["albedo"] = "data:image/webp;base64," + base64.b64encode(albedo_bytes).decode("ascii")
    entry["normal"] = "data:image/webp;base64," + base64.b64encode(normal_bytes).decode("ascii")
    text = "window.__daoUnder=" + json.dumps(entry, separators=(",", ":")) + ";\n"
    (ROOT / "dao-under.js").write_text(text, encoding="ascii")
    return {"file": len(text), "bin_raw": len(blob), "bin_gzip": len(packed), "albedo": len(albedo_bytes), "normal": len(normal_bytes), "verts": verts, "tris": tris}


if __name__ == "__main__":
    print(json.dumps(main(), indent=1))
