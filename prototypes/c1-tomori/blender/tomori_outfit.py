"""Tomori's farm-witch outfit (round C1): hat, blouse, skirt, gardening apron, kerchief, boots and the winter set.

Run inside Blender with the reference scene open (the bundled VRM imported through the glTF importer:
objects "Armature", "Body", "Hair"). Everything it makes is named C1_* and is rebuilt from nothing on each run.

    exec(open(r".../prototypes/c1-tomori/blender/tomori_outfit.py").read())
    build_outfit()                # LOD0 and LOD1
    export_outfit(r".../build/outfit.glb")

Space: Blender's, as imported: +X is her left, -Y is her front, +Z is up, metres, T-pose.
The outfit is fitted to the body by casting rays at the skin, so it follows the model rather than a table of numbers.
"""
import json
import math
from pathlib import Path

import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.interpolate import poly_3d_calc

TAU = math.tau
OUTFIT_DIR = Path(r"C:\Users\Admin\Desktop\diorama\prototypes\c1-tomori")
LAYOUT = json.loads((OUTFIT_DIR / "blender" / "atlas_layout.json").read_text(encoding="utf-8"))

GROUPS = ("C1_Base", "C1_Skirt", "C1_Hat", "C1_HatWorn", "C1_HatRibbon", "C1_HatFeather", "C1_Winter")
HEAD = {"J_Bip_C_Head": 1.0}
SKIRT_CHAINS = ("L_SkirtFront", "L_SkirtSide", "L_SkirtBack", "R_SkirtBack", "R_SkirtSide", "R_SkirtFront")


def lerp(a, b, t):
    return a + (b - a) * t


def clamp01(value):
    return max(0.0, min(1.0, value))


def smoothstep(edge0, edge1, value):
    t = clamp01((value - edge0) / (edge1 - edge0))
    return t * t * (3.0 - 2.0 * t)


def skirt_flare(t):
    """How far the skirt has opened at t (0 waist, 1 hem): quickly over the hips, then nearly straight down."""
    return 1.0 - (1.0 - min(1.0, max(0.0, t))) ** 1.8


def sample_table(table, t):
    """Piecewise-linear lookup in a list of (t, value) pairs."""
    if t <= table[0][0]:
        return table[0][1]
    for (t0, v0), (t1, v1) in zip(table, table[1:]):
        if t <= t1:
            return lerp(v0, v1, (t - t0) / (t1 - t0))
    return table[-1][1]


def smooth_ring(values, passes=2, widen=True):
    """Bridge hollows (a max over the neighbours) and soften a closed ring of radii."""
    count = len(values)
    if widen:
        values = [max(values[(k - 1) % count], values[k], values[(k + 1) % count]) for k in range(count)]
    for _ in range(passes):
        values = [0.25 * values[(k - 1) % count] + 0.5 * values[k] + 0.25 * values[(k + 1) % count] for k in range(count)]
    return values


def ring_lookup(values, theta):
    """Value of a closed ring of samples at any angle."""
    count = len(values)
    position = (theta % TAU) / TAU * count
    index = int(math.floor(position)) % count
    return lerp(values[index], values[(index + 1) % count], position - math.floor(position))


# ----------------------------------------------------------------------------------------------------------------------
# reference body
# ----------------------------------------------------------------------------------------------------------------------
class Reference:
    """The body the outfit is fitted to: ray casts at the bare skin, at the hair, and the skin's bone weights."""

    def __init__(self):
        body = bpy.data.objects["Body"]
        hair = bpy.data.objects["Hair"]
        self.armature = bpy.data.objects["Armature"]
        body_materials = [material.name for material in body.data.materials]
        hair_materials = [material.name for material in hair.data.materials]

        self.body_points = [vertex.co.copy() for vertex in body.data.vertices]
        skin_faces = []
        weight_faces = []
        for polygon in body.data.polygons:
            name = body_materials[polygon.material_index]
            if "Body_00_SKIN" in name:
                skin_faces.append(tuple(polygon.vertices))
            if "Body_00_SKIN" in name or "Shoes" in name:
                weight_faces.append(tuple(polygon.vertices))
        self.skin_tree = BVHTree.FromPolygons(self.body_points, skin_faces)
        self.weight_faces = weight_faces
        self.weight_tree = BVHTree.FromPolygons(self.body_points, weight_faces)
        skin_indices = sorted({index for face in skin_faces for index in face})
        self.skin_points = [self.body_points[index] for index in skin_indices]

        group_names = [group.name for group in body.vertex_groups]
        self.body_weights = []
        for vertex in body.data.vertices:
            weights = {}
            for element in vertex.groups:
                if element.weight > 1e-4:
                    weights[group_names[element.group]] = element.weight
            self.body_weights.append(weights)

        hair_points = [vertex.co.copy() for vertex in hair.data.vertices]
        hair_faces = [tuple(polygon.vertices) for polygon in hair.data.polygons if "HAIR_06" not in hair_materials[polygon.material_index]]
        self.head_trees = [self.skin_tree, BVHTree.FromPolygons(hair_points, hair_faces)]
        face = bpy.data.objects.get("Face")
        if face is not None:
            self.head_trees.append(BVHTree.FromPolygons([v.co.copy() for v in face.data.vertices], [tuple(p.vertices) for p in face.data.polygons]))

    def bone(self, name):
        return self.armature.data.bones[name].head_local.copy()

    def cast_out(self, origin, direction, far):
        """Distance from a point inside the body to the skin along a direction, or None."""
        hit = self.skin_tree.ray_cast(origin, direction, far)
        return None if hit[0] is None else hit[3]

    def cast_in_head(self, origin, direction, far):
        """Distance from origin to the outermost head or hair surface along direction (cast from outside inwards)."""
        best = None
        start = origin + direction * far
        for tree in self.head_trees:
            hit = tree.ray_cast(start, -direction, far)
            if hit[0] is not None:
                distance = far - hit[3]
                best = distance if best is None else max(best, distance)
        return best

    def slab_center(self, axis, position, half, keep):
        """Centre of the skin's bounding box in a thin slab across an axis; keep(co) limits it to one limb."""
        low = Vector((1e9, 1e9, 1e9))
        high = Vector((-1e9, -1e9, -1e9))
        found = False
        for co in self.skin_points:
            if abs(co[axis] - position) < half and keep(co):
                found = True
                for k in range(3):
                    low[k] = min(low[k], co[k])
                    high[k] = max(high[k], co[k])
        return (low + high) * 0.5 if found else None

    def skin_weights(self, co):
        """Bone weights of the nearest point of the skin (or shoe), interpolated across its triangle."""
        location, _normal, index, _distance = self.weight_tree.find_nearest(co)
        face = self.weight_faces[index]
        factors = poly_3d_calc([self.body_points[i] for i in face], location)
        weights = {}
        for vertex_index, factor in zip(face, factors):
            for name, weight in self.body_weights[vertex_index].items():
                weights[name] = weights.get(name, 0.0) + weight * factor
        return weights


def tidy_weights(weights, limit=4):
    """Fold the chest's jiggle bones into the chest, keep the strongest few bones, and make them sum to one."""
    folded = {}
    for name, weight in weights.items():
        if "Bust" in name:
            name = "J_Bip_C_UpperChest"
        folded[name] = folded.get(name, 0.0) + weight
    strongest = sorted(folded.items(), key=lambda item: -item[1])[:limit]
    total = sum(weight for _name, weight in strongest) or 1.0
    return {name: weight / total for name, weight in strongest if weight / total > 0.003}


