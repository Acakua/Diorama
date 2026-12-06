"""Three levels of detail for the soft furnishings (B9).

The furnishings were modelled and cloth-simulated by soft_furnishings.py, which wrote blender/soft.glb.
This script does not simulate again (the folds on the island must stay the folds everyone has seen):
it reads soft.glb and makes, for every piece, a near shape L0, a middle shape L1 and a far shape L2.

    D:\\Blender\\blender.exe -b --factory-startup -P blender/soft_lod.py -- blender/soft.glb blender/out/soft/soft_lod.glb [preview]
    python blender/pack_soft.py blender/out/soft/soft_lod.glb dao-soft.js

How each kind of piece is reduced:
  * pillows, cushions and the folded blanket: the vertices the GLB split are welded, then edges are collapsed;
  * the armchair is six cushions pushed into one another: each is collapsed on its own (the plain base under the
    seat stays whole in L0 and L1); its four wooden feet (36 triangles each) are kept as they are;
  * the day quilt and the table runner are thin shells (a simulated sheet, thickened) that lie flat with a fold at the
    edge: the front sheet is read back as the grid it was simulated on and loses whole rows and columns where it is
    flat. L0 is thickened again; L1 and L2 are the front sheet alone (the page draws it double-sided);
  * the quilt over the sleeper has its folds bunched on one side: its front sheet is collapsed instead;
  * the curtains are a formula (pleats = a sine across the panel), so they are built again with fewer columns
    and rows: the pleats stay regular.
Every lighter shape then takes the normals and the UVs the dense one has at the nearest point of its surface,
so it shades like the dense one and its pattern does not slide.
The GLB holds each piece under its old name (L0) and as <name>_L1, <name>_L2 with the same transform.
With "preview" it also renders source | L0 | L1 | L2 for every piece into the output folder, and it always writes
soft_lod_report.json there: triangles, how far the surfaces part (mm of the house's own units; the page draws the
house 1.3 times as large) and how far the UVs moved.
"""
import json
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector, Matrix
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from soft_shapes import panel, bed_point, tie_at

from mathutils.bvhtree import BVHTree

ARGS = sys.argv[sys.argv.index("--") + 1:]
SOURCE = os.path.abspath(ARGS[0])
OUTPUT = os.path.abspath(ARGS[1])
PREVIEW = len(ARGS) > 2 and ARGS[2] == "preview"
OUT_DIR = os.path.dirname(OUTPUT)

# Triangles wanted per level (for the armchair: its upholstery and its feet together are about this plus 144).
TARGETS = {
    "Pillow1": (1400, 560, 210),
    "Pillow2": (1400, 560, 210),
    "ChairCushion": (960, 380, 150),
    "CatCushion": (960, 380, 150),
    "Blanket": (960, 380, 150),
    "Armchair": (1560, 900, 380),
}
SHELLS = {
    # name: (thickness of the shell, the simulated grid's columns and rows, plan per level)
    # A plan with three numbers thins the grid by whole rows and columns: (how far a line taken out may move the cloth, quads to get
    # down to whatever it costs, quads to stop at). That suits a cloth lying flat with a fold at the edge. A plan with one number
    # collapses edges down to that many triangles, which suits the quilt over the sleeper: its folds are bunched on one side.
    "Quilt": (0.012, 46, 50, ((0.0004, 1150, 420), (0.0012, 420, 180), (0.004, 140, 60))),
    "QuiltSleep": (0.012, 46, 50, ((1400,), (900,), (340,))),
    "Runner": (0.004, 70, 16, ((0.0004, 560, 200), (0.0012, 200, 90), (0.004, 70, 36))),
}
# Curtains: columns per pleat and rows, per level
CURTAIN_GRID = ((8, 8), (4, 6), (4, 3))  # three pleats; all levels sample both hem and waist


def B(x, y, z):
    """three.js (x, y up, z forward) to Blender."""
    return Vector((x, -z, y))


def activate(obj):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj


def triangles(obj):
    obj.data.calc_loop_triangles()
    return len(obj.data.loop_triangles)


