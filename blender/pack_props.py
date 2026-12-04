"""Pack the props into dao-props.js (plain Python with numpy; run after props.py in Blender).

    python blender/pack_props.py

window.__daoProps = {meshes, posScale, uvScale, colScale, paintBase, bin (gzip, base64)}. The textures are the house's
(dao-house.js); nothing is repeated here. Indices are rewritten as Uint16 where a mesh has fewer than 65 536 vertices.
A mesh whose parent is "plain" is drawn in plain vertex colour, so its uv is left out.
"""
import base64
import gzip
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "blender" / "out" / "props"


def main():
    header = json.loads((OUT / "props.json").read_text(encoding="utf-8"))
    source = (OUT / "props.bin").read_bytes()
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
        entry = {key: mesh[key] for key in ("bands", "pieces", "parent", "verts", "tris", "ranges")}
        if mesh.get("meta"):
            entry["meta"] = mesh["meta"]
        entry["p"] = push(source[mesh["p"]:mesh["p"] + verts * 6])
        entry["n"] = push(source[mesh["n"]:mesh["n"] + verts * 3])
        if mesh["parent"] != "plain":
            entry["uv"] = push(source[mesh["uv"]:mesh["uv"] + verts * 4])
        entry["c"] = push(source[mesh["c"]:mesh["c"] + verts * 3])
        if mesh["pieces"] and len(mesh["pieces"]) > 1:
            entry["k"] = push(source[mesh["k"]:mesh["k"] + verts])
        indices = np.frombuffer(source, dtype="<u4", count=tris * 3, offset=mesh["i"])
        entry["i16"] = 1 if verts < 65536 else 0
        entry["i"] = push(indices.astype("<u2").tobytes() if verts < 65536 else indices.tobytes())
        meshes[name] = entry
    packed = gzip.compress(bytes(blob), compresslevel=9)
    payload = {key: header[key] for key in ("posScale", "uvScale", "colScale", "paintBase")}
    payload["meshes"] = meshes
    payload["bin"] = base64.b64encode(packed).decode("ascii")
    text = "window.__daoProps=" + json.dumps(payload, separators=(",", ":")) + ";\n"
    (ROOT / "dao-props.js").write_text(text, encoding="ascii", newline="\n")
    return {"file": len(text), "bin_raw": len(blob), "bin_gzip": len(packed), "tris": {k: [sum(c for _, c in row) // 3 for row in v["ranges"]] for k, v in meshes.items()}}


if __name__ == "__main__":
    print(json.dumps(main(), indent=1))
