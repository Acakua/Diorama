"""Cobbled paths for Dao Coi Nuoc: a baked cobble strip and the loose stones that stand proud of it.

Run inside Blender:
    import runpy
    runpy.run_path(r"...\\blender\\paths.py")["main"](r"...\\blender\\out\\paths")

The sheet is 1024 x 256 px for 4 x 1 units (256 px per unit) and tiles along U.
  rows   0..191  the path, 0.75 wide: field stones set in dark soil, small and mossy towards the ragged edges;
                 alpha 0 where the ground shows through, so the strip has no ruled border
  rows 192..239  bare stone, for the loose stones
  rows 240..255  neutral paint, for the flowers beside the path
The cobbles are authored as a height field and a colour field, built as a displaced grid in the scene "PathSheet"
and rendered straight down with Cycles (colour x ambient occlusion, then the normal).
Two loose-stone meshes (near and far level) are modelled with bmesh and written out as plain arrays.

Outputs: cobble_albedo.png (RGBA), cobble_normal.png, stones.json.
"""
import json
import math
import os

import bmesh
import bpy
import numpy as np

WIDTH, HEIGHT = 1024, 256
UNITS = 4.0
PATH_ROWS = 192
STONE_ROWS = (192, 240)
PAINT_ROWS = (240, 256)
RNG = np.random.default_rng(11)


