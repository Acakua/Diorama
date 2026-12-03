"""Pack the island's creatures into dao-critters.js (plain Python; run after blender/critters.py).

    python blender/pack_critters.py

window.__daoCritters = {species: {name: {kind, verts, posScale, lods, offsets p/n/c/g and r/k (flock) or b/w (skin), i,
indices}}, bin (gzip, base64)}. Positions and pivots are Int16 / posScale, normals Int8, colour and glow sRGB bytes,
bone weights bytes out of 255, indices Uint16.
"""
import base64
import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "blender" / "out" / "critters"


def main():
    header = json.loads((OUT / "critters.json").read_text(encoding="utf-8"))
    source = (OUT / "critters.bin").read_bytes()
    packed = gzip.compress(source, compresslevel=9)
    entry = {"species": header["species"], "bin": base64.b64encode(packed).decode("ascii")}
    text = "window.__daoCritters=" + json.dumps(entry, separators=(",", ":")) + ";\n"
    (ROOT / "dao-critters.js").write_text(text, encoding="ascii")
    tris = {name: [level["tris"] for level in species["lods"]] for name, species in header["species"].items()}
    return {"file": len(text), "bin_raw": len(source), "bin_gzip": len(packed), "tris": tris}


if __name__ == "__main__":
    print(json.dumps(main(), indent=1))