def duplicate(obj, name):
    copy = obj.copy()
    copy.data = obj.data.copy()
    copy.name = name
    copy.data.name = name
    bpy.context.scene.collection.objects.link(copy)
    return copy


def weld(obj):
    """The GLB splits a vertex wherever two faces disagree about its normal or its UV; put them back together, or a collapse tears the seams open."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    before = len(bm.verts)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5)
    after = len(bm.verts)
    bm.to_mesh(obj.data)
    bm.free()
    return before - after


def apply_modifier(obj, modifier):
    activate(obj)
    bpy.ops.object.modifier_apply(modifier=modifier.name)


def collapse(obj, target):
    """Edge collapse down to about `target` triangles."""
    current = triangles(obj)
    if current <= target:
        return
    modifier = obj.modifiers.new("Decimate", "DECIMATE")
    modifier.decimate_type = "COLLAPSE"
    modifier.ratio = target / current
    modifier.use_collapse_triangulate = True
    apply_modifier(obj, modifier)


def lay_over(obj, source, uvs=True):
    """Give `obj` the normals (and the UVs) that `source` has at the nearest point of its surface: the lighter shape then shades
    like the dense one, and its pattern stays where it was (an edge collapse lets the UVs slide a little)."""
    for polygon in obj.data.polygons:
        polygon.use_smooth = True
    modifier = obj.modifiers.new("LayOver", "DATA_TRANSFER")
    modifier.object = source
    modifier.use_loop_data = True
    modifier.data_types_loops = {"CUSTOM_NORMAL", "UV"} if uvs else {"CUSTOM_NORMAL"}
    modifier.loop_mapping = "POLYINTERP_NEAREST"
    if uvs:
        modifier.layers_uv_select_src = "ALL"
        modifier.layers_uv_select_dst = "NAME"
    apply_modifier(obj, modifier)


def faces_only(obj, name, wanted):
    """A copy of `obj` with only the faces whose index is in `wanted`."""
    part = duplicate(obj, name)
    bm = bmesh.new()
    bm.from_mesh(part.data)
    doomed = [face for face in bm.faces if face.index not in wanted]
    bmesh.ops.delete(bm, geom=doomed, context="FACES")
    bm.to_mesh(part.data)
    bm.free()
    return part


def shells(obj, material_slot):
    """The connected pieces of `obj` among the faces of one material, as sets of face indices."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bm.faces.ensure_lookup_table()
    seen, found = set(), []
    for face in bm.faces:
        if face.index in seen or face.material_index != material_slot:
            continue
        shell, stack = set(), [face]
        seen.add(face.index)
        while stack:
            current = stack.pop()
            shell.add(current.index)
            for edge in current.edges:
                for other in edge.link_faces:
                    if other.index not in seen and other.material_index == material_slot:
                        seen.add(other.index)
                        stack.append(other)
        found.append(shell)
    rest = {face.index for face in bm.faces if face.material_index != material_slot}
    bm.free()
    return found, rest


def surface_tree(obj):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    tree = BVHTree.FromBMesh(bm)
    points = [v.co.copy() for v in bm.verts]
    bm.free()
    return tree, points


def deviation(dense, light):
    """How far the two surfaces part, both ways, in millimetres of the house's own units: (mean, 99th percentile, largest)."""
    tree_dense, points_dense = surface_tree(dense)
    tree_light, points_light = surface_tree(light)
    gaps = [tree_light.find_nearest(p)[3] for p in points_dense] + [tree_dense.find_nearest(p)[3] for p in points_light]
    gaps.sort()
    return tuple(round(v * 1000, 2) for v in (sum(gaps) / len(gaps), gaps[int(len(gaps) * 0.99)], gaps[-1]))


