"""Pack the Blender cobble strip and loose stones into dao-paths.js (plain Python with Pillow; run after paths.py).

    python blender/pack_paths.py

window.__daoPaths = {layout, near, far, albedo (WebP with alpha: 0 = the ground shows), normal (WebP)}.
"""
import base64
import io
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "blender" / "out" / "paths"


def webp(image, **options):
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", method=6, **options)
    return buffer.getvalue()


def main():
    stones = json.loads((OUT / "stones.json").read_text(encoding="utf-8"))
    albedo = Image.open(OUT / "cobble_albedo_rgb.png").convert("RGB")
    albedo.putalpha(Image.open(OUT / "cobble_alpha.png").convert("L"))
    albedo.save(OUT / "cobble_albedo.png")
    albedo_bytes = webp(albedo, quality=88, exact=True)
    normal_bytes = webp(Image.open(OUT / "cobble_normal_rgb.png").convert("RGB"), quality=88)
    payload = {
        "layout": stones["layout"], "near": {k: stones["near"][k] for k in ("p", "n", "uv", "c", "i")},
        "far": {k: stones["far"][k] for k in ("p", "n", "uv", "c", "i")},
        "albedo": "data:image/webp;base64," + base64.b64encode(albedo_bytes).decode("ascii"),
        "normal": "data:image/webp;base64," + base64.b64encode(normal_bytes).decode("ascii"),
    }
    text = "window.__daoPaths=" + json.dumps(payload, separators=(",", ":")) + ";\n"
    (ROOT / "dao-paths.js").write_text(text, encoding="ascii", newline="\n")
    return {"file": len(text), "albedo": len(albedo_bytes), "normal": len(normal_bytes), "near": stones["near"]["tris"], "far": stones["far"]["tris"]}


if __name__ == "__main__":
    print(json.dumps(main()))
