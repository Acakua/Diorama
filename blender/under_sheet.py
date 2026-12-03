"""Trim sheet for the island's underside (soil, slate beds, warm rock beds, plain rock, root bark, leaves, crystal vein).

Run inside Blender:
    import runpy
    runpy.run_path(r"...\\blender\\under_sheet.py")["main"](r"...\\blender\\out\\under")

Same method as trim_sheet.py, whose helpers are reused: the detail is authored as a height field and a colour field
(numpy), built as a real displaced grid and rendered straight down with Cycles (colour x ambient occlusion, and the
surface normal). The sheet is 1024 x 1024 px; every strip tiles along U. On the island one U tile is 10.24 units
(100 px per unit), see under.py.

Outputs: under_albedo.png (sRGB), under_normal.png (tangent space, +Y up), under_mask.png (white = glows),
under_layout.json (strip rectangles in UV).
"""
import json
import os
import runpy

import bpy
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
T = runpy.run_path(os.path.join(HERE, "trim_sheet.py"))
SIZE = T["SIZE"]
fbm = T["fbm"]
srgb = T["srgb"]

# strip name -> (first row, row count), rows counted from the bottom of the sheet
STRIPS = {
    "soil": (0, 176),
    "slate": (176, 240),
    "warm": (416, 240),
    "facet": (656, 144),
    "bark": (800, 64),
    "leaf": (864, 48),
    "glow": (912, 112),
}
FACET_GREY = 0.62  # sRGB grey of the plain rock strip: a vertex tint on it is colour / lin(FACET_GREY)


def split(total, low, high, rng):
    """Random element widths that fill exactly `total` px."""
    widths = []
    left = total
    while left > 0:
        width = int(rng.integers(low, high + 1))
        if left - width < low:
            width = left
        widths.append(width)
        left -= width
    return widths