def srgb(hex_colour):
    value = hex_colour.lstrip("#")
    return np.array([int(value[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])


def to_linear(colour):
    colour = np.asarray(colour, dtype=np.float64)
    return np.where(colour <= 0.04045, colour / 12.92, ((colour + 0.055) / 1.055) ** 2.4)


def periodic_noise(height, width, cells_x, cells_y, seed):
    rng = np.random.default_rng(seed)
    lattice = rng.random((cells_y + 2, cells_x))
    xs = np.arange(width) / width * cells_x
    ys = np.arange(height) / max(height, 1) * cells_y
    x0, y0 = np.floor(xs).astype(int), np.floor(ys).astype(int)
    fx, fy = xs - x0, ys - y0
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    x1 = (x0 + 1) % cells_x
    top = lattice[y0][:, x0] * (1 - fx) + lattice[y0][:, x1] * fx
    bottom = lattice[y0 + 1][:, x0] * (1 - fx) + lattice[y0 + 1][:, x1] * fx
    return top * (1 - fy)[:, None] + bottom * fy[:, None]


def fbm(height, width, cells_x, cells_y, seed, octaves=4):
    total, weight = np.zeros((height, width)), 0.0
    for octave in range(octaves):
        scale = 2 ** octave
        total += periodic_noise(height, width, cells_x * scale, max(1, cells_y * scale), seed + octave * 17) / scale
        weight += 1 / scale
    return total / weight


def author():
    colour = np.zeros((HEIGHT, WIDTH, 3))
    height = np.zeros((HEIGHT, WIDTH))
    alpha = np.ones((HEIGHT, WIDTH))
    middle = PATH_ROWS / 2

    # ---- stone seeds: big in the middle of the path, small towards the edges; x wraps
    seeds = []
    for _ in range(9000):
        x, y = RNG.uniform(0, WIDTH), RNG.uniform(14, PATH_ROWS - 14)
        off = abs(y - middle) / middle
        radius = 21.0 - 9.0 * off + RNG.uniform(-2.5, 4.0)
        if y < radius + 12 or y > PATH_ROWS - radius - 12:
            continue
        ok = True
        for sx, sy, sr in seeds:
            dx = abs(x - sx)
            dx = min(dx, WIDTH - dx)
            if dx * dx + (y - sy) ** 2 < (0.86 * (radius + sr)) ** 2:
                ok = False
                break
        if ok:
            seeds.append((x, y, radius))
    seeds = np.array(seeds)
    count = len(seeds)
    off_centre = np.abs(seeds[:, 1] - middle) / middle
    # the core is always paved; towards the edge more and more stones are missing
    keep = RNG.random(count) > np.clip((off_centre - 0.52) / 0.36, 0, 1) ** 1.3
    palette = np.array([srgb(c) for c in ("#8f8880", "#7d766e", "#9b8f80", "#857a6e", "#8a8178")])
    base = palette[RNG.integers(0, len(palette), count)] * RNG.uniform(0.9, 1.1, count)[:, None]
    slate = RNG.random(count) < 0.12
    base[slate] = srgb("#6f6c70") * RNG.uniform(0.92, 1.08, slate.sum())[:, None]
    lift = RNG.uniform(0.028, 0.05, count) * (1.0 - 0.35 * off_centre)
    tilt = RNG.uniform(-0.012, 0.012, (count, 2))

    ys, xs = np.mgrid[0:PATH_ROWS, 0:WIDTH].astype(np.float32)
    # a gentle warp of the plane before the cells are measured rounds the stones' outlines
    warp_x = (fbm(PATH_ROWS, WIDTH, 32, 6, 51, 3) - 0.5) * 16.0
    warp_y = (fbm(PATH_ROWS, WIDTH, 32, 6, 53, 3) - 0.5) * 16.0
    xw, yw = xs + warp_x.astype(np.float32), ys + warp_y.astype(np.float32)
    first = np.full((PATH_ROWS, WIDTH), 1e9, dtype=np.float32)
    second = np.full((PATH_ROWS, WIDTH), 1e9, dtype=np.float32)
    owner = np.zeros((PATH_ROWS, WIDTH), dtype=np.int32)
    for index, (sx, sy, sr) in enumerate(seeds):
        dx = np.abs(xw - sx) % WIDTH
        dx = np.minimum(dx, WIDTH - dx)
        # larger stones claim more ground: distance is measured in stone radii
        d = np.sqrt(dx * dx + (yw - sy) ** 2) / sr
        closer = d < first
        second = np.where(closer, first, np.minimum(second, d))
        owner = np.where(closer, index, owner)
        first = np.where(closer, d, first)
    radius_px = seeds[owner, 2]
    edge = (second - first) * radius_px * 0.5           # px to the joint
    joint = 2.6
    profile = np.clip((edge - joint) / 8.0, 0, 1)
    profile = profile * profile * (3 - 2 * profile)
    kept = keep[owner]
    # a cell at the rim of the path would run on to the border of the strip: a stone ends a little past its own radius
    reach = np.clip((1.22 - first) / 0.22, 0, 1)
    profile = profile * reach * reach * (3 - 2 * reach)
    kept = kept & (first < 1.3)
    stone = kept & (edge > joint) & (profile > 0.02)

    grain = fbm(PATH_ROWS, WIDTH, 256, 48, 31, 3)
    bumps = fbm(PATH_ROWS, WIDTH, 96, 18, 33, 4)
    soil = srgb("#4d3221")[None, None, :] * (0.78 + 0.5 * fbm(PATH_ROWS, WIDTH, 128, 24, 35, 3))[:, :, None]
    rel_x = (xs - seeds[owner, 0] + WIDTH / 2) % WIDTH - WIDTH / 2
    rel_y = ys - seeds[owner, 1]
    stone_colour = base[owner] * (0.8 + 0.2 * profile + 0.16 * (grain - 0.5) * 2)[:, :, None]
    # moss creeps in from the edges and sits in the joints
    off_px = np.abs(ys - middle) / middle
    moss_noise = fbm(PATH_ROWS, WIDTH, 24, 5, 37, 4)
    moss = np.clip((off_px - 0.33) / 0.4, 0, 1) * np.clip((moss_noise - 0.3) / 0.3, 0, 1)
    moss = np.maximum(moss, np.clip((moss_noise - 0.62) / 0.2, 0, 1) * 0.6) * (1 - 0.55 * profile)
    stone_colour = stone_colour * (1 - 0.7 * moss[:, :, None]) + srgb("#5f6c34")[None, None, :] * 0.7 * moss[:, :, None]
    soil_moss = np.clip((off_px - 0.3) / 0.5, 0, 1)[:, :, None] * 0.5
    soil = soil * (1 - soil_moss) + srgb("#566f2c")[None, None, :] * soil_moss * 0.8
    colour[:PATH_ROWS] = np.where(stone[:, :, None], stone_colour, soil)
    stone_height = (lift[owner] + tilt[owner, 0] * rel_x / 20.0 + tilt[owner, 1] * rel_y / 20.0) * profile + (bumps - 0.5) * 0.008 * profile
    height[:PATH_ROWS] = np.where(stone, stone_height, (bumps - 0.5) * 0.006)
    # Outside the kept stones there is an apron of soil that turns to moss and fades out: the alpha is a blurred copy of the
    # paved area, broken up with noise, so the path has no cut edge and lies in the ground instead of on it.
    paved = kept.astype(np.float64)
    for axis in (1, 0, 1, 0):
        total = np.zeros_like(paved)
        for shift in range(-7, 8):
            moved = np.roll(paved, shift, axis=axis)
            if axis == 0:  # no wrap across the width of the path
                if shift > 0:
                    moved[:shift] = 0
                elif shift < 0:
                    moved[shift:] = 0
            total += moved
        paved = total / 15.0
    ragged = paved + (fbm(PATH_ROWS, WIDTH, 48, 9, 55, 3) - 0.5) * 0.3
    soft = np.clip((ragged - 0.2) / 0.5, 0, 1)
    soft = soft * soft * (3 - 2 * soft)
    margin = np.minimum(ys, PATH_ROWS - 1 - ys)
    soft *= np.clip((margin - 2.0) / 10.0, 0, 1)
    apron = np.clip(1.0 - paved * 1.15, 0, 1)[:, :, None]
    apron_colour = soil * (1 - 0.75 * apron) + srgb("#566f2c")[None, None, :] * 0.75 * apron * (0.8 + 0.4 * moss_noise[:, :, None])
    colour[:PATH_ROWS] = np.where(stone[:, :, None], colour[:PATH_ROWS], apron_colour)
    alpha[:PATH_ROWS] = np.maximum(soft, stone * np.clip(profile * 3.0, 0, 1))

    # ---- bare stone for the loose stones
    r0, r1 = STONE_ROWS
    speck = fbm(r1 - r0, WIDTH, 256, 12, 41, 3)
    blotch = fbm(r1 - r0, WIDTH, 24, 2, 43, 3)
    colour[r0:r1] = srgb("#8a8279")[None, None, :] * (0.84 + 0.2 * speck + 0.14 * blotch)[:, :, None]
    lichen = np.clip((fbm(r1 - r0, WIDTH, 32, 3, 45, 3) - 0.6) / 0.15, 0, 1)[:, :, None] * 0.4
    colour[r0:r1] = colour[r0:r1] * (1 - lichen) + srgb("#5f6c34")[None, None, :] * lichen
    height[r0:r1] = (fbm(r1 - r0, WIDTH, 96, 6, 47, 4) - 0.5) * 0.012
    # ---- neutral paint for the flowers
    p0, p1 = PAINT_ROWS
    colour[p0:p1] = 0.94
    height[p0:p1] = 0.0
    return np.clip(colour, 0, 1), height, alpha


def build_scene(colour, height):
    name = "PathSheet"
    old = bpy.data.scenes.get(name)
    if old:
        for obj in list(old.objects):
            bpy.data.objects.remove(obj, do_unlink=True)
        bpy.data.scenes.remove(old)
    scene = bpy.data.scenes.new(name)
    mesh = bpy.data.meshes.new("PathGrid")
    # Vertices sit on pixel centres, so a grid of exactly WIDTH x HEIGHT stops half a pixel short of the camera's frame and the
    # outermost columns and rows render half black. PAD more columns (wrapped, the strip tiles along U) and rows (repeated) close it.
    PAD = 3
    cols, rows = WIDTH + 2 * PAD, HEIGHT + 2 * PAD
    count = cols * rows
    step = UNITS / WIDTH
    grid_x, grid_y = np.meshgrid((np.arange(cols) - PAD + 0.5) * step, (np.arange(rows) - PAD + 0.5) * step)
    source_x = (np.arange(cols) - PAD) % WIDTH
    source_y = np.clip(np.arange(rows) - PAD, 0, HEIGHT - 1)
    height = height[source_y][:, source_x]
    colour = colour[source_y][:, source_x]
    coords = np.empty((count, 3), dtype=np.float32)
    coords[:, 0], coords[:, 1], coords[:, 2] = grid_x.ravel(), grid_y.ravel(), height.ravel()
    base = (np.arange(rows - 1)[:, None] * cols + np.arange(cols - 1)[None, :]).ravel()
    quads = np.stack([base, base + 1, base + cols + 1, base + cols], axis=1).astype(np.int32)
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
    obj = bpy.data.objects.new("PathGrid", mesh)
    scene.collection.objects.link(obj)
    camera_data = bpy.data.cameras.new("PathCamera")
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = UNITS
    camera = bpy.data.objects.new("PathCamera", camera_data)
    camera.location = (UNITS / 2, UNITS * HEIGHT / WIDTH / 2, 5.0)
    scene.collection.objects.link(camera)
    scene.camera = camera
    world = bpy.data.worlds.new("PathWorld")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.0
    scene.world = world
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 24
    scene.cycles.use_denoising = False
    scene.render.resolution_x, scene.render.resolution_y = WIDTH, HEIGHT
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    return scene, obj


def material(kind):
    mat = bpy.data.materials.new("Path" + kind)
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
        occlusion.inputs["Distance"].default_value = 0.06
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


def loose_stone(sides, seed):
    """A low rounded cobble of radius 1 and height 1 (the page scales it), open underneath.

    Returned in the page's axes (y up): positions, rounded normals, UVs into the bare-stone rows, occlusion colour, indices.
    """
    rng = np.random.default_rng(seed)
    bm = bmesh.new()
    bottom, shoulder = [], []
    for k in range(sides):
        angle = 2 * math.pi * k / sides + rng.uniform(-0.12, 0.12)
        r = rng.uniform(0.86, 1.08)
        bottom.append(bm.verts.new((math.cos(angle) * r, math.sin(angle) * r, 0.0)))
        shoulder.append(bm.verts.new((math.cos(angle) * r * 0.72, math.sin(angle) * r * 0.72, rng.uniform(0.78, 0.9))))
    top = bm.verts.new((rng.uniform(-0.1, 0.1), rng.uniform(-0.1, 0.1), 1.0))
    for k in range(sides):
        n = (k + 1) % sides
        bm.faces.new((bottom[k], bottom[n], shoulder[n], shoulder[k]))
        bm.faces.new((shoulder[k], shoulder[n], top))
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bm.normal_update()
    bm.verts.ensure_lookup_table()
    v0, v1 = STONE_ROWS[0] / HEIGHT, STONE_ROWS[1] / HEIGHT
    positions, normals, uvs, colours = [], [], [], []
    for vert in bm.verts:
        x, y, z = vert.co
        positions.extend([round(x, 4), round(z, 4), round(-y, 4)])
        # a stone is rounder than its few faces: take the normal of a low dome
        nx, ny, nz = x * 0.8, y * 0.8, 0.35 + z * 0.9
        length = math.sqrt(nx * nx + ny * ny + nz * nz)
        normals.extend([round(nx / length, 3), round(nz / length, 3), round(-ny / length, 3)])
        uvs.extend([round(0.03 + (x + 1.1) * 0.02, 4), round(v0 + 0.02 + (y + 1.1) / 2.2 * (v1 - v0 - 0.04), 4)])
        # dark at the foot, so a stone still sits on the ground where no ambient occlusion pass runs (the low level)
        shade = round(0.34 + 0.66 * z ** 1.6, 3)
        colours.extend([shade, shade, shade])
    indices = []
    for face in bm.faces:
        a, b, c = (v.index for v in face.verts)
        indices.extend([a, b, c])  # (x, y, z) -> (x, z, -y) is a rotation, so the winding stays
    bm.free()
    return {"p": positions, "n": normals, "uv": uvs, "c": colours, "i": indices, "tris": len(indices) // 3}


def main(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    colour, height, alpha = author()
    scene, obj = build_scene(colour, height)
    for kind, view in (("Albedo", "Standard"), ("Normal", "Raw")):
        obj.data.materials.clear()
        obj.data.materials.append(material(kind))
        scene.view_settings.view_transform = view
        scene.view_settings.look = "None"
        scene.render.filepath = os.path.join(out_dir, f"cobble_{kind.lower()}_rgb.png")
        bpy.ops.render.render(write_still=True, scene=scene.name)
    image = bpy.data.images.new("PathAlpha", WIDTH, HEIGHT, alpha=False, is_data=True)
    pixels = np.ones((HEIGHT, WIDTH, 4), dtype=np.float32)
    pixels[:, :, :3] = alpha[:, :, None]
    image.pixels.foreach_set(pixels.ravel())
    image.filepath_raw = os.path.join(out_dir, "cobble_alpha.png")
    image.file_format = "PNG"
    image.save()
    bpy.data.images.remove(image)
    stones = {"near": loose_stone(6, 3), "far": loose_stone(5, 5),
              "layout": {"units": UNITS, "path": [0, PATH_ROWS / HEIGHT], "stone": [STONE_ROWS[0] / HEIGHT, STONE_ROWS[1] / HEIGHT],
                         "paint": [PAINT_ROWS[0] / HEIGHT, PAINT_ROWS[1] / HEIGHT], "width": UNITS * PATH_ROWS / WIDTH}}
    with open(os.path.join(out_dir, "stones.json"), "w", encoding="utf-8") as handle:
        json.dump(stones, handle)
    return {"near": stones["near"]["tris"], "far": stones["far"]["tris"], "layout": stones["layout"]}