# ----------------------------------------------------------------------------------------------------------------------
# mesh assembly
# ----------------------------------------------------------------------------------------------------------------------
class Builder:
    """Collects vertices (with bone weights), faces (with per-corner UVs) and the object each face belongs to."""

    def __init__(self, reference, detail):
        self.reference = reference
        self.detail = detail
        self.far = detail < 1.0   # the copy drawn from afar (*_L1): fewer faces, and the outfit's big shapes made plainer
        self.points = []
        self.weights = []      # dict, or None for "take it from the skin"
        self.faces = []        # (vertex indices, uvs, group)
        size = LAYOUT["size"]
        pad = LAYOUT["pad"]
        self.rects = {
            name: ((x0 + pad) / size, (y0 + pad) / size, (x1 - pad) / size, (y1 - pad) / size)
            for name, (x0, y0, x1, y1) in LAYOUT["regions"].items()
        }

    # ---- level of detail
    def seg(self, count, least=6):
        return max(least, int(round(count * self.detail)))

    def rows(self, values):
        values = list(values)
        if self.detail >= 1.0 or len(values) <= 3:
            return values
        thinned = values[::2]
        if thinned[-1] != values[-1]:
            thinned.append(values[-1])
        return thinned

    # ---- primitives
    def uv(self, region, u, v, box=(0.0, 1.0, 0.0, 1.0)):
        x0, y0, x1, y1 = self.rects[region]
        u = lerp(box[0], box[1], u)
        v = lerp(box[2], box[3], v)
        return (lerp(x0, x1, u), lerp(y0, y1, v))

    def vertex(self, co, weights=None):
        self.points.append(Vector(co))
        if callable(weights):
            weights = weights(Vector(co))
        self.weights.append(weights)
        return len(self.points) - 1

    def grid(self, points, region, group, close_u=False, close_v=False, weights=None, box=(0.0, 1.0, 0.0, 1.0),
             inside=None, inward=False, us=None, vs=None):
        """A sheet of quads through points[row][column]. u runs along columns, v along rows.

        Faces are turned to look away from `inside` (a point, or the middle of the sheet's own rings when closed in u).
        """
        row_count = len(points)
        column_count = len(points[0])
        index = [[self.vertex(co, weights) for co in row] for row in points]
        u_steps = column_count if close_u else column_count - 1
        v_steps = row_count if close_v else row_count - 1
        made = []
        for r in range(v_steps):
            r2 = (r + 1) % row_count
            for c in range(u_steps):
                c2 = (c + 1) % column_count
                corners = [index[r][c], index[r][c2], index[r2][c2], index[r2][c]]
                u0, u1 = (us[c], us[c + 1]) if us else (c / u_steps, (c + 1) / u_steps)
                v0, v1 = (vs[r], vs[r + 1]) if vs else (r / v_steps, (r + 1) / v_steps)
                uvs = [self.uv(region, u0, v0, box), self.uv(region, u1, v0, box), self.uv(region, u1, v1, box), self.uv(region, u0, v1, box)]
                made.append([corners, uvs, group])
        self._orient(made, points, close_u, inside, inward)
        self.faces.extend(tuple(face) for face in made)
        return index

    def fan(self, tip, ring, region, group, weights=None, box=(0.0, 1.0, 0.0, 1.0), inside=None, inward=False):
        """Close a ring of existing vertex indices onto one new point."""
        tip_index = self.vertex(tip, weights)
        count = len(ring)
        made = []
        for k in range(count):
            a, b = ring[k], ring[(k + 1) % count]
            angle0, angle1 = TAU * k / count, TAU * (k + 1) / count
            uvs = [
                self.uv(region, 0.5 + 0.5 * math.cos(angle0), 0.5 + 0.5 * math.sin(angle0), box),
                self.uv(region, 0.5 + 0.5 * math.cos(angle1), 0.5 + 0.5 * math.sin(angle1), box),
                self.uv(region, 0.5, 0.5, box),
            ]
            made.append([[a, b, tip_index], uvs, group])
        if inside is None:
            inside = sum((self.points[i] for i in ring), Vector()) / count
            inside = inside + (inside - Vector(tip)) * 0.5
        self._orient(made, None, False, inside, inward)
        self.faces.extend(tuple(face) for face in made)
        return tip_index

    def _orient(self, made, points, close_u, inside, inward):
        score = 0.0
        if inside is None and close_u and points is not None:
            centers = [sum(row, Vector()) / len(row) for row in points]
            middle = sum(centers, Vector()) / len(centers)
            axis = centers[-1] - centers[0]

            def reference_point(co):
                if axis.length < 1e-6:
                    return middle
                t = clamp01((co - centers[0]).dot(axis) / axis.length_squared)
                return centers[0] + axis * t
        elif inside is not None:
            fixed = Vector(inside)

            def reference_point(_co):
                return fixed
        else:
            return
        for corners, _uvs, _group in made:
            a, b, c = (self.points[i] for i in corners[:3])
            normal = (b - a).cross(c - a)
            center = sum((self.points[i] for i in corners), Vector()) / len(corners)
            score += normal.dot(center - reference_point(center))
        if (score < 0.0) != inward:
            for face in made:
                face[0].reverse()
                face[1].reverse()

    def ellipsoid(self, center, radii, region, group, weights=None, rotation=None, segments=10, rings=6, box=(0.0, 1.0, 0.0, 1.0)):
        segments = self.seg(segments, 6)
        rings = self.seg(rings, 4)
        rotation = rotation or Matrix.Identity(3)
        rows = []
        for r in range(1, rings):
            phi = math.pi * r / rings
            row = []
            for s in range(segments):
                theta = TAU * s / segments
                local = Vector((radii[0] * math.sin(phi) * math.cos(theta), radii[1] * math.sin(phi) * math.sin(theta), radii[2] * math.cos(phi)))
                row.append(Vector(center) + rotation @ local)
            rows.append(row)
        index = self.grid(rows, region, group, close_u=True, weights=weights, box=box, inside=center)
        self.fan(Vector(center) + rotation @ Vector((0, 0, radii[2])), index[0], region, group, weights=weights, box=box, inside=center)
        self.fan(Vector(center) + rotation @ Vector((0, 0, -radii[2])), index[-1], region, group, weights=weights, box=box, inside=center)


