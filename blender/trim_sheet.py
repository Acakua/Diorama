"""Architecture trim sheet for Dao Coi Nuoc (house, tower and later the small structures).

Run inside Blender:
    import runpy
    runpy.run_path(r"...\\blender\\trim_sheet.py")["main"](r"...\\blender\\out\\house")

The sheet is 1024 x 1024 px for 4 x 4 units (256 px per unit). Every strip tiles along U; V stays inside its strip.
The detail is authored as a height field and a colour field (numpy), built as a real displaced grid in the scene
"TrimSheet", and rendered straight down with Cycles: colour x ambient occlusion, and the surface normal.

Outputs: trim_albedo.png (sRGB), trim_normal.png (tangent space, +Y up), trim_mask.png (white = glowing glass),
trim_layout.json (strip rectangles in UV).
"""
import json
import os

import bpy
import numpy as np

SIZE = 1024
UNITS = 4.0
RNG = np.random.default_rng(7)

# strip name -> (first row, row count), rows counted from the bottom of the sheet
STRIPS = {
    "shingle": (0, 192),
    "slate": (192, 128),
    "course": (320, 160),
    "rubble": (480, 128),
    "plaster": (608, 128),
    "timber": (736, 64),
    "plank": (800, 96),
    "canvas": (896, 32),
    "paint": (928, 32),
    "iron": (960, 16),
    "glass": (976, 48),
}
SUBROWS = {"shingle": 4, "slate": 3, "course": 3, "plank": 3}


