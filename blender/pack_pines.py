"""Pack the Blender pines into dao-pines.js (plain Python with numpy; run after pines.py).

    python blender/pack_pines.py

window.__daoPines = {height, posScale, variants: {A: {verts, tris, p, n, c, uv, i, ranges}, ...}, bin (gzip, base64)}.
Each variant is one mesh: the three levels one after the other, ranges = [[first index, index count], ...] per level.
p: Int16 x3 at posScale; n: Int8 x3; c: Uint8 x3, the colour sRGB-encoded (the page turns it back into linear floats);
uv: Uint8 x2 (sway, snow); i: Uint16.
"""
import base64
import gzip
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "blender" / "out" / "pines"
POS_SCALE = 4096


def encode(linear):
    linear = np.clip(linear, 0, 1)
    srgb = np.where(linear <= 0.0031308, linear * 12.92, 1.055 * np.power(linear, 1 / 2.4) - 0.055)
    return np.round(srgb * 255).astype(np.uint8)


def main():
    source = json.loads((OUT / "pines.json").read_text(encoding="utf-8"))
    blob = bytearray()
    variants = {}

    def push(array):
        while len(blob) % 4:
            blob.append(0)
        offset = len(blob)
        blob.extend(array.tobytes())
        return offset

    for name, levels in source["variants"].items():
        positions, normals, colours, uvs, indices, ranges = [], [], [], [], [], []
        base = 0
        for level in levels:
            positions.append(np.asarray(level["p"], dtype=np.float64))
            normals.append(np.asarray(level["n"], dtype=np.float64))
            colours.append(np.asarray(level["c"], dtype=np.float64))
            uvs.append(np.asarray(level["uv"], dtype=np.float64))
            ranges.append([sum(len(q) for q in indices), len(level["i"])])
            indices.append(np.asarray(level["i"], dtype=np.int64) + base)
            base += level["verts"]
        position = np.round(np.concatenate(positions) * POS_SCALE)
        assert np.abs(position).max() < 32767 and base < 65536
        variants[name] = {
            "verts": base, "tris": [level["tris"] for level in levels], "ranges": ranges,
            "p": push(position.astype("<i2")),
            "n": push(np.clip(np.round(np.concatenate(normals) * 127), -127, 127).astype(np.int8)),
            "c": push(encode(np.concatenate(colours))),
            "uv": push(np.clip(np.round(np.concatenate(uvs) * 255), 0, 255).astype(np.uint8)),
            "i": push(np.concatenate(indices).astype("<u2")),
        }
    packed = gzip.compress(bytes(blob), compresslevel=9)
    payload = {"height": source["height"], "posScale": POS_SCALE, "variants": variants, "bin": base64.b64encode(packed).decode("ascii")}
    text = "window.__daoPines=" + json.dumps(payload, separators=(",", ":")) + ";\n"
    (ROOT / "dao-pines.js").write_text(text, encoding="ascii", newline="\n")
    return {"file": len(text), "bin_raw": len(blob), "bin_gzip": len(packed), "tris": {k: v["tris"] for k, v in variants.items()}}


if __name__ == "__main__":
    print(json.dumps(main()))