def uv_drift(dense, light):
    """How far the UVs of `light` are from those `dense` has at the nearest point of its surface: (99th percentile, largest), in UV units."""
    from mathutils.interpolate import poly_3d_calc
    mesh = dense.data
    mesh.calc_loop_triangles()
    layer = mesh.uv_layers.active.data
    corners = [[mesh.vertices[v].co for v in tri.vertices] for tri in mesh.loop_triangles]
    corner_uvs = [[layer[l].uv for l in tri.loops] for tri in mesh.loop_triangles]
    tree = BVHTree.FromPolygons([v.co for v in mesh.vertices], [tuple(tri.vertices) for tri in mesh.loop_triangles])
    light_layer = light.data.uv_layers.active.data
    drifts = []
    for loop in light.data.loops:
        point = light.data.vertices[loop.vertex_index].co
        nearest, _, index, _ = tree.find_nearest(point)
        weights = poly_3d_calc(corners[index], nearest)
        u = sum(w * uv.x for w, uv in zip(weights, corner_uvs[index]))
        v = sum(w * uv.y for w, uv in zip(weights, corner_uvs[index]))
        own = light_layer[loop.index].uv
        drifts.append(math.hypot(own.x - u, own.y - v))
    drifts.sort()
    return round(drifts[int(len(drifts) * 0.99)], 4), round(drifts[-1], 4)


def join(parts, name):
    activate(parts[0])
    for part in parts:
        part.select_set(True)
    bpy.ops.object.join()
    joined = bpy.context.view_layer.objects.active
    joined.name = name
    joined.data.name = name
    return joined


def sheet_grid(obj, thickness, columns, rows):
    """The front sheet of a thickened cloth as the grid it was simulated on: positions and UVs, [row][column].

    The solidify modifier keeps the sheet's vertices first, in the order the grid was made (row after row), and appends their
    copies; the GLB kept that order. Both facts are checked here, so a file in another order stops instead of going wrong quietly.
    """
    mesh = obj.data
    count = (columns + 1) * (rows + 1)
    if len(mesh.vertices) != 2 * count:
        raise RuntimeError(f"{obj.name}: {len(mesh.vertices)} vertices, expected two sheets of {count}")
    uv_of = {}
    layer = mesh.uv_layers.active.data
    for loop in mesh.loops:
        uv_of.setdefault(loop.vertex_index, layer[loop.index].uv.copy())
    for index in range(count):
        gap = (mesh.vertices[index].co - mesh.vertices[index + count].co).length
        if abs(gap - thickness) > thickness * 0.05:
            raise RuntimeError(f"{obj.name}: vertex {index} and its copy are {gap:.4f} apart, not one thickness")
    # which of the two sheets faces up and outwards: the one its normals point away from the other
    first = sum(mesh.vertices[i].normal.dot(mesh.vertices[i].co - mesh.vertices[i + count].co) for i in range(count))
    base = 0 if first > 0 else count
    grid = [[mesh.vertices[base + r * (columns + 1) + c].co.copy() for c in range(columns + 1)] for r in range(rows + 1)]
    uvs = [[uv_of[base + r * (columns + 1) + c] for c in range(columns + 1)] for r in range(rows + 1)]
    normals = [[mesh.vertices[base + r * (columns + 1) + c].normal.copy() for c in range(columns + 1)] for r in range(rows + 1)]
    step_across = (grid[0][1] - grid[0][0]).length
    wrap = (grid[1][0] - grid[0][columns]).length
    if wrap < step_across * 4:
        raise RuntimeError(f"{obj.name}: the vertices are not laid out {columns + 1} to a row")
    return grid, uvs, normals


def point_to_segment(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / max(ab.length_squared, 1e-12)))
    return (p - (a + ab * t)).length


