# Packs the far-isle pictures rendered by blender/far_isles.py into dao-far.js for the page.
#
#   python blender/pack_far_isles.py [blender/out/far_isles] [dao-far.js]
#
# Needs Pillow and numpy (plain Python, not Blender's). Writes two WebP atlases as data URLs:
#   img   five tiles across, two rows of 256 px tiles: the isles in leaf on top, the same isles in winter below
#   mask  one row of 128 px tiles for the isles in leaf: R = how much direct sun the point gets, G = leaves
#         that change with the season, B = water, A = blossom dots
# with each isle's card size, the offset of the card's middle from the isle's origin and its window places:
#   window.__daoFar={img,mask,cols,rows,isles:[{size,cx,cy,windows:[[x,y,w,h],...]}]}
# The colour of fully transparent pixels is filled in from the nearest drawn ones, so that filtering and
# mipmaps do not pull a dark fringe into the edges.

import base64
import io
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

TILE = 256
COLS, ROWS = 5, 2


def shrink(picture, size):
    """Resize in floating point with the colour weighted by alpha (straight alpha in, straight alpha out)."""
    data = np.asarray(picture.convert("RGBA"), dtype=np.float32) / 255.0
    data[..., :3] *= data[..., 3:4]
    out = np.stack([np.asarray(Image.fromarray(data[..., k], "F").resize((size, size), Image.LANCZOS)) for k in range(4)], axis=-1)
    alpha = np.clip(out[..., 3:4], 0.0, 1.0)
    out[..., :3] = np.where(alpha > 1e-3, out[..., :3] / np.maximum(alpha, 1e-3), 0.0)
    out[..., 3:4] = alpha
    return np.clip(out, 0.0, 1.0)


def bleed(tile, rounds=40):
    """Spread the colour of well-covered pixels into the faint and the transparent ones around them (a faint pixel's own colour is noise)."""
    known = (tile[..., 3] > 0.3).astype(np.float32)
    colour = tile[..., :3] * known[..., None]
    for _ in range(rounds):
        total = np.zeros_like(colour)
        weight = np.zeros_like(known)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            total += np.roll(colour, (dy, dx), axis=(0, 1))
            weight += np.roll(known, (dy, dx), axis=(0, 1))
        fill = (known == 0) & (weight > 0)
        colour[fill] = total[fill] / weight[fill][:, None]
        known[fill] = 1.0
    if (known == 0).any():
        colour[known == 0] = colour[known == 1].mean(axis=0)
    out = tile.copy()
    out[..., :3] = colour
    return out


def data_url(picture, **options):
    buffer = io.BytesIO()
    picture.save(buffer, "WEBP", method=6, **options)
    return "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode("ascii"), len(buffer.getvalue())


def main(source="blender/out/far_isles", target="dao-far.js"):
    source = Path(source)
    info = json.loads((source / "isles.json").read_text(encoding="utf-8"))
    atlas = np.zeros((ROWS * TILE, COLS * TILE, 4), dtype=np.float32)
    masks = np.zeros((TILE, COLS * TILE, 4), dtype=np.float32)
    isles = []
    for index, isle in enumerate(info["isles"]):
        across = slice(index * TILE, (index + 1) * TILE)
        atlas[:TILE, across] = bleed(shrink(Image.open(source / f"isle{index}_color.png"), TILE))
        atlas[TILE:, across] = bleed(shrink(Image.open(source / f"isle{index}_winter.png"), TILE))
        mask = shrink(Image.open(source / f"isle{index}_mask.png"), TILE)
        inside = mask[..., 3:4] > 0.5
        # the sun-only render on white: a face square to the sun comes out at 1/pi, so times pi is the share of full sun
        sun = shrink(Image.open(source / f"isle{index}_lit.png"), TILE)
        grey = sun[..., 0]
        share = np.where(grey <= 0.04045, grey / 12.92, ((grey + 0.055) / 1.055) ** 2.4) * np.pi
        masks[:, across, 0] = np.clip(share, 0.0, 1.0) * (sun[..., 3] > 0.5)
        masks[:, across, 1] = (mask[..., 1:2] * inside)[..., 0]
        masks[:, across, 2] = (mask[..., 2:3] * inside)[..., 0]
        masks[:, across, 3] = (mask[..., 0:1] * inside)[..., 0]
        isles.append({"size": isle["size"], "cx": isle["cx"], "cy": isle["cy"],
                      "windows": [[w["x"], w["y"], w["w"], w["h"]] for w in isle["windows"]]})
    colour_image = Image.fromarray((atlas * 255.0 + 0.5).astype(np.uint8), "RGBA")
    # the masks are smooth, so half the size is enough (it keeps the file within its budget)
    mask_image = Image.fromarray((masks * 255.0 + 0.5).astype(np.uint8), "RGBA").resize((COLS * TILE // 2, TILE // 2), Image.LANCZOS)
    colour_url, colour_bytes = data_url(colour_image, quality=80, alpha_quality=90, exact=True)
    mask_url, mask_bytes = data_url(mask_image, quality=70, alpha_quality=80, exact=True)
    payload = {"img": colour_url, "mask": mask_url, "cols": COLS, "rows": ROWS, "isles": isles}
    text = ("// Far isles as pictures: built by blender/far_isles.py and blender/pack_far_isles.py. Do not edit by hand.\n"
            "window.__daoFar=" + json.dumps(payload, separators=(",", ":")) + ";\n")
    Path(target).write_text(text, encoding="utf-8")
    colour_image.save(source / "atlas_color.png")
    mask_image.save(source / "atlas_mask.png")
    return {"file": str(target), "bytes": len(text.encode("utf-8")), "colourWebp": colour_bytes, "maskWebp": mask_bytes}


if __name__ == "__main__":
    print(main(*sys.argv[1:3]))