def author():
    rng = np.random.default_rng(23)
    colour = np.zeros((SIZE, SIZE, 3))
    height = np.zeros((SIZE, SIZE))
    mask = np.zeros((SIZE, SIZE))

    def crack(row0, rows, start_row, start_col, length, depth, drift=0.6, wide=1, dark=0.5):
        """A wandering crack, mostly across the beds."""
        r, c = float(start_row), float(start_col)
        heading = rng.uniform(-0.5, 0.5)
        for _ in range(length):
            heading = np.clip(heading + rng.uniform(-drift, drift) * 0.5, -1.2, 1.2)
            r += 1.0
            c += heading
            ri = int(r)
            if ri < row0 + 1 or ri >= row0 + rows - 1:
                break
            for w in range(-wide, wide + 1):
                ci = int(c + w) % SIZE
                fall = 1.0 - abs(w) / (wide + 1)
                height[ri, ci] -= depth * fall
                colour[ri, ci] *= 1.0 - (1.0 - dark) * fall

    def beds(name, bed_low, bed_high, wave, joint_low, joint_high, palette, lifts, bevel_v, bevel_h, lean_max, seed, shade=0.34):
        """Natural strata: beds with wavy boundaries, cut into blocks by leaning joints; some blocks have broken out."""
        row0, rows = STRIPS[name]
        thick = split(rows, bed_low, bed_high, rng)
        count = len(thick)
        edges = np.concatenate([[0.0], np.cumsum(thick)])
        bounds = [np.zeros(SIZE)]
        for k in range(1, count):
            curve = edges[k] + (fbm(1, SIZE, 4, 1, seed + k * 7, 3)[0] - 0.5) * 2 * wave
            curve += (fbm(1, SIZE, 48, 1, seed + k * 7 + 3, 2)[0] - 0.5) * wave * 0.5
            curve = np.maximum(curve, bounds[-1] + 4)
            bounds.append(np.minimum(curve, rows - 4.0 * (count - k)))
        bounds.append(np.full(SIZE, float(rows)))
        table = np.stack(bounds)
        yy = (np.arange(rows)[:, None] + 0.5) * np.ones((1, SIZE))
        columns = np.arange(SIZE)[None, :] * np.ones((rows, 1))
        bed = np.zeros((rows, SIZE), dtype=int)
        for k in range(1, count):
            bed += (yy >= table[k][None, :]).astype(int)
        column_index = np.arange(SIZE)[None, :].repeat(rows, axis=0)
        lower = table[bed, column_index]
        upper = table[bed + 1, column_index]
        rough = fbm(rows, SIZE, 96, max(2, rows // 12), seed + 901, 2) - 0.5
        strip_colour = np.zeros((rows, SIZE, 3))
        strip_height = np.zeros((rows, SIZE))
        for k in range(count):
            inside = bed == k
            if not inside.any():
                continue
            joints = np.cumsum(split(SIZE, joint_low, joint_high, rng)).astype(float)
            joints = (joints + rng.uniform(0, SIZE)) % SIZE
            joints.sort()
            lean = (fbm(1, SIZE, 6, 1, seed + 400 + k * 5, 2)[0] - 0.5) * 2 * lean_max
            middle = (lower + upper) / 2
            warped = (columns + lean[None, :] * (yy - middle)) % SIZE
            block = np.searchsorted(joints, warped) % len(joints)
            right = joints[block]
            left = joints[(block - 1) % len(joints)]
            to_right = (right - warped) % SIZE
            to_left = (warped - left) % SIZE
            across = np.minimum(yy - lower, upper - yy) / bevel_v
            along = np.minimum(to_left, to_right) / bevel_h
            edge = np.clip(np.minimum(across, along) + rough * 0.7, 0, 1)
            profile = edge * edge * (3 - 2 * edge)
            bed_tone = rng.uniform(0.84, 1.16)
            bed_lift = rng.uniform(*lifts)
            tones = np.stack([palette[int(rng.integers(0, len(palette)))] * bed_tone * rng.uniform(0.9, 1.1) for _ in joints])
            block_lift = bed_lift + rng.uniform(-0.008, 0.008, len(joints))
            broken = rng.random(len(joints)) < 0.07
            block_lift[broken] = -0.02
            tones[broken] *= 0.6
            tilt = rng.uniform(-0.00012, 0.00012, len(joints))
            value = tones[block] * (1 - shade + shade * profile[:, :, None])
            relief = (block_lift[block] + tilt[block] * (to_left - to_right)) * profile
            strip_colour[inside] = value[inside]
            strip_height[inside] = relief[inside]
        colour[row0:row0 + rows] = strip_colour
        height[row0:row0 + rows] = strip_height
        return row0, rows

    # ---- soil: dark earth with clods, pebbles and fine roots; the top rows are humus under the turf
    row0, rows = STRIPS["soil"]
    lumps = fbm(rows, SIZE, 16, 3, 201, 5)
    fine = fbm(rows, SIZE, 128, 22, 211, 3)
    earth = srgb("#4d3221")[None, None, :] * (0.72 + 0.5 * lumps)[:, :, None]
    dark_part = np.clip((lumps - 0.4) / 0.35, 0, 1)[:, :, None] * 0.4
    earth = earth * (1 - dark_part) + srgb("#432c1d")[None, None, :] * dark_part
    colour[row0:row0 + rows] = earth * (0.88 + 0.24 * fine)[:, :, None]
    height[row0:row0 + rows] = (lumps - 0.5) * 0.05 + (fine - 0.5) * 0.012
    clods = fbm(rows, SIZE, 64, 11, 221, 2)
    bump = np.clip((clods - 0.46) / 0.3, 0, 1)
    height[row0:row0 + rows] += bump * 0.014
    colour[row0:row0 + rows] *= (0.9 + 0.22 * bump)[:, :, None]
    for _ in range(44):  # pebbles
        radius_x, radius_y = rng.uniform(3, 9), rng.uniform(2.5, 6)
        cy, cx = int(rng.integers(row0 + 10, row0 + rows - 26)), int(rng.integers(0, SIZE))
        tone = srgb(("#8f8880", "#7d766e", "#77706a", "#5c5f6c")[int(rng.integers(0, 4))]) * rng.uniform(0.5, 0.78)
        span_y, span_x = int(radius_y) + 2, int(radius_x) + 2
        for dy in range(-span_y, span_y + 1):
            for dx in range(-span_x, span_x + 1):
                d = (dx / radius_x) ** 2 + (dy / radius_y) ** 2
                if d < 1.0:
                    rr, cc = cy + dy, (cx + dx) % SIZE
                    dome = (1 - d) ** 0.5
                    colour[rr, cc] = tone * (0.62 + 0.38 * dome)
                    height[rr, cc] = max(height[rr, cc], 0.006 + 0.022 * dome)
    for _ in range(46):  # fine roots: pale threads wandering down and sideways
        r, c = float(rng.integers(row0 + 30, row0 + rows - 4)), float(rng.integers(0, SIZE))
        heading = rng.uniform(-1.4, 1.4)
        tone = srgb("#8a6a48") * rng.uniform(0.75, 1.1)
        for step in range(int(rng.integers(30, 120))):
            heading = np.clip(heading + rng.uniform(-0.35, 0.35), -2.2, 2.2)
            r -= 0.55
            c += heading * 0.6
            ri, ci = int(r), int(c) % SIZE
            if ri < row0 + 2:
                break
            colour[ri, ci] = colour[ri, ci] * 0.35 + tone * 0.65
            height[ri, ci] += 0.008
    top = np.clip((np.arange(rows) - (rows - 26)) / 26.0, 0, 1)[:, None]  # humus under the turf
    colour[row0:row0 + rows] = colour[row0:row0 + rows] * (1 - 0.42 * top[:, :, None])

    # ---- slate: thin blue-grey beds, staggered joints, a rusty seam now and then
    slate = [srgb(c) for c in ("#3d4250", "#454a59", "#363a46", "#4b4f5c", "#414656")]
    row0, rows = beds("slate", 8, 26, 5.0, 90, 330, slate, (0.0, 0.04), 2.6, 3.0, 0.5, 500)
    lamination = fbm(rows, SIZE, 6, 60, 231, 2)
    colour[row0:row0 + rows] *= (0.86 + 0.28 * lamination)[:, :, None]
    height[row0:row0 + rows] += (lamination - 0.5) * 0.006
    seam = np.clip((fbm(rows, SIZE, 2, 9, 241, 2) - 0.64) / 0.06, 0, 1)[:, :, None] * 0.5
    colour[row0:row0 + rows] = colour[row0:row0 + rows] * (1 - seam) + srgb("#6f5444")[None, None, :] * seam
    for _ in range(16):
        crack(row0, rows, row0 + int(rng.integers(0, rows - 30)), int(rng.integers(0, SIZE)), int(rng.integers(24, 90)), 0.018, wide=1, dark=0.6)

    # ---- warm rock: thicker blocky beds of grey-brown stone, cracks, lichen and stains
    warm = [srgb(c) for c in ("#8f8880", "#7d766e", "#77706a", "#968c82", "#857c72")]
    row0, rows = beds("warm", 44, 96, 15.0, 170, 460, warm, (0.0, 0.06), 6.0, 4.5, 0.95, 700, shade=0.24)
    bands = fbm(rows, SIZE, 3, 26, 705, 3)
    colour[row0:row0 + rows] *= (0.9 + 0.2 * bands)[:, :, None]
    height[row0:row0 + rows] += (bands - 0.5) * 0.008
    mottle = fbm(rows, SIZE, 32, 8, 251, 4)
    colour[row0:row0 + rows] *= (0.84 + 0.32 * mottle)[:, :, None]
    height[row0:row0 + rows] += (mottle - 0.5) * 0.012
    stain = np.clip((fbm(rows, SIZE, 8, 3, 261, 3) - 0.6) / 0.15, 0, 1)[:, :, None] * 0.32
    colour[row0:row0 + rows] = colour[row0:row0 + rows] * (1 - stain) + srgb("#6f4a33")[None, None, :] * stain
    lichen = np.clip((fbm(rows, SIZE, 16, 4, 271, 4) - 0.66) / 0.1, 0, 1)[:, :, None] * 0.24
    colour[row0:row0 + rows] = colour[row0:row0 + rows] * (1 - lichen) + srgb("#6b7440")[None, None, :] * lichen
    for _ in range(13):
        crack(row0, rows, row0 + int(rng.integers(0, rows - 40)), int(rng.integers(0, SIZE)), int(rng.integers(40, 150)), 0.024, wide=1, dark=0.6)

    # ---- plain rock: neutral grey, no bedding; tinted by vertex colour (shards, ledges, the core)
    row0, rows = STRIPS["facet"]
    broad = fbm(rows, SIZE, 8, 2, 281, 5)
    grit = fbm(rows, SIZE, 96, 14, 291, 3)
    colour[row0:row0 + rows] = FACET_GREY * (0.8 + 0.3 * broad + 0.12 * (grit - 0.5))[:, :, None] * np.ones(3)[None, None, :]
    height[row0:row0 + rows] = (broad - 0.5) * 0.045 + (grit - 0.5) * 0.008
    chips = np.clip((fbm(rows, SIZE, 48, 8, 301, 3) - 0.58) / 0.14, 0, 1)
    height[row0:row0 + rows] -= chips * 0.008
    colour[row0:row0 + rows] *= (1 - 0.07 * chips)[:, :, None]
    for _ in range(10):
        crack(row0, rows, row0 + int(rng.integers(0, rows - 30)), int(rng.integers(0, SIZE)), int(rng.integers(30, 110)), 0.02, drift=0.9, wide=1, dark=0.62)

    # ---- bark: root bark, the grain runs along U
    row0, rows = STRIPS["bark"]
    long_grain = fbm(rows, SIZE, 6, 14, 311, 4)
    knots = fbm(rows, SIZE, 24, 3, 321, 3)
    colour[row0:row0 + rows] = srgb("#54392a")[None, None, :] * (0.62 + 0.62 * long_grain + 0.2 * (knots - 0.5))[:, :, None]
    height[row0:row0 + rows] = (long_grain - 0.5) * 0.03 + (knots - 0.5) * 0.008

    # ---- leaf: mottled green for moss cushions and vine leaves
    row0, rows = STRIPS["leaf"]
    patch = fbm(rows, SIZE, 32, 3, 331, 4)
    speck = fbm(rows, SIZE, 128, 8, 341, 2)
    green = srgb("#5f6c34")[None, None, :] * (0.7 + 0.5 * patch)[:, :, None]
    pale = srgb("#8a9a4c")[None, None, :]
    amount = np.clip((speck - 0.6) / 0.15, 0, 1)[:, :, None] * 0.4
    colour[row0:row0 + rows] = green * (1 - amount) + pale * amount
    height[row0:row0 + rows] = (patch - 0.5) * 0.02 + (speck - 0.5) * 0.008

    # ---- glow: a seam of pale violet crystal in dark rock; the mask is how much each texel glows
    row0, rows = STRIPS["glow"]
    rock = fbm(rows, SIZE, 16, 3, 351, 4)
    colour[row0:row0 + rows] = srgb("#37323d")[None, None, :] * (0.7 + 0.6 * rock)[:, :, None]
    height[row0:row0 + rows] = (rock - 0.5) * 0.02
    mask[row0:row0 + rows] = 0.24
    palette = [srgb(c) for c in ("#c9a8ff", "#b592f6", "#d9c4ff", "#a184ee")]
    for _ in range(190):  # upright crystal slivers, thicker towards the middle of the strip
        cy = row0 + rows / 2 + rng.normal(0, rows * 0.2)
        cx = rng.uniform(0, SIZE)
        half_h, half_w = rng.uniform(7, 24), rng.uniform(2.2, 6.5)
        lean = rng.uniform(-0.45, 0.45)
        tone = palette[int(rng.integers(0, 4))] * rng.uniform(0.8, 1.05)
        for dy in range(int(-half_h), int(half_h) + 1):
            rr = int(cy + dy)
            if rr < row0 + 2 or rr >= row0 + rows - 2:
                continue
            taper = 1.0 - abs(dy) / half_h
            width = half_w * min(1.0, taper * 2.2)
            for dx in range(int(-width) - 1, int(width) + 2):
                if abs(dx) > width:
                    continue
                cc = int(cx + dx + lean * dy) % SIZE
                side = 0.78 if dx < 0 else 1.0
                colour[rr, cc] = tone * side
                height[rr, cc] = 0.01 + 0.03 * (1 - abs(dx) / (width + 0.5))
                mask[rr, cc] = 0.55 + 0.45 * taper
    return np.clip(colour, 0, 1), height, mask


def main(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    colour, height, mask = author()
    scene, obj = T["build_scene"](colour, height)
    for kind, view in (("Albedo", "Standard"), ("Normal", "Raw")):
        obj.data.materials.clear()
        obj.data.materials.append(T["material"](kind))
        scene.view_settings.view_transform = view
        scene.view_settings.look = "None"
        scene.render.filepath = os.path.join(out_dir, f"under_{kind.lower()}.png")
        bpy.ops.render.render(write_still=True, scene=scene.name)
    image = bpy.data.images.new("UnderMask", SIZE, SIZE, alpha=False, is_data=True)
    pixels = np.ones((SIZE, SIZE, 4), dtype=np.float32)
    pixels[:, :, :3] = mask[:, :, None]
    image.pixels.foreach_set(pixels.ravel())
    image.filepath_raw = os.path.join(out_dir, "under_mask.png")
    image.file_format = "PNG"
    image.save()
    bpy.data.images.remove(image)
    layout = {name: [row0 / SIZE, (row0 + rows) / SIZE, 1] for name, (row0, rows) in STRIPS.items()}
    with open(os.path.join(out_dir, "under_layout.json"), "w", encoding="utf-8") as handle:
        json.dump({"size": SIZE, "strips": layout, "facetGrey": FACET_GREY}, handle, indent=1)
    return {"strips": layout}