def thin_grid(grid, tolerance, most_quads, least_quads):
    """Take whole rows and columns out of the grid, always the one that is missed least, until the next one would move the
    cloth by more than `tolerance` (but go on to `most_quads` whatever it costs, and stop at `least_quads`).
    A flat stretch loses most of its lines and a fold keeps them, and the quads stay a regular weave, which shades evenly."""
    rows, columns = len(grid), len(grid[0])
    keep_rows, keep_columns = list(range(rows)), list(range(columns))

    def cost_column(k):
        a, b = keep_columns[k - 1], keep_columns[k + 1]
        return max(point_to_segment(grid[r][c], grid[r][a], grid[r][b]) for r in range(rows) for c in range(a + 1, b))

    def cost_row(k):
        a, b = keep_rows[k - 1], keep_rows[k + 1]
        return max(point_to_segment(grid[r][c], grid[a][c], grid[b][c]) for c in range(columns) for r in range(a + 1, b))

    worst = 0.0
    while True:
        quads = (len(keep_rows) - 1) * (len(keep_columns) - 1)
        if quads <= least_quads:
            break
        options = [(cost_column(k), "column", k) for k in range(1, len(keep_columns) - 1)]
        options += [(cost_row(k), "row", k) for k in range(1, len(keep_rows) - 1)]
        if not options:
            break
        cost, kind, k = min(options)
        if cost > tolerance and quads <= most_quads:
            break
        worst = max(worst, cost)
        (keep_columns if kind == "column" else keep_rows).pop(k)
    return keep_rows, keep_columns, worst


def sheet_object(name, grid, uvs, normals, keep_rows, keep_columns, material):
    vertices = [grid[r][c] for r in keep_rows for c in keep_columns]
    flat_uvs = [uvs[r][c] for r in keep_rows for c in keep_columns]
    flat_normals = [normals[r][c] for r in keep_rows for c in keep_columns]
    width = len(keep_columns)
    faces = []
    facing = 0.0
    for r in range(len(keep_rows) - 1):
        for c in range(width - 1):
            a = r * width + c
            quad = (a, a + 1, a + width + 1, a + width)
            faces.append(quad)
            across = (vertices[quad[1]] - vertices[quad[0]]).cross(vertices[quad[3]] - vertices[quad[0]])
            facing += across.dot(flat_normals[a])
    if facing < 0:  # wind the whole sheet the way its normals point
        faces = [quad[::-1] for quad in faces]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    layer = mesh.uv_layers.new(name="UVMap")
    for loop in mesh.loops:
        layer.data[loop.index].uv = flat_uvs[loop.vertex_index]
    for polygon in mesh.polygons:
        polygon.use_smooth = True
    mesh.materials.append(material)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def thicken(obj, thickness):
    modifier = obj.modifiers.new("Solidify", "SOLIDIFY")
    modifier.thickness = thickness
    modifier.offset = -1.0
    apply_modifier(obj, modifier)


def curtain_panel(name, u0, u1, ytop, ybot, plane, axis, pleats, flare, per_pleat, rows, material):
    """One pleated panel, the formula of soft_furnishings.py on a grid of our choosing."""
    columns = 3 * per_pleat
    vertices, uvs, faces = [], [], []
    for row in range(rows + 1):
        for column in range(columns + 1):
            # Put a real row on the knot even on the six- and three-row LODs.
            tie_row = round(rows * .61)
            tie = tie_at(1 if flare > 0 else -1)
            t = (row * tie / tie_row if row <= tie_row else
                 tie + (row - tie_row) * (1. - tie) / (rows - tie_row))
            u = column / columns
            vertices.append(B(*panel(u, t, 1 if flare > 0 else -1, u0, u1, ytop, ybot, plane, axis)))
            uvs.append((u, 1.0 - t))
    for row in range(rows):
        for column in range(columns):
            a = row * (columns + 1) + column
            faces.append((a, a + columns + 1, a + columns + 2, a + 1))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    layer = mesh.uv_layers.new(name="UVMap")
    for loop in mesh.loops:
        layer.data[loop.index].uv = uvs[loop.vertex_index]
    for face in mesh.polygons:
        face.use_smooth = True
    mesh.materials.append(material)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def curtain_pattern():
    for cx in (-1.55, 1.55):
        yield cx - .52, cx - .26, 1.87, 1.02, 1.72, 'x', 1
        yield cx + .26, cx + .52, 1.87, 1.02, 1.72, 'x', -1
    yield .58, .84, 1.84, 1.07, -2.43, 'z', 1
    yield 1.36, 1.62, 1.84, 1.07, -2.43, 'z', -1


def curtains(level, material):
    samples, rows = CURTAIN_GRID[level]
    panels = [curtain_panel('panel', left, right, top, bottom, plane, axis, 3, side,
                           samples, rows, material)
              for left, right, top, bottom, plane, axis, side in curtain_pattern()]
    return join(panels, 'Curtains.new')