def srgb(hex_colour):
    value = hex_colour.lstrip("#")
    return np.array([int(value[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])


def to_linear(colour):
    colour = np.asarray(colour, dtype=np.float64)
    return np.where(colour <= 0.04045, colour / 12.92, ((colour + 0.055) / 1.055) ** 2.4)


def periodic_noise(height, width, cells_x, cells_y, seed):
    """Value noise that wraps along x; cells_x must divide the tiling period."""
    rng = np.random.default_rng(seed)
    lattice = rng.random((cells_y + 2, cells_x))
    xs = np.arange(width) / width * cells_x
    ys = np.arange(height) / max(height, 1) * cells_y
    x0 = np.floor(xs).astype(int)
    y0 = np.floor(ys).astype(int)
    fx = xs - x0
    fy = ys - y0
    fx = fx * fx * (3 - 2 * fx)
    fy = fy * fy * (3 - 2 * fy)
    x1 = (x0 + 1) % cells_x
    top = lattice[y0][:, x0] * (1 - fx) + lattice[y0][:, x1] * fx
    bottom = lattice[y0 + 1][:, x0] * (1 - fx) + lattice[y0 + 1][:, x1] * fx
    return top * (1 - fy)[:, None] + bottom * fy[:, None]


def fbm(height, width, cells_x, cells_y, seed, octaves=4):
    total = np.zeros((height, width))
    weight = 0.0
    for octave in range(octaves):
        scale = 2 ** octave
        total += periodic_noise(height, width, cells_x * scale, max(1, cells_y * scale), seed + octave * 17) / scale
        weight += 1 / scale
    return total / weight


def pillow(height, width, bevel_bottom, bevel_top, bevel_side):
    """Rounded-edge height profile of one element, 0 at the rim and 1 inside."""
    ys = np.arange(height)[:, None] + 0.5
    xs = np.arange(width)[None, :] + 0.5
    def ramp(distance, bevel):
        t = np.clip(distance / max(bevel, 1e-3), 0, 1)
        return t * t * (3 - 2 * t)
    return np.minimum(
        np.minimum(ramp(ys, bevel_bottom), ramp(height - ys, bevel_top)) * np.ones((1, width)),
        np.minimum(ramp(xs, bevel_side), ramp(width - xs, bevel_side)) * np.ones((height, 1)),
    )


def split_row(total, low, high):
    """Random element widths that fill exactly `total` px."""
    widths = []
    left = total
    while left > 0:
        width = int(RNG.integers(low, high + 1))
        if left - width < low:
            width = left
        widths.append(width)
        left -= width
    return widths


def author():
    colour = np.zeros((SIZE, SIZE, 3))
    height = np.zeros((SIZE, SIZE))
    mask = np.zeros((SIZE, SIZE))

    def element(row0, col0, rows, cols, base, bevels, lift, tilt_x=0.0, tilt_y=0.0, grain=None, origin=0):
        """Paint one rounded element; columns wrap around the sheet."""
        profile = pillow(rows, cols, *bevels)
        ys = (np.arange(rows)[:, None] / rows - 0.5)
        xs = (np.arange(cols)[None, :] / cols - 0.5)
        surface = lift * profile + (tilt_x * xs + tilt_y * ys) * profile
        if grain is not None:
            surface = surface + grain[row0 - origin:row0 - origin + rows][:, np.arange(col0, col0 + cols) % SIZE] * profile
        column_index = np.arange(col0, col0 + cols) % SIZE
        colour[row0:row0 + rows, column_index] = base[None, None, :] * (0.72 + 0.28 * profile[:, :, None])
        height[row0:row0 + rows, column_index] = surface

    # ---- shingles: four rows of worn wooden shingles, butt end at the bottom of each row
    row0, rows = STRIPS["shingle"]
    grain = (fbm(rows, SIZE, 128, 2, 11, 3) - 0.5) * 0.006
    moss = fbm(rows, SIZE, 8, 2, 21, 4)
    palette = [srgb(c) for c in ("#5a3a2a", "#644230", "#523426", "#6c4732", "#5e3c2a")]
    for sub in range(4):
        r0 = row0 + sub * 48
        col = int(RNG.integers(0, 30))
        for width in split_row(SIZE, 38, 62):
            base = palette[int(RNG.integers(0, 5))] * RNG.uniform(0.84, 1.14)
            if RNG.random() < 0.03:  # a newer shingle now and then, weathered enough not to read as a repeating dot
                base = srgb("#7d5334") * RNG.uniform(0.95, 1.1)
            short = int(RNG.integers(0, 5))
            element(r0 + short, col + 1, 48 - short, width - 2, base, (3.5, 1.0, 2.0), 0.020 + RNG.uniform(-0.004, 0.006),
                    RNG.uniform(-0.012, 0.012), -0.016 + RNG.uniform(-0.004, 0.004), grain, row0)
            col += width
    strip = colour[row0:row0 + rows]
    amount = np.clip((moss - 0.55) / 0.2, 0, 1)[:, :, None] * 0.55
    strip[:] = strip * (1 - amount) + srgb("#5f6c34")[None, None, :] * amount * (0.75 + 0.25 * (strip.mean(axis=2, keepdims=True) / 0.3))
    streak = fbm(rows, SIZE, 256, 1, 31, 2)[:, :, None]
    strip[:] = strip * (0.9 + 0.2 * streak)
    for sub in range(4):  # the part tucked under the row above is in shade
        top = row0 + sub * 48 + 48
        fade = np.linspace(1.0, 0.62, 9)[:, None, None]
        colour[top - 9:top] *= fade

    # ---- slate: three rows of blue-grey slates with clipped lower corners
    row0, rows = STRIPS["slate"]
    palette = [srgb(c) for c in ("#3d4250", "#454a59", "#363a46", "#4b4f5c")]
    edges = [0, 42, 85, 128]
    for sub in range(3):
        r0 = row0 + edges[sub]
        sub_rows = edges[sub + 1] - edges[sub]
        col = int(RNG.integers(0, 30))
        for width in split_row(SIZE, 34, 50):
            base = palette[int(RNG.integers(0, 4))] * RNG.uniform(0.86, 1.14)
            if RNG.random() < 0.07:
                base = base * 0.4 + srgb("#5b6a3a") * 0.6
            element(r0, col + 1, sub_rows, width - 2, base, (5.0, 1.0, 3.5), 0.014 + RNG.uniform(-0.003, 0.004),
                    RNG.uniform(-0.01, 0.01), -0.012)
            col += width
        colour[r0 + sub_rows - 8:r0 + sub_rows] *= np.linspace(1.0, 0.6, 8)[:, None, None]
    height[row0:row0 + rows] += (fbm(rows, SIZE, 64, 8, 41, 3) - 0.5) * 0.004
    colour[row0:row0 + rows] *= (0.92 + 0.16 * fbm(rows, SIZE, 128, 16, 43, 2))[:, :, None]

    # ---- coursed stone: three courses of squared stones in dark mortar
    row0, rows = STRIPS["course"]
    mortar = srgb("#5e5248")
    colour[row0:row0 + rows] = mortar[None, None, :] * (0.85 + 0.3 * fbm(rows, SIZE, 128, 16, 51, 2))[:, :, None]
    palette = [srgb(c) for c in ("#8f8880", "#7d766e", "#9b8f80", "#857a6e", "#968a7c")]
    bumps = (fbm(rows, SIZE, 64, 10, 53, 4) - 0.5) * 0.022
    edges = [0, 53, 107, 160]
    for sub in range(3):
        r0 = row0 + edges[sub]
        sub_rows = edges[sub + 1] - edges[sub]
        col = int(RNG.integers(0, 60))
        for width in split_row(SIZE, 70, 122):
            base = (palette[int(RNG.integers(0, 5))] * 0.6 + srgb("#8f8880") * 0.4) * RNG.uniform(0.94, 1.1)
            inset_top = int(RNG.integers(2, 6))
            inset_bottom = int(RNG.integers(2, 5))
            element(r0 + inset_bottom, col + 3, sub_rows - inset_bottom - inset_top, width - 6, base, (7.0, 7.0, 7.0),
                    0.034 + RNG.uniform(-0.006, 0.01), RNG.uniform(-0.01, 0.01), RNG.uniform(-0.008, 0.008), bumps, row0)
            col += width
    speck = fbm(rows, SIZE, 256, 40, 55, 2)[:, :, None]
    colour[row0:row0 + rows] *= 0.86 + 0.28 * speck
    lichen = np.clip((fbm(rows, SIZE, 16, 3, 57, 3) - 0.62) / 0.15, 0, 1)[:, :, None] * 0.35
    colour[row0:row0 + rows] = colour[row0:row0 + rows] * (1 - lichen) + srgb("#5f6c34")[None, None, :] * lichen

    # ---- rubble: rounder field stones of uneven height, for chimneys and footings
    row0, rows = STRIPS["rubble"]
    colour[row0:row0 + rows] = srgb("#6e6156")[None, None, :] * (0.88 + 0.2 * fbm(rows, SIZE, 128, 16, 61, 2))[:, :, None]
    bumps = (fbm(rows, SIZE, 48, 6, 63, 4) - 0.5) * 0.018
    warm = [srgb(c) for c in ("#8f8880", "#7d766e", "#8a8178", "#857a6e")]
    col = 0
    for block in split_row(SIZE, 120, 200):  # each block of columns gets its own row heights so courses do not line up
        cuts = sorted(RNG.choice(np.arange(30, 98), size=2, replace=False))
        if cuts[1] - cuts[0] < 26:
            cuts = [40, 84]
        bounds = [0, cuts[0], cuts[1], rows]
        for sub in range(3):
            sub_rows = bounds[sub + 1] - bounds[sub]
            inner = col
            for width in split_row(block, 44, 96):
                base = warm[int(RNG.integers(0, 4))] * RNG.uniform(0.95, 1.07)
                element(row0 + bounds[sub] + 2, inner + 2, sub_rows - 4, width - 4, base, (9.0, 9.0, 9.0),
                        0.026 + RNG.uniform(-0.006, 0.008), RNG.uniform(-0.01, 0.01), RNG.uniform(-0.008, 0.008), bumps, row0)
                inner += width
        col += block
    colour[row0:row0 + rows] *= (0.92 + 0.16 * fbm(rows, SIZE, 256, 32, 65, 2))[:, :, None]
    lichen = np.clip((fbm(rows, SIZE, 16, 3, 67, 3) - 0.6) / 0.15, 0, 1)[:, :, None] * 0.4
    colour[row0:row0 + rows] = colour[row0:row0 + rows] * (1 - lichen) + srgb("#5f6c34")[None, None, :] * lichen

    # ---- plaster: warm cream, trowelled, a little stained
    row0, rows = STRIPS["plaster"]
    mottle = fbm(rows, SIZE, 8, 1, 71, 5)
    fine = fbm(rows, SIZE, 256, 32, 73, 2)
    colour[row0:row0 + rows] = srgb("#e4d8bf")[None, None, :] * (0.9 + 0.12 * mottle + 0.05 * fine)[:, :, None]
    stain = np.clip((fbm(rows, SIZE, 16, 2, 75, 3) - 0.6) / 0.3, 0, 1)[:, :, None] * 0.16
    colour[row0:row0 + rows] = colour[row0:row0 + rows] * (1 - stain) + srgb("#a8926a")[None, None, :] * stain
    height[row0:row0 + rows] = (fbm(rows, SIZE, 32, 4, 77, 4) - 0.5) * 0.02 + (fine - 0.5) * 0.004

    # ---- timber: dark hewn beams, grain along U, a few checks
    row0, rows = STRIPS["timber"]
    streaks = fbm(rows, SIZE, 16, 12, 81, 4)
    grain = fbm(rows, SIZE, 32, 40, 83, 2)
    base_a, base_b = srgb("#4d3221"), srgb("#432c1d")
    blend = np.clip(streaks * 1.6 - 0.3, 0, 1)[:, :, None]
    colour[row0:row0 + rows] = (base_a * blend + base_b * (1 - blend)) * (0.82 + 0.4 * grain)[:, :, None]
    height[row0:row0 + rows] = (grain - 0.5) * 0.012
    for _ in range(14):
        r = int(RNG.integers(row0 + 6, row0 + rows - 6))
        c0 = int(RNG.integers(0, SIZE))
        length = int(RNG.integers(50, 170))
        cols = np.arange(c0, c0 + length) % SIZE
        wobble = (np.sin(np.arange(length) / 23.0 + RNG.uniform(0, 6)) * 1.5).astype(int)
        colour[r + wobble, cols] *= 0.45
        height[r + wobble, cols] -= 0.012

    # ---- planks: three warm boards with seams
    row0, rows = STRIPS["plank"]
    grain = fbm(rows, SIZE, 24, 36, 91, 3)
    for sub in range(3):
        r0 = row0 + sub * 32
        col = int(RNG.integers(0, 200))
        for width in split_row(SIZE, 300, 520):
            base = srgb(("#a0704c", "#915f40", "#aa7a55", "#865a3c")[int(RNG.integers(0, 4))]) * RNG.uniform(0.92, 1.08)
            element(r0, col, 32, width, base, (2.0, 2.0, 1.5), 0.012, 0.0, RNG.uniform(-0.004, 0.004))
            col += width
    colour[row0:row0 + rows] *= (0.82 + 0.36 * grain)[:, :, None]
    height[row0:row0 + rows] += (grain - 0.5) * 0.006

    # ---- canvas, neutral paint, iron
    row0, rows = STRIPS["canvas"]
    weave = (np.sin(np.arange(SIZE) * np.pi / 2)[None, :] * np.sin(np.arange(rows) * np.pi / 2)[:, None]) * 0.5 + 0.5
    folds = fbm(rows, SIZE, 8, 1, 101, 3)
    colour[row0:row0 + rows] = (np.array([0.93, 0.91, 0.86]) * (0.86 + 0.08 * weave + 0.1 * folds)[:, :, None])
    height[row0:row0 + rows] = weave * 0.002 + (folds - 0.5) * 0.012
    row0, rows = STRIPS["paint"]
    grain = fbm(rows, SIZE, 16, 20, 111, 3)
    colour[row0:row0 + rows] = np.array([0.94, 0.94, 0.94]) * (0.86 + 0.18 * grain)[:, :, None]
    height[row0:row0 + rows] = (grain - 0.5) * 0.004
    row0, rows = STRIPS["iron"]
    hammer = fbm(rows, SIZE, 128, 4, 121, 2)
    colour[row0:row0 + rows] = srgb("#2a2624")[None, None, :] * (0.8 + 0.5 * hammer)[:, :, None]
    height[row0:row0 + rows] = (hammer - 0.5) * 0.004

    # ---- glass: dark panes with a pale sheen; the mask makes them glow at night
    row0, rows = STRIPS["glass"]
    sheen = np.clip(np.sin((np.arange(SIZE)[None, :] + np.arange(rows)[:, None] * 1.4) / SIZE * np.pi * 16) * 0.5 + 0.5, 0, 1) ** 6
    vertical = np.linspace(0.85, 1.25, rows)[:, None]
    colour[row0:row0 + rows] = srgb("#1b2a33")[None, None, :] * vertical[:, :, None] + np.array([0.10, 0.13, 0.15]) * sheen[:, :, None] * 0.6
    mask[row0:row0 + rows] = 0.72 + 0.28 * fbm(rows, SIZE, 32, 4, 131, 3)
    height[row0:row0 + rows] = 0.0
    return np.clip(colour, 0, 1), height, mask


def build_scene(colour, height):
    name = "TrimSheet"
    old = bpy.data.scenes.get(name)
    if old:
        for obj in list(old.objects):
            bpy.data.objects.remove(obj, do_unlink=True)
        bpy.data.scenes.remove(old)
    scene = bpy.data.scenes.new(name)
    mesh = bpy.data.meshes.new("TrimGrid")
    # Vertices sit on pixel centres, so a grid of exactly SIZE x SIZE stops half a pixel short of the camera's frame and the
    # outermost columns and rows render half black: a dark seam wherever U wraps. PAD more columns (wrapped) and rows (repeated) close it.
    PAD = 3
    side = SIZE + 2 * PAD
    count = side * side
    step = UNITS / SIZE
    xs = (np.arange(side) - PAD + 0.5) * step
    grid_x, grid_y = np.meshgrid(xs, xs)
    source_x = (np.arange(side) - PAD) % SIZE
    source_y = np.clip(np.arange(side) - PAD, 0, SIZE - 1)
    height = height[source_y][:, source_x]
    colour = colour[source_y][:, source_x]
    coords = np.empty((count, 3), dtype=np.float32)
    coords[:, 0] = grid_x.ravel()
    coords[:, 1] = grid_y.ravel()
    coords[:, 2] = height.ravel()
    rows = np.arange(side - 1)
    base = (rows[:, None] * side + rows[None, :]).ravel()
    quads = np.stack([base, base + 1, base + side + 1, base + side], axis=1).astype(np.int32)
    mesh.vertices.add(count)
    mesh.vertices.foreach_set("co", coords.ravel())
    mesh.loops.add(quads.size)
    mesh.loops.foreach_set("vertex_index", quads.ravel())
    mesh.polygons.add(len(quads))
    mesh.polygons.foreach_set("loop_start", np.arange(0, quads.size, 4, dtype=np.int32))
    mesh.polygons.foreach_set("loop_total", np.full(len(quads), 4, dtype=np.int32))
    mesh.polygons.foreach_set("use_smooth", np.ones(len(quads), dtype=bool))
    mesh.update()
    mesh.validate()
    attribute = mesh.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    rgba = np.ones((count, 4), dtype=np.float32)
    rgba[:, :3] = to_linear(colour.reshape(-1, 3))
    attribute.data.foreach_set("color", rgba.ravel())
    obj = bpy.data.objects.new("TrimGrid", mesh)
    scene.collection.objects.link(obj)

    camera_data = bpy.data.cameras.new("TrimCamera")
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = UNITS
    camera = bpy.data.objects.new("TrimCamera", camera_data)
    camera.location = (UNITS / 2, UNITS / 2, 5.0)
    scene.collection.objects.link(camera)
    scene.camera = camera
    world = bpy.data.worlds.new("TrimWorld")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.0
    scene.world = world
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 24
    scene.cycles.use_denoising = False
    scene.render.resolution_x = SIZE
    scene.render.resolution_y = SIZE
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    return scene, obj


def material(kind):
    mat = bpy.data.materials.new("Trim" + kind)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    emission = nodes.new("ShaderNodeEmission")
    links.new(emission.outputs[0], out.inputs[0])
    if kind == "Albedo":
        attribute = nodes.new("ShaderNodeVertexColor")
        attribute.layer_name = "Col"
        occlusion = nodes.new("ShaderNodeAmbientOcclusion")
        occlusion.inputs["Distance"].default_value = 0.07
        occlusion.samples = 16
        ramp = nodes.new("ShaderNodeMath")
        ramp.operation = "MULTIPLY_ADD"
        ramp.inputs[1].default_value = 0.5
        ramp.inputs[2].default_value = 0.5
        links.new(occlusion.outputs["AO"], ramp.inputs[0])
        mix = nodes.new("ShaderNodeVectorMath")
        mix.operation = "SCALE"
        links.new(attribute.outputs["Color"], mix.inputs[0])
        links.new(ramp.outputs[0], mix.inputs["Scale"])
        links.new(mix.outputs[0], emission.inputs[0])
    else:
        geometry = nodes.new("ShaderNodeNewGeometry")
        scale = nodes.new("ShaderNodeVectorMath")
        scale.operation = "MULTIPLY_ADD"
        scale.inputs[1].default_value = (0.5, 0.5, 0.5)
        scale.inputs[2].default_value = (0.5, 0.5, 0.5)
        links.new(geometry.outputs["Normal"], scale.inputs[0])
        links.new(scale.outputs[0], emission.inputs[0])
    return mat


def main(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    colour, height, mask = author()
    scene, obj = build_scene(colour, height)
    for kind, view in (("Albedo", "Standard"), ("Normal", "Raw")):
        obj.data.materials.clear()
        obj.data.materials.append(material(kind))
        scene.view_settings.view_transform = view
        scene.view_settings.look = "None"
        scene.render.filepath = os.path.join(out_dir, f"trim_{kind.lower()}.png")
        bpy.ops.render.render(write_still=True, scene=scene.name)
    image = bpy.data.images.new("TrimMask", SIZE, SIZE, alpha=False, is_data=True)
    pixels = np.ones((SIZE, SIZE, 4), dtype=np.float32)
    pixels[:, :, :3] = mask[:, :, None]
    image.pixels.foreach_set(pixels.ravel())
    image.filepath_raw = os.path.join(out_dir, "trim_mask.png")
    image.file_format = "PNG"
    image.save()
    bpy.data.images.remove(image)
    layout = {name: [row0 / SIZE, (row0 + rows) / SIZE, SUBROWS.get(name, 1)] for name, (row0, rows) in STRIPS.items()}
    with open(os.path.join(out_dir, "trim_layout.json"), "w", encoding="utf-8") as handle:
        json.dump({"size": SIZE, "units": UNITS, "strips": layout}, handle, indent=1)
    return {"strips": layout}