# ----------------------------------------------------------------------------------------------------------------------
# the outfit
# ----------------------------------------------------------------------------------------------------------------------
class Outfit:
    FIT = 48  # angular samples of the fitted surfaces (independent of the mesh detail)

    def __init__(self, reference):
        self.ref = reference
        self._fit_torso()
        self._fit_skirt()
        self._fit_hat()
        self._fit_limbs()

    # ---- torso: a smooth shell around the chest and waist, for the blouse and the apron's bib --------------------------
    def _fit_torso(self):
        ref = self.ref
        self.torso_z = [0.95 + 0.02 * k for k in range(16)] + [1.262]
        clamp_table = [(0.95, 0.128), (1.15, 0.128), (1.20, 0.108), (1.235, 0.080), (1.262, 0.050)]
        rings = []
        for z in self.torso_z:
            center = ref.slab_center(2, z, 0.012, lambda co: abs(co.x) < 0.10)
            center = Vector((0.0, center.y, z))
            x_limit = sample_table(clamp_table, z)
            radii = []
            for k in range(self.FIT):
                theta = TAU * k / self.FIT
                direction = Vector((math.cos(theta), math.sin(theta), 0.0))
                distance = ref.cast_out(center, direction, 0.4) or 0.4
                if abs(direction.x) > 1e-3:
                    distance = min(distance, x_limit / abs(direction.x))
                radii.append(distance)
            rings.append([center, smooth_ring(radii)])
        # soften along the height too, and keep the two sides alike
        for _ in range(2):
            for i in range(1, len(rings) - 1):
                rings[i][1] = [0.25 * rings[i - 1][1][k] + 0.5 * rings[i][1][k] + 0.25 * rings[i + 1][1][k] for k in range(self.FIT)]
        for ring in rings:
            radii = ring[1]
            ring[1] = [0.5 * (radii[k] + radii[(self.FIT // 2 - k) % self.FIT]) for k in range(self.FIT)]
        self.torso_rings = rings

    def torso_point(self, theta, z, offset=0.0):
        zs = self.torso_z
        z = max(zs[0], min(zs[-1], z))
        upper = next(i for i in range(1, len(zs)) if z <= zs[i] + 1e-9)
        t = (z - zs[upper - 1]) / (zs[upper] - zs[upper - 1])
        center = self.torso_rings[upper - 1][0].lerp(self.torso_rings[upper][0], t)
        radius = lerp(ring_lookup(self.torso_rings[upper - 1][1], theta), ring_lookup(self.torso_rings[upper][1], theta), t) + offset
        return Vector((center.x + radius * math.cos(theta), center.y + radius * math.sin(theta), z))

    # ---- skirt: a bell from the waist to below the knee, with soft folds ------------------------------------------------
    WAIST_Z = 1.005
    HEM_Z = 0.385
    FOLDS = 8

    def _fit_skirt(self):
        waist = self.torso_rings[self.torso_z.index(min(self.torso_z, key=lambda z: abs(z - self.WAIST_Z)))]
        radii = waist[1]
        side = ring_lookup(radii, 0.0)
        front = ring_lookup(radii, -math.pi / 2)
        back = ring_lookup(radii, math.pi / 2)
        self.waist_center = Vector((0.0, waist[0].y + (back - front) * 0.5, 0.0))
        self.waist_radii = (side + 0.014, (front + back) * 0.5 + 0.014)
        self.hem_center = Vector((0.0, 0.0, 0.0))
        self.hem_radii = (0.305, 0.290)
        ref = self.ref
        pelvis = Vector((0.0, ref.bone("J_Bip_C_Hips").y, 0.0))
        self.chain_angles = []
        for chain in SKIRT_CHAINS:
            head = ref.bone(f"J_Sec_{chain}_01")
            self.chain_angles.append((math.atan2(head.y - pelvis.y, head.x - pelvis.x) % TAU, chain))
        self.chain_angles.sort()

    def skirt_point(self, theta, t, offset=0.0, folds=1.0):
        flare = skirt_flare(t)
        center = self.waist_center.lerp(self.hem_center, flare)
        radius_x = lerp(self.waist_radii[0], self.hem_radii[0], flare)
        radius_y = lerp(self.waist_radii[1], self.hem_radii[1], flare)
        wave = math.cos(self.FOLDS * theta + 0.4) + 0.35 * math.cos(self.FOLDS * 2 * theta + 1.3)
        swell = 1.0 + folds * 0.05 * flare ** 1.4 * wave
        z = lerp(self.WAIST_Z, self.HEM_Z, t) - folds * 0.010 * flare ** 2 * wave - 0.012 * flare * max(0.0, math.sin(theta))
        return Vector((center.x + (radius_x * swell + offset) * math.cos(theta), center.y + (radius_y * swell + offset) * math.sin(theta), z))

    def skirt_cover(self, t):
        """How far outside the skirt's mean surface something must sit to clear its folds."""
        flare = skirt_flare(t)
        return 0.05 * 1.35 * flare ** 1.4 * lerp(self.waist_radii[0], self.hem_radii[0], flare) + 0.006

    CHAIN_Z = (0.80, 0.70, 0.60, 0.50)   # heads of a skirt chain's four joints; its tail is at the hem

    def skirt_bone(self, chain, joint):
        """Name of a skirt chain's bone: joint 1..4, or 'end' for the tail."""
        return f"C1_Skirt_{chain.replace('_Skirt', '_')}_{joint}"

    def skirt_chain_points(self, chain):
        """World positions of one chain's joints and tail, just inside the cloth."""
        theta = next(angle for angle, name in self.chain_angles if name == chain)
        points = []
        for z in self.CHAIN_Z + (self.HEM_Z,):
            t = (self.WAIST_Z - z) / (self.WAIST_Z - self.HEM_Z)
            point = self.skirt_point(theta, t, offset=-0.012, folds=0.0)
            point.z = z
            points.append(point)
        return points

    def skirt_weights(self, co):
        """Hips at the waistband, then the skirt's own spring chains: the two nearest in angle, the two joints nearest in height."""
        hips = smoothstep(self.CHAIN_Z[0] + 0.01, 0.97, co.z)
        heads = self.CHAIN_Z
        along = {}
        for k, head in enumerate(heads):
            # joint k carries the cloth from its own head down to the next head, with a soft change-over at each head
            upper = 1.0 if k == 0 else smoothstep(head + 0.03, head - 0.03, co.z)
            lower = 1.0 if k == len(heads) - 1 else smoothstep(heads[k + 1] + 0.03, heads[k + 1] - 0.03, co.z)
            along[k + 1] = max(0.0, upper - lower) if k < len(heads) - 1 else upper
        total = sum(along.values()) or 1.0
        theta = math.atan2(co.y - self.waist_center.y, co.x) % TAU
        angles = self.chain_angles
        count = len(angles)
        weights = {"J_Bip_C_Hips": hips}
        for k in range(count):
            a0, name0 = angles[k]
            a1, name1 = angles[(k + 1) % count]
            span = (a1 - a0) % TAU
            turned = (theta - a0) % TAU
            if turned <= span:
                blend = smoothstep(0.0, 1.0, turned / span)
                for name, share in ((name0, 1.0 - blend), (name1, blend)):
                    for joint, part in along.items():
                        bone = self.skirt_bone(name, joint)
                        weights[bone] = weights.get(bone, 0.0) + (1.0 - hips) * share * part / total
                break
        return tidy_weights(weights)

    def ensure_skirt_bones(self):
        """Add the skirt chains to the armature (children of the thighs), or move them if they are already there."""
        armature = self.ref.armature
        was_hidden = armature.hide_get()
        armature.hide_set(False)
        previous = bpy.context.view_layer.objects.active
        bpy.context.view_layer.objects.active = armature
        bpy.ops.object.mode_set(mode="EDIT")
        bones = armature.data.edit_bones
        for chain in SKIRT_CHAINS:
            points = self.skirt_chain_points(chain)
            names = [self.skirt_bone(chain, joint) for joint in (1, 2, 3, 4, "end")]
            for name in names:
                if bones.get(name) is None:
                    bones.new(name)
            # look every bone up by name from here on: making bones moves the others in memory
            parent_name = "J_Bip_L_UpperLeg" if chain.startswith("L_") else "J_Bip_R_UpperLeg"
            for k, name in enumerate(names):
                bone = bones[name]
                bone.head = points[k]
                bone.tail = points[k + 1] if k + 1 < len(points) else points[k] + (points[k] - points[k - 1]).normalized() * 0.04
                bone.use_connect = False
                bone.parent = bones[parent_name]
                bone.use_deform = name.rsplit("_", 1)[1] != "end"
                parent_name = name
        bpy.ops.object.mode_set(mode="OBJECT")
        bpy.context.view_layer.objects.active = previous
        armature.hide_set(was_hidden)

    # ---- hat: fitted to the head and hair in a plane tipped back, so her face shows from above -------------------------
    HAT_TIP = 17.0   # degrees the hat sits tipped back

    def _fit_hat(self):
        origin = Vector((0.0, 0.032, 1.452))
        self.hat_matrix = Matrix.Translation(origin) @ Matrix.Rotation(math.radians(-self.HAT_TIP), 4, "X") @ Matrix.Rotation(math.radians(4.0), 4, "Y")
        rotation = self.hat_matrix.to_3x3()
        radii = []
        for k in range(self.FIT):
            theta = TAU * k / self.FIT
            direction = rotation @ Vector((math.cos(theta), math.sin(theta), 0.0))
            best = 0.08
            for lift in (0.0, 0.012, 0.024):
                distance = self.ref.cast_in_head(origin + rotation @ Vector((0, 0, lift)), direction, 0.3)
                if distance is not None:
                    best = max(best, distance)
            radii.append(best + 0.008)
        self.hat_base = smooth_ring(radii, passes=3)
        self.hat_mean = sum(self.hat_base) / self.FIT
        # the crown's spine: it first leans forward until it stands upright in the world (the hat sits tipped back), and
        # only its last third crooks over towards the back and a little to her right. Upright and tall, it is the mark
        # that shows which way she is from across the island.
        self.crown_length = 0.56
        bend_towards = Vector((-0.28, 1.0, 0.0)).normalized()
        self.crown_side = Vector((0, 0, 1)).cross(bend_towards)
        self.crown_bend = bend_towards
        steps = 60
        position = Vector((0.0, 0.0, 0.0))
        self.crown_spine = []
        for i in range(steps + 1):
            t = i / steps
            angle = -math.radians(self.HAT_TIP) * smoothstep(0.0, 0.28, t) + 1.55 * smoothstep(0.48, 1.0, t) ** 1.5
            tangent = Vector((0, 0, 1)) * math.cos(angle) + bend_towards * math.sin(angle)
            normal = bend_towards * math.cos(angle) - Vector((0, 0, 1)) * math.sin(angle)
            self.crown_spine.append((position.copy(), tangent, normal))
            position += tangent * (self.crown_length / steps)

    CROWN_PROFILE = [(0.0, 1.0), (0.08, 1.0), (0.18, 0.95), (0.30, 0.83), (0.43, 0.66), (0.56, 0.49), (0.68, 0.35), (0.79, 0.23), (0.89, 0.13), (0.96, 0.06), (1.0, 0.012)]

    def crown_point(self, theta, t, offset=0.0):
        """A point of the hat's crown in world space: angle around it, 0..1 from the head to the tip."""
        position = t * (len(self.crown_spine) - 1)
        low = min(int(position), len(self.crown_spine) - 2)
        blend = position - low
        origin = self.crown_spine[low][0].lerp(self.crown_spine[low + 1][0], blend)
        normal = self.crown_spine[low][2].lerp(self.crown_spine[low + 1][2], blend).normalized()
        direction = Vector((math.cos(theta), math.sin(theta), 0.0))
        radius = lerp(ring_lookup(self.hat_base, theta), self.hat_mean, smoothstep(0.0, 0.5, t)) * sample_table(self.CROWN_PROFILE, t)
        radius *= 1.0 + 0.05 * smoothstep(0.0, 0.25, t) * math.sin(3 * theta + 6.0 * t)
        radius += offset
        local = origin + (normal * direction.dot(self.crown_bend) + self.crown_side * direction.dot(self.crown_side)) * radius
        return self.hat_matrix @ local

    BRIM_RADIUS = 0.46

    def brim_point(self, theta, rho, drop=0.0):
        """A point of the brim in world space: rho 0 at the crown, 1 at the edge; drop lowers it (the underside)."""
        inner = ring_lookup(self.hat_base, theta) + 0.002
        outer = self.BRIM_RADIUS + 0.018 * math.cos(2 * theta + 0.5) + 0.01 * math.sin(theta * 3 + 1.0)
        radius = lerp(inner, outer, rho)
        front = max(0.0, -math.sin(theta))
        back = max(0.0, math.sin(theta))
        z = -0.004 - 0.03 * rho ** 2
        z += 0.02 * math.sin(3 * theta + 0.6) * rho ** 1.5 + 0.008 * math.sin(5 * theta + 2.1) * rho ** 2
        z += 0.045 * front ** 2 * rho ** 2 - 0.03 * back ** 2 * rho ** 2
        # only the front of the brim keeps the hat's tip (it lifts off her face); behind her the brim lies level in the
        # world, so that from above the hat is still a wide disc
        z += math.tan(math.radians(self.HAT_TIP)) * (radius - inner) * back
        return self.hat_matrix @ Vector((radius * math.cos(theta), radius * math.sin(theta), z - drop))

    # ---- arms and legs ---------------------------------------------------------------------------------------------------
    def _fit_limbs(self):
        ref = self.ref
        self.arm_fit = {}
        self.leg_fit = {}
        for side in (1, -1):
            samples = []
            for i in range(26):
                x = 0.08 + i * 0.018
                center = ref.slab_center(0, side * x, 0.011, lambda co: co.z > 1.15)
                center = Vector((side * x, 0.021, 1.216)) if center is None else Vector((side * x, lerp(0.021, center.y, 0.6), lerp(1.216, center.z, 0.6)))
                radii = []
                for k in range(self.FIT):
                    phi = TAU * k / self.FIT
                    distance = ref.cast_out(center, Vector((0.0, math.cos(phi), math.sin(phi))), 0.2) or 0.2
                    radii.append(min(distance, 0.05))
                samples.append((x, center, smooth_ring(radii)))
            self.arm_fit[side] = samples
            hip = ref.bone("J_Bip_L_UpperLeg" if side > 0 else "J_Bip_R_UpperLeg")
            knee = ref.bone("J_Bip_L_LowerLeg" if side > 0 else "J_Bip_R_LowerLeg")
            ankle = ref.bone("J_Bip_L_Foot" if side > 0 else "J_Bip_R_Foot")
            samples = []
            for i in range(36):
                z = 0.06 + i * 0.02
                axis = knee.lerp(ankle, (knee.z - z) / (knee.z - ankle.z)) if z < knee.z else knee.lerp(hip, (z - knee.z) / (hip.z - knee.z))
                center = ref.slab_center(2, z, 0.011, lambda co: co.x * side > 0.004)
                center = Vector((axis.x, axis.y, z)) if center is None else Vector((lerp(axis.x, center.x, 0.7), lerp(axis.y, center.y, 0.7), z))
                radii = []
                for k in range(self.FIT):
                    theta = TAU * k / self.FIT
                    distance = ref.cast_out(center, Vector((math.cos(theta), math.sin(theta), 0.0)), 0.2) or 0.2
                    radii.append(min(distance, 0.085))
                samples.append((z, center, smooth_ring(radii)))
            self.leg_fit[side] = samples

    @staticmethod
    def _limb_lookup(samples, position, angle):
        position = max(samples[0][0], min(samples[-1][0], position))
        upper = next(i for i in range(1, len(samples)) if position <= samples[i][0] + 1e-9)
        t = (position - samples[upper - 1][0]) / (samples[upper][0] - samples[upper - 1][0])
        center = samples[upper - 1][1].lerp(samples[upper][1], t)
        radius = lerp(ring_lookup(samples[upper - 1][2], angle), ring_lookup(samples[upper][2], angle), t)
        return center, radius

    def arm_point(self, side, x, phi, offset=0.0, least=0.0):
        center, radius = self._limb_lookup(self.arm_fit[side], x, phi)
        radius = max(radius + offset, least)
        return Vector((side * x, center.y + radius * math.cos(phi), center.z + radius * math.sin(phi)))

    def leg_point(self, side, z, theta, offset=0.0, least=0.0):
        center, radius = self._limb_lookup(self.leg_fit[side], z, theta)
        radius = max(radius + offset, least)
        return Vector((center.x + radius * math.cos(theta), center.y + radius * math.sin(theta), z))

    # ------------------------------------------------------------------------------------------------------------------
    # parts
    # ------------------------------------------------------------------------------------------------------------------
    def build(self, b):
        self.hat(b)
        self.blouse(b)
        self.skirt(b)
        self.apron(b)
        self.kerchief(b)
        self.boots(b)
        self.winter(b)

    def hat(self, b):
        group = "C1_Hat"
        segments = b.seg(32, 14)
        thetas = [TAU * k / segments for k in range(segments)]
        # crown
        crown_rows = b.rows([0.0, 0.08, 0.18, 0.30, 0.43, 0.56, 0.68, 0.79, 0.89, 0.96])
        points = [[self.crown_point(theta, t) for theta in thetas] for t in crown_rows]
        index = b.grid(points, "hat_crown", group, close_u=True, weights=HEAD, box=(0, 1, 0, 0.94), vs=[t / crown_rows[-1] for t in crown_rows])
        b.fan(self.crown_point(0.0, 1.0, -0.004), index[-1], "hat_crown", group, weights=HEAD, box=(0.4, 0.6, 0.94, 1.0))
        # brim: a top and an underside that meet in a rounded edge
        brim_rows = b.rows([0.0, 0.2, 0.42, 0.64, 0.84, 1.0])
        top = [[self.brim_point(theta, rho) for theta in thetas] for rho in brim_rows]
        edge = [self.brim_point(theta, 1.012, 0.005) for theta in thetas]
        inside = self.hat_matrix @ Vector((0, 0, -0.03))
        b.grid(top + [edge], "hat_brim_top", group, close_u=True, weights=HEAD, inside=inside, vs=[rho * 0.96 for rho in brim_rows] + [1.0])
        under = [[self.brim_point(theta, rho, lerp(0.013, 0.009, rho)) for theta in thetas] for rho in reversed(brim_rows)]
        b.grid([edge] + under, "hat_brim_under", group, close_u=True, weights=HEAD, inside=self.hat_matrix @ Vector((0, 0, 0.05)),
               vs=[1.0] + [rho * 0.96 for rho in reversed(brim_rows)])
        # a twine cord round the crown (the hat she starts with)
        cord = [[self.crown_point(theta, t, off) for theta in thetas] for t, off in ((0.016, 0.002), (0.026, 0.0095), (0.040, 0.0105), (0.047, 0.006), (0.054, 0.0105), (0.068, 0.0095), (0.078, 0.002))]
        b.grid(cord, "hat_cord", "C1_HatWorn", close_u=True, weights=HEAD)
        patch_theta = math.radians(-52.0)
        patch = [[self.crown_point(patch_theta + turn, t, 0.0045) for turn in (-0.24, -0.08, 0.08, 0.24)] for t in (0.17, 0.25, 0.33, 0.41)]
        b.grid(patch, "hat_patch", "C1_HatWorn", weights=HEAD, inside=self.hat_matrix @ Vector((0, 0, 0.12)))
        # a sprig tucked in the cord: crossed cards, painted per season
        anchor_theta = math.radians(-128.0)
        anchor = self.crown_point(anchor_theta, 0.05, 0.004)
        outward = (anchor - self.hat_matrix @ Vector((0, 0, 0.05))).normalized()
        up = (self.hat_matrix.to_3x3() @ Vector((0, 0, 1)))
        lean = (up * 0.92 + outward * 0.45).normalized()
        across = lean.cross(outward).normalized()
        for turn, width, height in ((0.0, 0.135, 0.125), (1.25, 0.12, 0.115)):
            wide = (across * math.cos(turn) + outward * math.sin(turn)).normalized()
            card = [[anchor - wide * width / 2 - lean * 0.012, anchor + wide * width / 2 - lean * 0.012],
                    [anchor - wide * width / 2 + lean * height, anchor + wide * width / 2 + lean * height]]
            b.grid(card, "hat_sprig", group, weights=HEAD)

        # level 5: a wide cloth band with a bow
        group = "C1_HatRibbon"
        band = [[self.crown_point(theta, t, off) for theta in thetas] for t, off in ((0.012, 0.004), (0.03, 0.0095), (0.130, 0.0095), (0.150, 0.004))]
        b.grid(band, "hat_band", group, close_u=True, weights=HEAD)
        bow_theta = math.radians(38.0)
        knot = self.crown_point(bow_theta, 0.080, 0.014)
        out = (knot - self.crown_point(bow_theta, 0.080, 0.0)).normalized()
        tangent = (self.crown_point(bow_theta + 0.05, 0.080) - self.crown_point(bow_theta - 0.05, 0.080)).normalized()
        upward = out.cross(tangent).normalized()
        if upward.z < 0:
            upward = -upward
        frame = Matrix((tangent, upward, out)).transposed()
        b.ellipsoid(knot, (0.02, 0.024, 0.016), "hat_bow", group, weights=HEAD, rotation=frame, segments=8, rings=5, box=(0.4, 0.6, 0.0, 1.0))
        for sign in (-1, 1):
            tilt = Matrix.Rotation(sign * -0.38, 3, "Z") @ Matrix.Rotation(sign * 0.35, 3, "Y")
            center = knot + tangent * sign * 0.066 + upward * 0.02 + out * 0.012
            b.ellipsoid(center, (0.064, 0.04, 0.011), "hat_bow", group, weights=HEAD, rotation=frame @ tilt, segments=10, rings=5,
                        box=(0.0, 0.4, 0.0, 1.0) if sign < 0 else (0.6, 1.0, 0.0, 1.0))
            # a tail lying on the brim
            rows = []
            for s in (0.0, 0.35, 0.7, 1.0):
                theta = bow_theta + sign * (0.10 + 0.20 * s)
                middle = self.brim_point(theta, 0.03 + 0.50 * s, -0.006 - 0.004 * math.sin(s * math.pi))
                if s == 0.0:
                    middle = knot - upward * 0.012
                half = tangent * (0.014 + 0.010 * s)
                rows.append([middle - half, middle + half])
            b.grid(rows, "hat_band", group, weights=HEAD, box=(0.02, 0.12, 0.1, 0.9), inside=self.hat_matrix @ Vector((0, 0, -0.2)))

        # level 9: a feather that glows a little
        group = "C1_HatFeather"
        root_theta = math.radians(150.0)
        root = self.crown_point(root_theta, 0.07, 0.008)
        out = (root - self.crown_point(root_theta, 0.07, 0.0)).normalized()
        rise = (up * 0.9 + out * 0.42 + self.hat_matrix.to_3x3() @ Vector((0.3, 0.2, 0))).normalized()
        wide = rise.cross(out).normalized()
        for across in (wide, (wide * 0.35 + out * 0.94).normalized()):
            rows = []
            for s in (0.0, 0.25, 0.5, 0.75, 1.0):
                middle = root + rise * 0.26 * s + out * 0.09 * s * s - self.hat_matrix.to_3x3() @ Vector((0, 0, 0.04 * s ** 3))
                rows.append([middle - across * 0.036, middle + across * 0.036])
            b.grid(rows, "feather", group, weights=HEAD)

    def blouse(self, b):
        group = "C1_Base"
        segments = b.seg(28, 14)
        thetas = [TAU * k / segments for k in range(segments)]
        rows = b.rows([0.95, 0.985, 1.02, 1.06, 1.10, 1.14, 1.17, 1.20, 1.225, 1.245, 1.262])
        ease = [(0.95, 0.014), (1.02, 0.013), (1.12, 0.011), (1.20, 0.010), (1.262, 0.012)]
        points = [[self.torso_point(theta, z, sample_table(ease, z)) for theta in thetas] for z in rows]
        index = b.grid(points, "bodice", group, close_u=True, box=(0, 1, 0, 0.9), vs=[(z - 0.95) / 0.312 for z in rows])
        # a small stand collar closing the neck
        collar = [[self.torso_point(theta, 1.262, 0.012) + Vector((0, 0, 0.0)) for theta in thetas],
                  [self.torso_point(theta, 1.262, 0.010) + Vector((0, 0, 0.018)) for theta in thetas],
                  [self.torso_point(theta, 1.262, 0.002) + Vector((0, 0, 0.016)) for theta in thetas]]
        b.grid(collar, "bodice", group, close_u=True, box=(0, 1, 0.9, 1.0))
        # puffed sleeves gathered into a rolled cuff above the elbow
        ring = b.seg(16, 8)
        phis = [TAU * k / ring for k in range(ring)]
        profile = [(0.0, 0.012, 0.0), (0.10, 0.015, 0.0), (0.26, 0.029, 0.0), (0.44, 0.035, 0.0), (0.62, 0.032, 0.0), (0.76, 0.023, 0.0),
                   (0.855, 0.013, 0.0), (0.885, 0.022, 0.0), (0.93, 0.026, 0.0), (0.985, 0.023, 0.0), (1.0, 0.016, 0.0)]
        x0, x1 = 0.086, 0.300
        for side in (1, -1):
            sleeve = []
            kept = b.rows(profile[:7]) + profile[7:]
            for t, puff, _ in kept:
                x = lerp(x0, x1, t)
                # a puff hangs: fuller underneath and behind than on top
                sleeve.append([self.arm_point(side, x, phi, puff * (1.0 - 0.22 * math.sin(phi)) + 0.004, least=0.03) for phi in phis])
            split = len(kept) - 4
            b.grid(sleeve[:split + 1], "sleeve", group, close_u=True, box=(0, 1, 0.3, 1.0), vs=[1.0 - row[0] / 0.855 for row in kept[:split + 1]])
            b.grid(sleeve[split:], "sleeve", group, close_u=True, box=(0, 1, 0.0, 0.3), vs=[1.0 - (row[0] - 0.855) / 0.145 for row in kept[split:]])
            lip = [sleeve[-1], [self.arm_point(side, x1 + 0.002, phi, 0.002) for phi in phis]]
            b.grid(lip, "dark", group, close_u=True, box=(0.1, 0.4, 0.1, 0.9))

    def skirt(self, b):
        group = "C1_Skirt"
        segments = b.seg(48, 24)
        thetas = [TAU * k / segments for k in range(segments)]
        rows = b.rows([0.0, 0.05, 0.12, 0.21, 0.31, 0.42, 0.53, 0.64, 0.75, 0.86, 0.94, 1.0])
        points = [[self.skirt_point(theta, t) for theta in thetas] for t in rows]
        if b.far:
            # from afar (about a dozen pixels of her) the tartan, the hem ribbon and the petticoat are a flicker of thin stripes that the
            # gravel swallows: the far copy is one plain dark skirt (its own flat patch of the sheet), which the apron stands on
            b.grid(points, "skirt_far", group, close_u=True, weights=self.skirt_weights, inside=Vector((0, 0, 1.4)), inward=True,
                   vs=[1.0 - t for t in rows], box=(0.3, 0.7, 0.2, 0.8))
            return
        b.grid(points, "skirt", group, close_u=True, weights=self.skirt_weights, inside=Vector((0, 0, 1.4)), inward=True, vs=[1.0 - t for t in rows])
        # a petticoat peeping below the hem
        under = [[self.skirt_point(theta, t, offset=off, folds=0.8) for theta in thetas] for t, off in ((0.80, -0.012), (0.95, -0.012), (1.045, -0.010))]
        b.grid(under, "petticoat", group, close_u=True, weights=self.skirt_weights, inside=Vector((0, 0, 1.4)), inward=True, vs=[1.0, 0.45, 0.0])

    POUCH_ARC = -0.105        # the tool pouch sits on her right hip, this far round from the centre line (metres)
    POUCH_HALF = 0.055
    POUCH_T = (0.16, 0.425)   # from its mouth to its bottom, as shares of the skirt's length
    BOW_TURN = 1.2            # the apron's bow is tied this far (radians) round from the middle of her back towards her left,
                              # where her hair does not hide it
    APRON_WRAP = (math.radians(158.0), math.radians(138.0))   # how far round the apron reaches each way, at the waist and lower down
    APRON_FRONT = 0.38        # the share of that reach which is painted as the apron's front
    APRON_LENGTH = 0.64       # how far down the skirt the apron hangs (a share of the skirt's length); the dark skirt shows below it
    WAISTBAND = (0.972, 1.030)   # the waistband's lower and upper edge (metres up): the wide dark line between blouse and apron
    # the far copy: a shorter panel, so that a tall band of the dark skirt frames it from below (it still wraps far enough round for
    # its two wings to show beside her hair from behind); it stands a little off the skirt, the pouch is bigger and stands further
    # out of her outline, the waistband is wider
    FAR_APRON_WRAP = (math.radians(138.0), math.radians(116.0))
    FAR_APRON_LENGTH = 0.58
    FAR_APRON_LIFT = 0.022
    FAR_POUCH = (1.3, 1.7)       # the pouch's width and depth, times the near copy's
    FAR_WAISTBAND = (0.955, 1.048)
    # the far copy, seen from behind (round 4): one wing only, the one on her right (-1), goes on round her hip onto her back as far
    # as this, at every height, and ends in a square corner: a patch of linen below her hair whose bottom edge cuts straight
    # across the dark skirt. The other wing stays short, so the skirt behind her left hip is still one dark shape.
    FAR_APRON_WING = (-1, math.radians(162.0))
    FAR_APRON_WING_COLUMNS = 2

    def apron(self, b):
        group = "C1_Skirt"
        front = -math.pi / 2
        up = Vector((0.0, 0.0, 1.0))

        def panel_point(arc, t, lift=0.0):
            """A point of the apron: arc metres to her left of the centre line, t down the skirt."""
            flare = skirt_flare(t)
            radius = lerp(self.waist_radii[0], self.hem_radii[0], flare)
            return self.skirt_point(front + arc / radius, t, offset=self.skirt_cover(t) + lift, folds=0.0)

        # the panel wraps round her hips and leaves the skirt showing behind, so that the apron reads from the side and
        # the back as well; on the sheet its front takes the middle and the two wings share the narrow margins
        columns = b.seg(24, 12)
        wrap = self.FAR_APRON_WRAP if b.far else self.APRON_WRAP
        length = self.FAR_APRON_LENGTH if b.far else self.APRON_LENGTH
        stand_off = self.FAR_APRON_LIFT if b.far else 0.0
        t_rows = b.rows([length * share for share in (0.0, 0.095, 0.216, 0.351, 0.486, 0.622, 0.757, 0.865, 0.946, 1.0)])
        round_from = 0.757 * length   # below this the two lower corners are rounded off
        wing_side, wing_reach = self.FAR_APRON_WING if b.far else (0, 0.0)
        wing_columns = self.FAR_APRON_WING_COLUMNS if wing_side else 0
        # each column's place across the panel: -1..1 over the panel proper (negative is her right), beyond that out along the wing
        wing_share = (wing_reach - wrap[1]) / wrap[1] if wing_side else 0.0
        places = [2.0 * c / columns - 1.0 for c in range(columns + 1)]
        wing = [wing_side * (1.0 + wing_share * k / wing_columns) for k in range(1, wing_columns + 1)]
        places = wing[::-1] + places if wing_side < 0 else places + wing
        rows = []
        for t in t_rows:
            half = lerp(wrap[0], wrap[1], smoothstep(0.0, 0.6, t))
            rounded = half
            if t > round_from:
                rounded = half * math.sqrt(max(0.05, 1.0 - ((t - round_from) / (length - round_from) / 1.167) ** 2))
            row = []
            for a in places:
                if wing_side and a * wing_side > 0.0:
                    # the wing's side is not rounded off: it keeps its width down to the bottom edge
                    angle = a * half if abs(a) <= 1.0 else wing_side * lerp(half, wing_reach, (abs(a) - 1.0) / wing_share)
                else:
                    angle = a * rounded
                row.append(self.skirt_point(front + angle, t, offset=self.skirt_cover(t) + stand_off * smoothstep(0.0, 0.3, t), folds=0.0))
            rows.append(row)
        us = []
        for a in places:
            furthest = 1.0 + wing_share if wing_side and a * wing_side > 0.0 else 1.0
            reach_u = 0.38 * min(abs(a), self.APRON_FRONT) / self.APRON_FRONT + 0.12 * max(0.0, abs(a) - self.APRON_FRONT) / (furthest - self.APRON_FRONT)
            us.append(0.5 + math.copysign(reach_u, a))
        b.grid(rows, "apron_panel", group, weights=self.skirt_weights, inside=Vector((0, 0.1, 0.7)), us=us, vs=[1.0 - t / length for t in t_rows])

        # one leather tool pouch on her right hip: it stands out from the apron and its mouth is open
        wide, deep = self.FAR_POUCH if b.far else (1.0, 1.0)
        centre, reach = self.POUCH_ARC - (wide - 1.0) * self.POUCH_HALF * 0.6, self.POUCH_HALF * wide   # the far copy grows towards her side
        t_top, t_bottom = self.POUCH_T
        across = (-1.0, -0.92, -0.5, 0.0, 0.5, 0.92, 1.0)
        share = (0.0, 0.8, 1.0, 1.0, 1.0, 0.8, 0.0)
        depths = [(t_top, 0.034), (0.20, 0.036), (0.27, 0.034), (0.34, 0.031), (0.40, 0.024), (t_bottom, 0.004)]
        pouch = [[panel_point(centre + reach * a, t, stand_off + 0.002 + depth * deep * s) for a, s in zip(across, share)] for t, depth in depths]
        b.grid(pouch, "pocket", group, weights=self.skirt_weights, inside=Vector((0, 0.1, 0.7)),
               us=[0.0, 0.06, 0.28, 0.5, 0.72, 0.94, 1.0], vs=[1.0 - (t - t_top) / (t_bottom - t_top) for t, _ in depths])
        mouth = [pouch[0], [panel_point(centre + reach * a, t_top + 0.03, stand_off + 0.004) for a in across]]
        b.grid(mouth, "dark", group, weights=self.skirt_weights, box=(0.1, 0.9, 0.1, 0.9), inside=panel_point(centre, 0.36, 0.0))
        # two straps hang it from the waistband
        for shift in (-0.032, 0.032):
            strap = []
            for s in (0.0, 0.35, 0.7, 1.0):
                t = lerp(-0.012, t_top + 0.012, s)
                lift = lerp(0.0145, 0.0385, s ** 1.5)
                strap.append([panel_point(centre + shift - 0.009, max(t, 0.0), lift) + up * min(t, 0.0) * -0.62,
                              panel_point(centre + shift + 0.009, max(t, 0.0), lift) + up * min(t, 0.0) * -0.62])
            b.grid(strap, "pocket", group, weights=self.skirt_weights, box=(0.3, 0.42, 0.25, 0.7), inside=Vector((0, 0.1, 0.7)))
        # in the pouch a trowel and what she has just picked
        outward = (panel_point(centre, 0.2, 0.05) - panel_point(centre, 0.2, 0.0)).normalized()
        tangent = (panel_point(centre + 0.01, 0.2) - panel_point(centre - 0.01, 0.2)).normalized()
        handle_base = panel_point(centre + 0.022, t_top + 0.02, 0.019)
        handle_axis = (up * 0.085 + outward * 0.02 + tangent * 0.012).normalized()
        handle_side = handle_axis.cross(outward).normalized()
        handle_front = handle_side.cross(handle_axis)
        ring = b.seg(8, 6)
        handle = []
        for s, radius in ((-0.02, 0.006), (0.0, 0.0085), (0.035, 0.0105), (0.062, 0.0095), (0.072, 0.006)):
            handle.append([handle_base + handle_axis * s + (handle_side * math.cos(TAU * k / ring) + handle_front * math.sin(TAU * k / ring)) * radius for k in range(ring)])
        index = b.grid(handle, "props", group, close_u=True, weights=self.skirt_weights, box=(0.55, 1.0, 0.0, 1.0))
        b.fan(handle_base + handle_axis * 0.077, index[-1], "props", group, weights=self.skirt_weights, box=(0.6, 0.95, 0.8, 1.0))
        sprig_base = panel_point(centre - 0.024, t_top + 0.03, 0.017)
        sprig_up = up * 0.115 + outward * 0.035 - tangent * 0.02
        sprig_wide = tangent * 0.045
        card = [[sprig_base - sprig_wide, sprig_base + sprig_wide], [sprig_base - sprig_wide + sprig_up, sprig_base + sprig_wide + sprig_up]]
        b.grid(card, "props", group, weights=self.skirt_weights, box=(0.0, 0.5, 0.0, 1.0))

        # the bib over the chest
        group = "C1_Base"
        columns = b.seg(8, 4)
        bib_rows = b.rows([1.0, 1.04, 1.08, 1.115, 1.15, 1.18])
        bib = []
        for z in bib_rows:
            half = lerp(0.086, 0.064, (z - 1.0) / 0.18)
            row = []
            for c in range(columns + 1):
                arc = lerp(-half, half, c / columns)
                radius = (self.torso_point(front, z) - self.torso_rings[0][0]).to_2d().length or 0.09
                dip = 0.008 * (1.0 - (2 * c / columns - 1) ** 2) if z >= 1.18 else 0.0
                row.append(self.torso_point(front + arc / max(radius, 0.07), z - dip, 0.020))
            bib.append(row)
        b.grid(bib, "apron_bib", group, inside=Vector((0, 0.05, 1.1)), vs=[(z - 1.0) / 0.18 for z in bib_rows])
        # straps from the bib's corners up to the back of the neck
        for sign in (1, -1):
            strap = []
            for s in (0.0, 0.3, 0.6, 0.85, 1.0):
                z = lerp(1.176, 1.268, s)
                radius = 0.08
                theta = front + sign * lerp(0.056 / radius, 1.25, s ** 1.3)
                middle = self.torso_point(theta, z, 0.021 - 0.006 * s)
                tangent = (self.torso_point(theta + 0.05, z) - self.torso_point(theta - 0.05, z)).normalized()
                strap.append([middle - tangent * 0.013, middle + tangent * 0.013])
            b.grid(strap, "apron_band", group, box=(0.0, 0.3, 0.0, 1.0), inside=Vector((0, 0.03, 1.15)))

        group = "C1_Skirt"
        # the waistband, tied in a big bow behind her left hip
        segments = b.seg(40, 20)
        thetas = [TAU * k / segments for k in range(segments)]
        band = []
        low, high = self.FAR_WAISTBAND if b.far else self.WAISTBAND
        rise = 0.0165 if b.far else 0.0135
        for z, off in ((low, 0.004), (low + 0.007, rise), (high - 0.007, rise), (high, 0.004)):
            band.append([self.skirt_point(theta, 0.0, offset=off, folds=0.0) + Vector((0, 0, z - self.WAIST_Z)) for theta in thetas])
        b.grid(band, "apron_band", group, close_u=True, box=(0.3, 1.0, 0.0, 1.0))
        bow = math.pi / 2 - self.BOW_TURN
        outward = Vector((math.cos(bow), math.sin(bow), 0.0))
        tangent = Vector((math.sin(bow), -math.cos(bow), 0.0))
        frame = Matrix((tangent, outward, up)).transposed()
        knot = self.skirt_point(bow, 0.0, offset=0.024, folds=0.0)
        hips_spine = None
        b.ellipsoid(knot, (0.022, 0.018, 0.024), "apron_band", group, weights=hips_spine, rotation=frame, segments=8, rings=5, box=(0.35, 0.55, 0.1, 0.9))
        for sign, length in ((1, 1.0), (-1, 0.78)):
            tilt = Matrix.Rotation(sign * 0.35, 3, "Y")
            b.ellipsoid(knot + tangent * sign * 0.064 + outward * 0.010 + up * 0.014, (0.060, 0.019, 0.040), "apron_band", group, weights=hips_spine,
                        rotation=frame @ tilt, segments=10, rings=5, box=(0.3, 1.0, 0.0, 1.0))
            # the ends hang down over the skirt
            tail = []
            for s in (0.0, 0.25, 0.5, 0.75, 1.0):
                t = 0.02 + 0.50 * length * s
                flare = skirt_flare(t)
                radius = lerp(self.waist_radii[0], self.hem_radii[0], flare)
                arc = sign * (0.014 + 0.065 * s)
                half = 0.018 + 0.010 * s
                tail.append([self.skirt_point(bow + (arc - half) / radius, t, offset=self.skirt_cover(t) + 0.007, folds=0.0),
                             self.skirt_point(bow + (arc + half) / radius, t, offset=self.skirt_cover(t) + 0.007, folds=0.0)])
            b.grid(tail, "apron_band", group, weights=self.skirt_weights, box=(0.3, 0.6, 0.0, 1.0), inside=Vector((0, 0, 0.8)))

    NECK = {"J_Bip_C_UpperChest": 0.75, "J_Bip_C_Neck": 0.25}

    def _neck_roll(self, b, region, group, radii, tube, center_z, tilt, box):
        """A rolled cloth round the neck: a ring whose section is a flattened oval. u runs round the neck, v round the roll."""
        steps = b.seg(22, 12)
        section = b.seg(8, 6)
        center = Vector((0.0, 0.020, center_z))
        rows = []
        for k in range(section):
            angle = TAU * k / section
            row = []
            for i in range(steps):
                theta = TAU * i / steps
                radial = Vector((math.cos(theta), math.sin(theta), 0.0))
                middle = center + Vector((radii[0] * radial.x, radii[1] * radial.y, tilt * math.sin(theta)))
                fuller = 1.0 + 0.25 * max(0.0, -math.sin(theta))
                row.append(middle + radial * tube[0] * fuller * math.cos(angle) + Vector((0, 0, tube[1] * fuller * math.sin(angle))))
            rows.append(row)
        made = len(b.faces)
        b.grid(rows, region, group, close_u=True, close_v=True, weights=self.NECK, box=box)
        # a ring has no single inside point: turn each face away from the roll's own centre line
        score = 0.0
        for corners, _uvs, _group in b.faces[made:]:
            a, c, d = (b.points[i] for i in corners[:3])
            face_center = sum((b.points[i] for i in corners), Vector()) / len(corners)
            theta = math.atan2(face_center.y - center.y, face_center.x - center.x)
            line = center + Vector((radii[0] * math.cos(theta), radii[1] * math.sin(theta), tilt * math.sin(theta)))
            score += (c - a).cross(d - a).dot(face_center - line)
        if score < 0.0:
            b.faces[made:] = [(list(reversed(corners)), list(reversed(uvs)), face_group) for corners, uvs, face_group in b.faces[made:]]
        return center

    def kerchief(self, b):
        """A cotton kerchief: a slim roll round the neck, its triangle hanging in front, the knot and two ends at her left."""
        group = "C1_Base"
        center = self._neck_roll(b, "kerchief", group, (0.049, 0.052), (0.008, 0.013), 1.264, 0.014, (0.0, 1.0, 0.5, 1.0))
        front = -math.pi / 2
        # the triangle: wide at the neck, its point a little to her left over the top of the bib
        rows = []
        steps = b.rows([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
        columns = b.seg(6, 4)
        for s in steps:
            z = lerp(1.262, 1.176, s)
            half = 0.064 * (1.0 - s) ** 0.85 + 0.003
            lean = 0.010 * s
            row = []
            for c in range(columns + 1):
                arc = lerp(-half, half, c / columns) + lean
                theta = front + arc / 0.075
                sag = 0.006 * math.sin(math.pi * s) * (1.0 - abs(2 * c / columns - 1))
                row.append(self.torso_point(theta, z, 0.0275 - 0.004 * s + sag))
            rows.append(row)
        b.grid(rows, "kerchief", group, weights=self.NECK, box=(0.25, 0.97, 0.0, 0.5), inside=Vector((0, 0.03, 1.2)), vs=[1.0 - s for s in steps])
        knot_theta = front + 1.05
        knot = center + Vector((0.060 * math.cos(knot_theta), 0.064 * math.sin(knot_theta), -0.012))
        b.ellipsoid(knot, (0.013, 0.012, 0.014), "kerchief", group, weights=self.NECK, segments=8, rings=5, box=(0.0, 0.2, 0.0, 0.5))
        for turn, drop in ((-0.20, 0.055), (0.22, 0.048)):
            rows = []
            for s in (0.0, 0.5, 1.0):
                theta = knot_theta + turn * s
                z = knot.z - drop * s
                middle = self.torso_point(theta, z, 0.028 - 0.002 * s) if s > 0 else knot + Vector((0, 0, -0.006))
                tangent = (self.torso_point(theta + 0.05, z) - self.torso_point(theta - 0.05, z)).normalized()
                half = 0.006 + 0.012 * math.sin(math.pi * min(1.0, s * 1.3)) * (1.0 - 0.6 * s)
                rows.append([middle - tangent * half, middle + tangent * half])
            b.grid(rows, "kerchief", group, weights=self.NECK, box=(0.03, 0.2, 0.05, 0.45), inside=Vector((0, 0.03, 1.2)))

    def boots(self, b):
        group = "C1_Base"
        ring = b.seg(14, 8)
        thetas = [TAU * k / ring for k in range(ring)]
        for side in (1, -1):
            # the shaft, wide at the top
            shaft_rows = b.rows([0.085, 0.13, 0.18, 0.235, 0.29, 0.335])
            shaft = [[self.leg_point(side, z, theta, 0.013, least=lerp(0.047, 0.060, smoothstep(0.1, 0.335, z))) for theta in thetas] for z in shaft_rows]
            lip = [[self.leg_point(side, 0.347, theta, 0.013, least=0.064) for theta in thetas],
                   [self.leg_point(side, 0.353, theta, 0.008, least=0.059) for theta in thetas]]
            b.grid(shaft + lip, "boot_shaft", group, close_u=True, vs=[(z - 0.085) / 0.268 for z in shaft_rows] + [0.978, 1.0])
            inner = [lip[1], [self.leg_point(side, 0.325, theta, 0.004, least=0.05) for theta in thetas]]
            b.grid(inner, "dark", group, close_u=True, box=(0.1, 0.4, 0.1, 0.9), inward=True)
            # a knitted sock folded over the top
            sock = [[self.leg_point(side, z, theta, off, least=least) for theta in thetas]
                    for z, off, least in ((0.33, 0.006, 0.05), (0.372, 0.011, 0.052), (0.385, 0.012, 0.05), (0.39, 0.006, 0.044), (0.384, 0.001, 0.0))]
            b.grid(sock, "sock", group, close_u=True)
            # the foot: a rounded loaf from heel to toe
            stations = [(0.074, 0.022, 0.060, 0.016), (0.052, 0.036, 0.096, 0.012), (0.020, 0.042, 0.112, 0.012), (-0.015, 0.045, 0.098, 0.012),
                        (-0.050, 0.048, 0.074, 0.012), (-0.085, 0.049, 0.060, 0.012), (-0.115, 0.045, 0.054, 0.012), (-0.136, 0.033, 0.042, 0.013)]
            center_x = side * 0.070
            around = b.seg(14, 8)
            foot = []
            for y, half, height, base in stations:
                low = min(0.022, height * 0.4)
                row = []
                for k in range(around):
                    angle = TAU * k / around
                    cx = math.copysign(abs(math.cos(angle)) ** 0.8, math.cos(angle))
                    cz = math.copysign(abs(math.sin(angle)) ** 0.8, math.sin(angle))
                    row.append(Vector((center_x + half * cx, y, base + low + (height - low if cz > 0 else low) * cz)))
                foot.append(row)
            index = b.grid(foot, "boot_foot", group, close_u=True, box=(0.0, 1.0, 0.0, 1.0))
            b.fan(Vector((center_x, 0.084, 0.045)), index[0], "boot_foot", group, box=(0.02, 0.12, 0.1, 0.4))
            b.fan(Vector((center_x, -0.148, 0.032)), index[-1], "boot_foot", group, box=(0.45, 0.55, 0.85, 0.98))
            # the sole, a little wider than the foot, with a heel
            sole = []
            for y, half, _height, _base in [(0.088, 0.012, 0, 0)] + stations + [(-0.151, 0.012, 0, 0)]:
                thick = 0.026 if y > 0.03 else 0.017
                half += 0.004
                sole.append([Vector((center_x - half, y, 0.002)), Vector((center_x + half, y, 0.002)),
                             Vector((center_x + half + 0.002, y, thick)), Vector((center_x - half - 0.002, y, thick))])
            b.grid(sole, "sole", group, close_u=True)

    def winter(self, b):
        group = "C1_Winter"
        # a thick scarf with one end hanging in front
        center = self._neck_roll(b, "scarf", group, (0.060, 0.064), (0.021, 0.031), 1.274, 0.012, (0.0, 1.0, 0.55, 1.0))
        start = -math.pi / 2 - 0.42
        rows = []
        for s in b.rows([0.0, 0.2, 0.4, 0.6, 0.8, 1.0]):
            z = lerp(1.262, 1.035, s)
            theta = start + 0.10 * s
            middle = self.torso_point(theta, z, 0.036 - 0.004 * s) + Vector((0, -0.006 * math.sin(s * math.pi), 0))
            tangent = (self.torso_point(theta + 0.05, z) - self.torso_point(theta - 0.05, z)).normalized()
            half = 0.03 + 0.004 * s
            rows.append([middle - tangent * half, middle + tangent * half])
        b.grid(rows, "scarf", group, box=(0.0, 0.45, 0.0, 0.55), inside=Vector((0, 0.05, 1.15)))
        # long sleeves under the rolled cuffs
        ring = b.seg(12, 8)
        phis = [TAU * k / ring for k in range(ring)]
        for side in (1, -1):
            sleeve = [[self.arm_point(side, x, phi, off) for phi in phis]
                      for x, off in ((0.285, 0.006), (0.34, 0.010), (0.42, 0.010), (0.49, 0.010), (0.505, 0.013), (0.53, 0.013), (0.535, 0.004))]
            b.grid(sleeve, "winter_sleeve", group, close_u=True)
        # wool stockings from the boots up under the skirt
        ring = b.seg(12, 8)
        thetas = [TAU * k / ring for k in range(ring)]
        for side in (1, -1):
            stocking_rows = b.rows([0.30, 0.38, 0.46, 0.52, 0.58, 0.64, 0.70])
            stocking = [[self.leg_point(side, z, theta, 0.005) for theta in thetas] for z in stocking_rows]
            b.grid(stocking, "stocking", group, close_u=True, vs=[(z - 0.30) / 0.40 for z in stocking_rows])


# ----------------------------------------------------------------------------------------------------------------------
# into Blender
# ----------------------------------------------------------------------------------------------------------------------
def preview_material():
    material = bpy.data.materials.get("C1_Outfit")
    if material is None:
        material = bpy.data.materials.new("C1_Outfit")
    material.use_nodes = True
    nodes = material.node_tree.nodes
    shader = next((node for node in nodes if node.type == "BSDF_PRINCIPLED"), None)
    atlas_path = OUTFIT_DIR / "build" / "atlas-preview.png"
    if shader is not None and atlas_path.exists():
        texture = nodes.get("Atlas") or nodes.new("ShaderNodeTexImage")
        texture.name = "Atlas"
        image = bpy.data.images.get(atlas_path.name)
        if image is None:
            image = bpy.data.images.load(str(atlas_path))
        else:
            image.reload()
        texture.image = image
        material.node_tree.links.new(texture.outputs["Color"], shader.inputs["Base Color"])
        material.node_tree.links.new(texture.outputs["Alpha"], shader.inputs["Alpha"])
        shader.inputs["Roughness"].default_value = 0.95
    return material


def to_objects(builder, suffix):
    reference = builder.reference
    material = preview_material()
    collection = bpy.data.collections.get("C1") or bpy.data.collections.new("C1")
    if collection.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(collection)
    made = []
    for group in GROUPS:
        faces = [face for face in builder.faces if face[2] == group]
        if not faces:
            continue
        used = sorted({index for face in faces for index in face[0]})
        remap = {old: new for new, old in enumerate(used)}
        points = [builder.points[index] for index in used]
        weights = [builder.weights[index] for index in used]
        # weights taken from the skin are smoothed across the cloth so that it does not crease where the skin does
        neighbours = [set() for _ in used]
        for corners, _uvs, _group in faces:
            for k, corner in enumerate(corners):
                neighbours[remap[corner]].add(remap[corners[k - 1]])
                neighbours[remap[corners[k - 1]]].add(remap[corner])
        automatic = [weight is None for weight in weights]
        weights = [reference.skin_weights(points[i]) if automatic[i] else dict(weights[i]) for i in range(len(points))]
        for _ in range(3):
            smoothed = []
            for i, own in enumerate(weights):
                if not automatic[i] or not neighbours[i]:
                    smoothed.append(own)
                    continue
                mixed = {name: weight * 0.5 for name, weight in own.items()}
                share = 0.5 / len(neighbours[i])
                for other in neighbours[i]:
                    for name, weight in weights[other].items():
                        mixed[name] = mixed.get(name, 0.0) + weight * share
                smoothed.append(mixed)
            weights = smoothed
        weights = [tidy_weights(weight) for weight in weights]

        name = group + suffix
        old = bpy.data.objects.get(name)
        if old is not None:
            old_mesh = old.data
            bpy.data.objects.remove(old, do_unlink=True)
            bpy.data.meshes.remove(old_mesh)
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata([tuple(co) for co in points], [], [tuple(remap[i] for i in corners) for corners, _uvs, _group in faces])
        uv_layer = mesh.uv_layers.new(name="UVMap")
        loop = 0
        for corners, uvs, _group in faces:
            for uv in uvs:
                uv_layer.data[loop].uv = uv
                loop += 1
        mesh.materials.append(material)
        mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
        mesh.update()
        mesh.validate()
        obj = bpy.data.objects.new(name, mesh)
        collection.objects.link(obj)
        vertex_groups = {}
        for i, weight in enumerate(weights):
            for bone, amount in weight.items():
                if bone not in vertex_groups:
                    vertex_groups[bone] = obj.vertex_groups.new(name=bone)
                vertex_groups[bone].add([i], amount, "REPLACE")
        obj.parent = reference.armature
        modifier = obj.modifiers.new("Armature", "ARMATURE")
        modifier.object = reference.armature
        made.append((name, len(points), sum(len(face[0]) - 2 for face in faces)))
    return made


def build_outfit(details=((1.0, ""), (0.5, "_L1"))):
    reference = Reference()
    outfit = Outfit(reference)
    outfit.ensure_skirt_bones()
    report = []
    for detail, suffix in details:
        builder = Builder(reference, detail)
        outfit.build(builder)
        report.extend(to_objects(builder, suffix))
    return report


def export_outfit(path):
    """Write every C1_* mesh with the armature as one GLB (skinned, +Y up)."""
    armature = bpy.data.objects["Armature"]
    was_hidden = armature.hide_get()
    armature.hide_set(False)
    for obj in bpy.context.scene.objects:
        obj.select_set(False)
    chosen = [obj for obj in bpy.data.objects if obj.name.startswith("C1_") and obj.type == "MESH"]
    for obj in chosen:
        obj.hide_set(False)
        obj.select_set(True)
    armature.select_set(True)
    bpy.context.view_layer.objects.active = armature
    bpy.ops.export_scene.gltf(
        filepath=str(path), export_format="GLB", use_selection=True, export_apply=False, export_skins=True,
        export_normals=True, export_texcoords=True, export_materials="EXPORT", export_image_format="NONE",
        export_cameras=False, export_lights=False, export_animations=False, export_yup=True, export_morph=False,
        export_all_influences=False, export_def_bones=False,
    )
    armature.hide_set(was_hidden)
    return [obj.name for obj in chosen]