def finish_bed(obj, name):
    # Bend the imported normals with the same surface Jacobian as the geometry.
    # This also preserves the smooth shading across glTF UV splits.
    mesh = obj.data
    normals = [n.vector.copy() for n in mesh.corner_normals]
    transforms = []
    delta = .00004
    for v in mesh.vertices:
        p = v.co.copy()
        columns = []
        for axis in range(3):
            minus, plus = p.copy(), p.copy()
            minus[axis] -= delta
            plus[axis] += delta
            columns.append((Vector(bed_point(name, *plus)) - Vector(bed_point(name, *minus))) / (2 * delta))
        transforms.append(Matrix(columns).transposed().inverted_safe().transposed())
        v.co = bed_point(name, *p)
    mesh.update()
    mesh.normals_split_custom_set([(transforms[l.vertex_index] @ normals[l.index]).normalized()
                                  for l in mesh.loops])


def facing_fix(obj, source):
    """Make the faces of `obj` wind the way the nearest faces of `source` do."""
    tree, _ = surface_tree(source)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bm.normal_update()
    flipped = 0
    for face in bm.faces:
        _, normal, _, _ = tree.find_nearest(face.calc_center_median())
        if normal is not None and normal.dot(face.normal) < 0:
            face.normal_flip()
            flipped += 1
    bm.to_mesh(obj.data)
    bm.free()
    return flipped


# ------------------------------------------------------------------ build
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SOURCE)
originals = {obj.name: obj for obj in bpy.context.scene.objects if obj.type == "MESH"}
report = {}
export = []
suffix = ("", "_L1", "_L2")

for name, dense in sorted(originals.items()):
    if 'a1e' in ARGS[2:] and name not in ('Curtains', 'Blanket', 'Pillow1'):
        continue  # upright pillow is NOT part of this revision
    if 'a1d' in ARGS[2:] and name not in ('Curtains', 'Blanket', 'Pillow1', 'Pillow2'):
        continue  # pack_soft keeps every unselected primitive directly from the baseline

    # `dense` stays as the file has it (the levels take their normals and UVs from it); `source` is its welded copy that gets reduced
    if name == 'Curtains':
        mat = dense.data.materials[0]
        old_world = dense.matrix_world.copy()
        bpy.data.objects.remove(dense, do_unlink=True)
        panels = []
        for left, right, top, bottom, plane, axis, side in curtain_pattern():
            panels.append(curtain_panel('reference', left, right, top, bottom, plane, axis, 3, side, 16, 24, mat))
        dense = join(panels, 'Curtains.reference')
        dense.matrix_world = old_world
    if name in ('Blanket', 'Pillow1', 'Pillow2'):
        finish_bed(dense, name)
    source = duplicate(dense, name + ".welded")
    print(name, "vertices welded:", weld(source))
    table = [("source", triangles(dense), None, None)]
    levels = []
    scrap = [source]
    if name == "Curtains":
        material = dense.data.materials[0]
        for level in range(3):
            lod = curtains(level, material)
            levels.append(lod)
            print("curtains level", level, "triangles", triangles(lod))
    elif name in SHELLS:
        thickness, columns, lines, plans = SHELLS[name]
        grid, uvs, front_normals = sheet_grid(dense, thickness, columns, lines)
        every_row, every_column = list(range(lines + 1)), list(range(columns + 1))
        # the front sheet alone at full density, with the file's normals: what the single-sheet levels are shaded with
        front = sheet_object(name + ".front", grid, uvs, front_normals, every_row, every_column, dense.data.materials[0])
        front.data.normals_split_custom_set_from_vertices([n for row in front_normals for n in row])
        scrap.append(front)
        for level, plan in enumerate(plans):
            if len(plan) == 3:
                keep_rows, keep_columns, worst = thin_grid(grid, *plan)
                lod = sheet_object(f"{name}.lod{level}", grid, uvs, front_normals, keep_rows, keep_columns, dense.data.materials[0])
                print(f"{name} L{level}: {len(keep_columns) - 1} x {len(keep_rows) - 1} quads of {columns} x {lines}, a line taken out moved the cloth by at most {worst * 1000:.2f} mm")
            else:
                lod = sheet_object(f"{name}.lod{level}", grid, uvs, front_normals, every_row, every_column, dense.data.materials[0])
                collapse(lod, plan[0])
            if level == 0:
                thicken(lod, thickness)
                lay_over(lod, dense)
            else:
                lay_over(lod, front)
            levels.append(lod)
    elif name == "Armchair":
        # six cushions pushed into one another: each is reduced on its own and takes its normals and UVs from itself alone,
        # or a vertex near a neighbour would be shaded and patterned like the neighbour
        slot = [m.name for m in source.data.materials].index("Upholstery")
        cushions, feet_faces = shells(source, slot)
        print(name, "cushions:", sorted(len(shell) for shell in cushions), "other faces:", len(feet_faces))
        feet = faces_only(dense, name + ".feet", feet_faces)
        scrap.append(feet)
        pieces = []
        for index, shell in enumerate(cushions):
            piece = faces_only(source, f"{name}.cushion{index}", shell)
            reference = faces_only(dense, f"{name}.reference{index}", shell)
            pieces.append((piece, reference))
            scrap += [piece, reference]
        # the plain base under the seat is light already (a bevelled box): it is kept whole near and at mid distance
        light = [triangles(piece) <= 200 for piece, _ in pieces]
        light_total = sum(triangles(piece) for (piece, _), is_light in zip(pieces, light) if is_light)
        heavy_total = sum(triangles(piece) for (piece, _), is_light in zip(pieces, light) if not is_light)
        own_uv_drift = []
        for level in range(3):
            parts, drift = [], (0.0, 0.0)
            for index, (piece, reference) in enumerate(pieces):
                lod = duplicate(piece, f"{name}.lod{level}.{index}")
                if light[index]:
                    if level == 2:
                        collapse(lod, triangles(piece) // 2)
                else:
                    kept_light = light_total if level < 2 else light_total // 2
                    collapse(lod, round(triangles(piece) * (TARGETS[name][level] - kept_light) / heavy_total))
                lay_over(lod, reference)
                drift = tuple(max(a, b) for a, b in zip(drift, uv_drift(reference, lod)))
                parts.append(lod)
            own_uv_drift.append(drift)
            parts.append(duplicate(feet, f"{name}.feet{level}"))
            levels.append(join(parts, f"{name}.lod{level}"))
    else:
        for level in range(3):
            lod = duplicate(source, f"{name}.lod{level}")
            collapse(lod, TARGETS[name][level])
            lay_over(lod, dense)
            levels.append(lod)
    for level, lod in enumerate(levels):
        lod.matrix_world = dense.matrix_world.copy()
        lod.data.validate()
        drift = own_uv_drift[level] if name == "Armchair" else uv_drift(dense, lod)  # the armchair's cushions are each measured against themselves
        table.append((f"L{level}", triangles(lod), deviation(dense, lod), drift))
    report[name] = table
    for obj in scrap:
        bpy.data.objects.remove(obj, do_unlink=True)
    dense.name = name + ".source"
    dense.data.name = name + ".source"
    for level, lod in enumerate(levels):
        lod.name = name + suffix[level]
        lod.data.name = name + suffix[level]
        export.append(lod)

print("\n%-14s %8s %8s %8s %8s   deviation mm (mean, p99, max) L0 | L1 | L2" % ("piece", "source", "L0", "L1", "L2"))
totals = [0, 0, 0, 0]
for name, rows in report.items():
    counts = [row[1] for row in rows]
    for i, count in enumerate(counts):
        totals[i] += count
    print("%-14s %8d %8d %8d %8d   %s   uv drift (p99, max) %s" % (name, *counts, " | ".join(str(row[2]) for row in rows[1:]), " | ".join(str(row[3]) for row in rows[1:])))
print("%-14s %8d %8d %8d %8d" % ("all", *totals))

os.makedirs(OUT_DIR, exist_ok=True)
bpy.ops.object.select_all(action="DESELECT")
for obj in export:
    obj.select_set(True)
bpy.ops.export_scene.gltf(
    filepath=OUTPUT,
    export_format="GLB",
    use_selection=True,
    export_apply=True,
    export_normals=True,
    export_texcoords=True,
    export_materials="EXPORT",
    export_cameras=False,
    export_lights=False,
    export_animations=False,
)
with open(os.path.join(OUT_DIR, "soft_lod_report.json"), "w", encoding="utf-8") as handle:
    json.dump(report, handle, indent=1)
print("wrote", OUTPUT, os.path.getsize(OUTPUT), "bytes")

# ------------------------------------------------------------------ preview: source | L0 | L1 | L2, one sheet per piece
if PREVIEW:
    scene = bpy.context.scene
    clay = bpy.data.materials.new("PreviewCloth")
    clay.use_nodes = True
    shader = clay.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (0.62, 0.36, 0.3, 1)
    shader.inputs["Roughness"].default_value = 0.9
    world = bpy.data.worlds.new("PreviewWorld")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.5, 0.56, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.55
    scene.world = world
    sun_data = bpy.data.lights.new("PreviewSun", "SUN")
    sun_data.energy = 3.0
    sun_data.color = (1.0, 0.93, 0.82)
    sun_data.angle = 0.06
    sun = bpy.data.objects.new("PreviewSun", sun_data)
    sun.rotation_euler = (0.9, 0.0, -0.6)
    scene.collection.objects.link(sun)
    camera_data = bpy.data.cameras.new("PreviewCamera")
    camera_data.type = "ORTHO"
    camera = bpy.data.objects.new("PreviewCamera", camera_data)
    scene.collection.objects.link(camera)
    scene.camera = camera
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = "Standard"
    scene.render.image_settings.file_format = "PNG"
    everything = [obj for obj in scene.objects if obj.type == "MESH"]
    for name in report:
        row = [bpy.data.objects[name + ".source"]] + [bpy.data.objects[name + suffix[level]] for level in range(3)]
        for obj in everything:
            obj.hide_render = True
        corners = [row[0].matrix_world @ Vector(corner) for corner in row[0].bound_box]
        low = Vector((min(c.x for c in corners), min(c.y for c in corners), min(c.z for c in corners)))
        high = Vector((max(c.x for c in corners), max(c.y for c in corners), max(c.z for c in corners)))
        size, middle = high - low, (low + high) / 2
        # curtains hang on three walls: show them from above at a slant, the others from the front quarter
        step = size.x * 1.08 if name != "Curtains" else 0.0
        placed = []
        for index, obj in enumerate(row):
            shown = duplicate(obj, f"Preview.{name}.{index}")
            shown.data.materials.clear()
            shown.data.materials.append(clay)
            shown.hide_render = False
            if name == "Curtains":
                shown.location.z += -index * size.z * 1.25
            else:
                shown.location.x += index * step
            placed.append(shown)
        if name == "Curtains":
            centre = middle + Vector((0, 0, -1.5 * size.z * 1.25))
            span = size.x * 1.05
            direction = Vector((0.0, -1.0, 0.15))
            scene.render.resolution_x = 1800
            scene.render.resolution_y = int(1800 * (4.1 * size.z * 1.25) / span)
        else:
            centre = middle + Vector((1.5 * step, 0, 0))
            span = (3 * step + size.x) * 1.04
            direction = Vector((0.35, -1.0, 0.75))
            height = max(size.z + size.y * 0.8, size.y) * 1.25
            scene.render.resolution_x = 2000
            scene.render.resolution_y = max(300, int(2000 * height / span))
        direction.normalize()
        camera.location = centre + direction * 12
        camera.rotation_euler = (-direction).to_track_quat("-Z", "Y").to_euler()
        camera_data.ortho_scale = span
        camera_data.clip_end = 40
        scene.render.filepath = os.path.join(OUT_DIR, f"lod_{name}.png")
        bpy.ops.render.render(write_still=True)
        for shown in placed:
            bpy.data.objects.remove(shown, do_unlink=True)
    print("previews in", OUT_DIR)
