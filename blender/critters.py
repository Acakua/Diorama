"""Island creatures for dao-coi-nuoc.html, built for one draw call per species.

Everything is authored in the page's own frame (x right, y up, z forward) and in the local units of the group the
page already animates, so the pivots below are the page's pivots. Flock species carry a part number and a pivot per
vertex for the vertex-shader rig; single creatures carry two bone weights per vertex and are skinned to the page's
own transform nodes. Colours are sRGB; "glow" is the emissive colour.

Run inside Blender:  runpy.run_path(".../critters.py")["main"](out_dir, preview=True)
"""
import json
import math
import os

import numpy as np


# ----------------------------------------------------------------------------------------------------------------
# small maths
# ----------------------------------------------------------------------------------------------------------------
def hexc(text):
    text = text.lstrip("#")
    return np.array([int(text[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])


def mix(a, b, t):
    t = np.asarray(t, dtype=float)
    if t.ndim == 1:
        t = t[:, None]
    return np.asarray(a) * (1.0 - t) + np.asarray(b) * t


def smooth(edge0, edge1, x):
    t = np.clip((np.asarray(x, dtype=float) - edge0) / (edge1 - edge0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def rot_x(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], dtype=float)


def rot_y(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], dtype=float)


def rot_z(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], dtype=float)


def euler(rx=0.0, ry=0.0, rz=0.0):
    """three.js 'XYZ' order."""
    return rot_x(rx) @ rot_y(ry) @ rot_z(rz)


def _hash(ix, iy, iz, seed):
    n = (ix * 374761393 + iy * 668265263 + iz * 2147483647 + seed * 1274126177) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0


def vnoise(points, freq, seed=0):
    """Value noise in 0..1 for an (n, 3) array."""
    p = np.asarray(points, dtype=float) * freq
    base = np.floor(p).astype(np.int64)
    frac = p - base
    frac = frac * frac * (3.0 - 2.0 * frac)
    total = np.zeros(len(p))
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                weight = (
                    (frac[:, 0] if dx else 1 - frac[:, 0])
                    * (frac[:, 1] if dy else 1 - frac[:, 1])
                    * (frac[:, 2] if dz else 1 - frac[:, 2])
                )
                total += weight * _hash(base[:, 0] + dx, base[:, 1] + dy, base[:, 2] + dz, seed)
    return total


def fbm(points, freq, seed=0, octaves=3):
    total = np.zeros(len(points))
    gain = 0.5
    norm = 0.0
    for octave in range(octaves):
        total += gain * vnoise(points, freq * (2 ** octave), seed + octave * 17)
        norm += gain
        gain *= 0.5
    return total / norm


def seg(count, quality, least=4):
    return max(least, int(round(count * quality)))


# ----------------------------------------------------------------------------------------------------------------
# a part: vertices, triangles and what the page needs per vertex
# ----------------------------------------------------------------------------------------------------------------
class Part:
    def __init__(self, verts, faces):
        self.v = np.asarray(verts, dtype=float).reshape(-1, 3)
        self.f = np.asarray(faces, dtype=np.int64).reshape(-1, 3)
        count = len(self.v)
        self.col = np.ones((count, 3))
        self.glow = np.zeros((count, 3))
        self.part = np.zeros(count, dtype=np.int64)
        self.pivot = np.zeros((count, 3))
        self.bones = np.zeros((count, 2), dtype=np.int64)
        self.weights = np.tile(np.array([1.0, 0.0]), (count, 1))
        self.flat = False
        self.ao = 1.0
        self.ring = np.zeros(count, dtype=np.int64)
        self.shift = np.zeros((count, 3))
        self.tag = ""

    # --- shape
    def move(self, offset):
        self.v = self.v + np.asarray(offset, dtype=float)
        return self

    def scale(self, factor):
        self.v = self.v * np.asarray(factor, dtype=float)
        return self

    def rotate(self, matrix):
        self.v = self.v @ np.asarray(matrix).T
        return self

    def place(self, position=(0, 0, 0), rotation=None, scale=(1, 1, 1)):
        """Scale, then rotate, then move: a three.js Object3D transform."""
        self.scale(scale)
        if rotation is not None:
            self.rotate(rotation)
        return self.move(position)

    def bend(self, function):
        self.v = function(self.v)
        return self

    def mirror(self):
        """A copy mirrored in x."""
        flip = np.array([-1.0, 1.0, 1.0])
        twin = Part(self.v * flip, self.f[:, ::-1])
        for name in ("col", "glow", "part", "pivot", "bones", "weights", "ring", "shift"):
            setattr(twin, name, getattr(self, name).copy())
        twin.pivot = twin.pivot * flip
        twin.shift = twin.shift * flip
        twin.flat = self.flat
        twin.ao = self.ao
        twin.tag = self.tag
        if hasattr(self, "backs"):
            twin.backs = self.backs
        return twin

    def both_sides(self):
        """Add the back faces of a thin surface."""
        count = len(self.v)
        back = Part(np.vstack([self.v, self.v]), np.vstack([self.f, self.f[:, ::-1] + count]))
        for name in ("col", "glow", "part", "pivot", "bones", "weights", "ring", "shift"):
            value = getattr(self, name)
            setattr(back, name, np.concatenate([value, value]))
        back.flat = self.flat
        back.ao = self.ao
        back.tag = self.tag
        back.backs = count
        return back

    def outward(self):
        """Flip the winding if a closed part came out inside out."""
        a, b, c = self.v[self.f[:, 0]], self.v[self.f[:, 1]], self.v[self.f[:, 2]]
        centre = self.v.mean(axis=0)
        volume = np.einsum("ij,ij->i", a - centre, np.cross(b - centre, c - centre)).sum()
        if volume < 0:
            self.f = self.f[:, ::-1]
        return self

    # --- look
    def paint(self, colour):
        value = colour(self.v) if callable(colour) else colour
        self.col = np.broadcast_to(np.asarray(value, dtype=float), self.col.shape).copy()
        return self

    def tint(self, colour, amount):
        amount = amount(self.v) if callable(amount) else amount
        self.col = mix(self.col, np.asarray(colour), np.broadcast_to(np.asarray(amount, dtype=float), (len(self.v),)))
        return self

    def shine(self, colour, amount=1.0):
        amount = amount(self.v) if callable(amount) else amount
        value = colour(self.v) if callable(colour) else colour
        scale = np.broadcast_to(np.asarray(amount, dtype=float), (len(self.v),))[:, None]
        self.glow = np.broadcast_to(np.asarray(value, dtype=float), self.glow.shape) * scale
        return self

    # --- rig
    def rig(self, part, pivot=(0, 0, 0)):
        self.part[:] = part
        self.pivot = np.broadcast_to(np.asarray(pivot, dtype=float), self.pivot.shape).copy()
        return self

    def bone(self, index):
        self.bones[:, 0] = index
        self.bones[:, 1] = index
        self.weights[:] = (1.0, 0.0)
        return self

    def posed(self, offset):
        """The part is drawn here where its bone sits in the modelling pose; at rest the bone is at the origin."""
        self.shift = self.shift + np.asarray(offset, dtype=float)
        return self

    def tagged(self, tag):
        self.tag = tag
        return self

    def blend(self, other, amount):
        """Share the vertices between the bone they have and another one; amount is the other bone's share."""
        amount = amount(self.v) if callable(amount) else amount
        amount = np.clip(np.broadcast_to(np.asarray(amount, dtype=float), (len(self.v),)), 0.0, 1.0)
        self.bones[:, 1] = other
        self.weights = np.stack([1.0 - amount, amount], axis=1)
        return self


def clean(part):
    """Drop triangles with no area (the poles of the grids)."""
    a, b, c = part.v[part.f[:, 0]], part.v[part.f[:, 1]], part.v[part.f[:, 2]]
    area = np.linalg.norm(np.cross(b - a, c - a), axis=1)
    part.f = part.f[area > 1e-12]
    return part


def ellipsoid(centre, radii, around=12, rings=8, rotation=None):
    radii = np.broadcast_to(np.asarray(radii, dtype=float), (3,))
    verts = []
    ring = []
    for j in range(rings + 1):
        phi = math.pi * j / rings - math.pi / 2
        for i in range(around):
            theta = 2 * math.pi * i / around
            verts.append((math.cos(phi) * math.cos(theta), math.sin(phi), math.cos(phi) * math.sin(theta)))
            ring.append(j)
    faces = []
    for j in range(rings):
        for i in range(around):
            a = j * around + i
            b = j * around + (i + 1) % around
            c = (j + 1) * around + (i + 1) % around
            d = (j + 1) * around + i
            faces += [(a, c, b), (a, d, c)]
    part = Part(verts, faces)
    part.ring = np.array(ring)
    part.unit = part.v.copy()
    part.scale(radii)
    if rotation is not None:
        part.rotate(rotation)
    part.move(centre)
    return clean(part).outward()


def lathe(profile, around=10, cap=True):
    """Turn (radius, height) pairs about the y axis."""
    verts = []
    ring = []
    for j, (radius, height) in enumerate(profile):
        for i in range(around):
            theta = 2 * math.pi * i / around
            verts.append((radius * math.cos(theta), height, radius * math.sin(theta)))
            ring.append(j)
    faces = []
    for j in range(len(profile) - 1):
        for i in range(around):
            a = j * around + i
            b = j * around + (i + 1) % around
            c = (j + 1) * around + (i + 1) % around
            d = (j + 1) * around + i
            faces += [(a, c, b), (a, d, c)]
    part = Part(verts, faces)
    part.ring = np.array(ring)
    return clean(part).outward()


def tube(path, radii, around=8, up=(0, 1, 0), caps=(True, True), twist=0.0):
    """Sweep an ellipse along a path. radii is one number, or (side, up) per point."""
    path = np.asarray(path, dtype=float)
    count = len(path)
    radii = np.asarray(radii, dtype=float)
    if radii.ndim == 0:
        radii = np.full((count, 2), float(radii))
    elif radii.ndim == 1:
        radii = np.stack([radii, radii], axis=1)
    tangents = np.gradient(path, axis=0)
    tangents /= np.linalg.norm(tangents, axis=1)[:, None] + 1e-12
    normal = np.asarray(up, dtype=float)
    verts = []
    ring = []
    for k in range(count):
        tangent = tangents[k]
        normal = normal - tangent * np.dot(normal, tangent)
        length = np.linalg.norm(normal)
        if length < 1e-6:
            normal = np.cross(tangent, (1.0, 0.0, 0.0))
            length = np.linalg.norm(normal)
        normal = normal / length
        side = np.cross(normal, tangent)
        for i in range(around):
            theta = 2 * math.pi * i / around + twist * k
            verts.append(path[k] + side * radii[k, 0] * math.cos(theta) + normal * radii[k, 1] * math.sin(theta))
            ring.append(k)
    faces = []
    for k in range(count - 1):
        for i in range(around):
            a = k * around + i
            b = k * around + (i + 1) % around
            c = (k + 1) * around + (i + 1) % around
            d = (k + 1) * around + i
            faces += [(a, b, c), (a, c, d)]
    for end, flag in ((0, caps[0]), (count - 1, caps[1])):
        if not flag:
            continue
        centre = len(verts)
        verts.append(path[end])
        ring.append(end)
        for i in range(around):
            a = end * around + i
            b = end * around + (i + 1) % around
            faces.append((centre, b, a) if end == 0 else (centre, a, b))
    part = Part(verts, faces)
    part.ring = np.array(ring)
    return clean(part).outward()


def cone(base, tip, radius, around=6, cap=False):
    base = np.asarray(base, dtype=float)
    tip = np.asarray(tip, dtype=float)
    return tube([base, tip], [radius, radius * 0.02], around, up=_any_up(tip - base), caps=(cap, True))


def _any_up(direction):
    direction = np.asarray(direction, dtype=float)
    return (1.0, 0.0, 0.0) if abs(direction[1]) > 0.9 * np.linalg.norm(direction) else (0.0, 1.0, 0.0)


def sheet(rows):
    """A surface through rows of points (every row the same length)."""
    rows = [np.asarray(row, dtype=float) for row in rows]
    width = len(rows[0])
    verts = np.vstack(rows)
    faces = []
    for j in range(len(rows) - 1):
        for i in range(width - 1):
            a = j * width + i
            b = a + 1
            c = a + width + 1
            d = a + width
            faces += [(a, b, c), (a, c, d)]
    part = Part(verts, faces)
    part.ring = np.repeat(np.arange(len(rows)), width)
    return clean(part)


def fan(points):
    """A flat piece: a triangle fan about the first point."""
    points = np.asarray(points, dtype=float)
    faces = [(0, i, i + 1) for i in range(1, len(points) - 1)]
    return Part(points, faces)


def leaf(length, width, steps=4, fold=0.25, droop=0.0, tip=0.55):
    """A leaf along +z from the origin, lying in the xz plane, creased along the midrib."""
    rows = []
    for s in range(steps + 1):
        t = s / steps
        half = width * math.sin(math.pi * (t ** tip)) ** 0.8 * (1.0 if 0 < s < steps else 0.0)
        y = -droop * length * t * t
        rows.append([(-half, y + fold * half, length * t), (0.0, y, length * t), (half, y + fold * half, length * t)])
    return sheet(rows)


def join(parts):
    parts = [part for part in parts if part is not None and len(part.f)]
    return parts


def facing(direction):
    """A rotation that turns +y to the direction."""
    y = np.asarray(direction, dtype=float)
    y = y / np.linalg.norm(y)
    helper = np.array([0.0, 0.0, 1.0]) if abs(y[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    x = np.cross(helper, y)
    x /= np.linalg.norm(x)
    return np.stack([x, y, np.cross(x, y)], axis=1)


def dome(root, direction, radius, height, around=8, sunk=0.25, wobble=None):
    """A soft mound on a surface: it leaves the surface at a shallow angle (its skirt is sunk below it), swells and
    rounds over; wobble = (amount, phase) pulls the outline off a regular polygon. part.height runs 0 at the skirt to 1 on the crown."""
    profile = [(radius, -height * sunk), (radius * 0.8, height * 0.3), (radius * 0.46, height * 0.8), (0.0, height)]
    part = lathe(profile, around)
    part.height = np.clip(part.v[:, 1] / height, 0.0, 1.0)
    if wobble:
        angle = np.arctan2(part.v[:, 2], part.v[:, 0])
        swell = 1.0 + wobble[0] * (0.6 * np.sin(angle * 2 + wobble[1]) + 0.4 * np.sin(angle * 3 + wobble[1] * 2.3))
        part.v[:, 0] *= swell
        part.v[:, 2] *= swell
    part.rotate(facing(direction))
    part.move(np.asarray(root, dtype=float))
    return part


def fleck(centre, radii, direction, width, length, top, tip, lift=0.0014, lean=0.0):
    """A feather mark lying on an ellipsoid at the point its unit direction reaches: a rounded top and a point hanging
    down, bent to the surface, paler above and darker at the point. Six triangles, one side."""
    centre, radii = np.asarray(centre, dtype=float), np.asarray(radii, dtype=float)
    direction = np.asarray(direction, dtype=float)
    direction = direction / np.linalg.norm(direction)
    spot = centre + direction * radii
    normal = direction / radii
    normal /= np.linalg.norm(normal)
    down = np.array([0.0, -1.0, 0.0]) - normal * -normal[1]
    down /= np.linalg.norm(down) + 1e-12
    side = np.cross(normal, down)
    if lean:
        down, side = down * math.cos(lean) + side * math.sin(lean), side * math.cos(lean) - down * math.sin(lean)
    outline = [(0.0, 0.12), (-1.0, 0.0), (-0.72, -0.62), (0.0, -0.9), (0.72, -0.62), (1.0, 0.0), (0.0, 1.0)]  # the middle, then round the top to the point
    points, shade = [], []
    for k, (across, along) in enumerate(outline):
        flat = spot + side * across * width + down * along * (length if along > 0 else width)
        unit = (flat - centre) / radii
        unit /= np.linalg.norm(unit)
        out = unit / radii
        out /= np.linalg.norm(out)
        points.append(centre + unit * radii + out * (lift * (1.6 if k == 0 else 1.0)))
        shade.append(max(0.0, along))
    part = fan(points + [points[1]])
    if np.dot(np.cross(part.v[1] - part.v[0], part.v[2] - part.v[0]), normal) < 0:
        part.f = part.f[:, ::-1]
    part.paint(mix(np.asarray(top, dtype=float), np.asarray(tip, dtype=float), np.array(shade + [shade[1]])))
    part.ao = 0.0
    return part


# ----------------------------------------------------------------------------------------------------------------
# normals, occlusion, packing
# ----------------------------------------------------------------------------------------------------------------
def part_normals(part):
    a, b, c = part.v[part.f[:, 0]], part.v[part.f[:, 1]], part.v[part.f[:, 2]]
    face = np.cross(b - a, c - a)
    if part.flat:
        return None, face / (np.linalg.norm(face, axis=1)[:, None] + 1e-20)
    backs = getattr(part, "backs", None)
    keys = np.round(part.v / 1e-5).astype(np.int64)
    if backs:
        side = (np.arange(len(part.v)) >= backs).astype(np.int64)[:, None]
        keys = np.hstack([keys, side])
    _, inverse = np.unique(keys, axis=0, return_inverse=True)
    inverse = inverse.reshape(-1)
    total = np.zeros((inverse.max() + 1, 3))
    for corner in range(3):
        np.add.at(total, inverse[part.f[:, corner]], face)
    normals = total[inverse]
    normals /= np.linalg.norm(normals, axis=1)[:, None] + 1e-20
    return normals, None


def assemble(parts):
    """One vertex set for a creature: flat parts get a vertex per corner."""
    names = ("col", "glow", "part", "pivot", "bones", "weights", "shift")
    out = {name: [] for name in ("v", "n", "ao") + names}
    faces = []
    tags = []
    base = 0
    face_base = 0
    ordered = sorted(join(parts), key=lambda part: part.tag != "")
    for part in ordered:
        normals, face_normals = part_normals(part)
        if part.flat:
            index = part.f.reshape(-1)
            count = len(index)
            out["v"].append(part.v[index])
            out["n"].append(np.repeat(face_normals, 3, axis=0))
            for name in names:
                out[name].append(getattr(part, name)[index])
            faces.append(np.arange(count).reshape(-1, 3) + base)
        else:
            count = len(part.v)
            out["v"].append(part.v)
            out["n"].append(normals)
            for name in names:
                out[name].append(getattr(part, name))
            faces.append(part.f + base)
        if part.tag:
            if tags and tags[-1][0] == part.tag:
                tags[-1][2] += len(part.f) * 3
            else:
                tags.append([part.tag, face_base * 3, len(part.f) * 3])
        out["ao"].append(np.full(count, part.ao))
        base += count
        face_base += len(part.f)
    data = {name: np.concatenate(value) for name, value in out.items()}
    data["f"] = np.concatenate(faces)
    data["tags"] = tags
    data["plain"] = int(tags[0][1]) if tags else int(len(data["f"]) * 3)
    return data


def occlude(data, reach, strength=0.6, rays=20, seed=3):
    """Darken the creases: cosine-weighted rays from every vertex against the whole creature at rest."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree

    tree = BVHTree.FromPolygons([tuple(p) for p in data["v"]], [tuple(int(i) for i in f) for f in data["f"]])
    rng = np.random.default_rng(seed)
    u1 = rng.random(rays)
    u2 = rng.random(rays)
    radius = np.sqrt(u1)
    local = np.stack([radius * np.cos(2 * math.pi * u2), radius * np.sin(2 * math.pi * u2), np.sqrt(1 - u1)], axis=1)
    shade = np.ones(len(data["v"]))
    for index in range(len(data["v"])):
        normal = data["n"][index]
        helper = np.array([1.0, 0.0, 0.0]) if abs(normal[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
        tangent = np.cross(normal, helper)
        tangent /= np.linalg.norm(tangent) + 1e-20
        bitangent = np.cross(normal, tangent)
        origin = Vector(data["v"][index] + normal * reach * 0.02)
        hits = 0.0
        for ray in local:
            direction = tangent * ray[0] + bitangent * ray[1] + normal * ray[2]
            hit = tree.ray_cast(origin, Vector(direction), reach)
            if hit[0] is not None:
                hits += 1.0 - hit[3] / reach
        shade[index] = 1.0 - strength * data["ao"][index] * hits / rays
    data["col"] = data["col"] * shade[:, None]
    return data


def encode_srgb(values):
    return np.clip(np.round(np.clip(values, 0.0, 1.0) * 255.0), 0, 255).astype(np.uint8)


# ----------------------------------------------------------------------------------------------------------------
# flock species (one instanced draw each; the vertex shader moves the numbered parts about their pivots)
# ----------------------------------------------------------------------------------------------------------------
FLAME_PROFILE = [(0.0, 0.0), (0.022, 0.012), (0.028, 0.04), (0.02, 0.08), (0.008, 0.12), (0.0, 0.145)]


def flame(position, rotation, scale, part, around, hot=(1.0, 1.0, 1.0)):
    """A tongue of flame: black to the light, all of its colour is glow (pale yellow root, orange, red tip)."""
    piece = lathe(FLAME_PROFILE, around)
    height = piece.v[:, 1] / 0.145
    colour = mix(mix(hexc("#fff0a0"), hexc("#ff7a1a"), np.clip(height * 1.6, 0, 1)), hexc("#c8280a"), np.clip(height * 1.6 - 0.6, 0, 1))
    piece.paint((0.0, 0.0, 0.0))
    piece.glow = colour * np.asarray(hot)
    piece.ao = 0.0
    piece.place(position, rotation, scale)
    return piece.rig(part, position)


def hen(q):
    """Ember hen. Parts: 0 body, 1 head and neck, 2 tail flames, 3 comb flames, 4 left leg, 5 right leg."""
    soot = hexc("#3a2620")
    breast = hexc("#7a4630")
    neck_pivot = (0.0, 0.17, 0.1)
    parts = []

    body = ellipsoid((0, 0.152, -0.004), (0.106, 0.1, 0.14), seg(14, q, 8), seg(10, q, 6))

    def plump(v):
        v = v.copy()
        low = smooth(0.17, 0.08, v[:, 1])
        v[:, 0] *= 1.0 + 0.06 * low
        v[:, 1] += 0.022 * smooth(-0.02, -0.13, v[:, 2]) * smooth(0.12, 0.2, v[:, 1])
        v[:, 2] += 0.012 * smooth(0.02, 0.12, v[:, 2]) * low
        return v

    body.bend(plump)

    def body_colour(v):
        front = smooth(-0.01, 0.09, v[:, 2]) * smooth(0.22, 0.13, v[:, 1])
        speck = fbm(v, 70.0, 5)
        colour = mix(soot * (0.86 + 0.3 * speck[:, None]), breast * (0.85 + 0.35 * speck[:, None]), front)
        ember = smooth(-0.07, -0.135, v[:, 2]) * smooth(0.12, 0.2, v[:, 1])
        return mix(colour, hexc("#8a3418"), ember * 0.7)

    body.paint(body_colour)
    body.shine(hexc("#ff5a14"), lambda v: 0.22 * smooth(-0.08, -0.14, v[:, 2]) * smooth(0.12, 0.2, v[:, 1]))
    parts.append(body)

    for side in (-1, 1):
        wing = ellipsoid((side * 0.09, 0.166, -0.014), (0.03, 0.066, 0.108), seg(9, q, 6), seg(6, q, 4), euler(0, 0, side * 0.18))
        wing.bend(lambda v: v + np.stack([np.zeros(len(v)), -0.018 * smooth(0.0, -0.11, v[:, 2]), np.zeros(len(v))], axis=1))
        wing.paint(lambda v: soot[None, :] * (0.62 + 0.25 * fbm(v, 90.0, 9)[:, None]))
        parts.append(wing)
        for k, (back, drop, size) in enumerate(((-0.085, 0.0, 1.0), (-0.07, -0.03, 0.85), (-0.045, -0.05, 0.7))):
            if q < 0.7 and k:
                continue
            tip = ellipsoid((side * 0.108, 0.158 + drop, back), (0.012, 0.03 * size, 0.05 * size), seg(7, q, 5), seg(5, q, 3), euler(-0.5, 0, side * 0.2))
            tip.paint(soot * 0.52).tint(hexc("#a04a20"), lambda v: 0.5 * smooth(back + 0.0, back - 0.05, v[:, 2]))
            parts.append(tip)
        thigh = ellipsoid((side * 0.045, 0.085, 0.004), (0.04, 0.042, 0.046), seg(8, q, 6), seg(6, q, 4))
        thigh.paint(soot * 0.8)
        parts.append(thigh)

    # the tail: a fan of flames, then two low ones at the sides
    tail = []
    for k in range(7):
        f = (k - 3) / 3.0
        length = 1.18 - 0.3 * abs(f)
        tail.append(((f * 0.05, 0.19 - 0.008 * abs(f), -0.118), euler(-0.6 - abs(f) * 0.28, 0, f * 0.72), (1.0, length, 1.0)))
    for side in (-1, 1):
        tail.append(((side * 0.092, 0.15, -0.09), euler(-1.3, 0, side * 0.3), (0.6, 0.7, 0.6)))
    for k, (position, rotation, scale) in enumerate(tail):
        if q < 0.7 and k in (1, 5):
            continue
        parts.append(flame(position, rotation, scale, 2, seg(6, q, 5)))

    # neck and head turn about the neck pivot
    head_centre = np.array([0.0, 0.252, 0.132])
    neck = tube([(0, 0.185, 0.07), (0, 0.215, 0.105), tuple(head_centre)], [(0.05, 0.05), (0.043, 0.043), (0.04, 0.04)], seg(9, q, 6), caps=(False, False))
    neck.paint(lambda v: soot[None, :] * (0.85 + 0.25 * fbm(v, 80.0, 3)[:, None]))
    head = ellipsoid(head_centre, (0.054, 0.056, 0.057), seg(11, q, 8), seg(8, q, 6))
    head.paint(lambda v: mix(soot * 0.95, breast, smooth(0.25, 0.215, v[:, 1]) * smooth(0.12, 0.17, v[:, 2]) * 0.8))
    beak = cone(head_centre + (0, -0.004, 0.045), head_centre + (0, -0.016, 0.092), 0.016, seg(6, q, 5))
    beak.paint(lambda v: mix(hexc("#e0a838"), hexc("#a8641c"), smooth(0.18, 0.225, v[:, 2])))
    wattle = ellipsoid(head_centre + (0, -0.034, 0.047), (0.011, 0.018, 0.011), 6, 4)
    wattle.paint((0, 0, 0)).shine(hexc("#ff4a1e"), 0.9)
    wattle.ao = 0.0
    for piece in (neck, head, beak, wattle):
        parts.append(piece.rig(1, neck_pivot))
    for side in (-1, 1):
        eye = ellipsoid(head_centre + (side * 0.037, 0.012, 0.03), (0.0125, 0.0135, 0.0125), 7, 4)
        eye.paint(hexc("#ffcf4a")).shine(hexc("#ff9a20"), 0.6)
        eye.ao = 0.0
        pupil = ellipsoid(head_centre + (side * 0.045, 0.013, 0.035), (0.006, 0.0068, 0.006), 6, 4)
        pupil.paint((0.03, 0.03, 0.03))
        pupil.ao = 0.0
        parts += [eye.rig(1, neck_pivot), pupil.rig(1, neck_pivot)]
    for k in range(3):
        base = (0.0, 0.3, 0.107 + k * 0.022)
        comb = flame(base, euler(-0.25 + k * 0.25, 0, 0), (0.55, 0.62 + 0.1 * (k == 1), 0.55), 3, seg(6, q, 5), hot=(1.0, 0.5, 0.4))
        parts.append(comb)

    # legs swing from the hip
    amber = hexc("#c88a2a")
    for side, number in ((-1, 4), (1, 5)):
        hip = (side * 0.036, 0.09, 0.0)
        shank = tube([hip, (side * 0.036, 0.008, 0.002)], [0.0095, 0.0075], seg(6, q, 5), up=(0, 0, 1), caps=(False, True))
        shank.paint(amber)
        parts.append(shank.rig(number, hip))
        for angle, length in ((-0.5, 0.042), (0.0, 0.048), (0.5, 0.042), (math.pi, 0.022)):
            toe = cone((side * 0.036, 0.007, 0.002), (side * 0.036 + math.sin(angle) * length, 0.002, 0.002 + math.cos(angle) * length), 0.0065, 4)
            toe.paint(amber * 0.9)
            parts.append(toe.rig(number, hip))
    return parts


def koi(q):
    """Spirit koi. The page paints each fish's coat per pixel from the position on the fish, so the colour channels
    (two patch masks and black markings) are only a record of the layout. Glow: r = how much it shines, g = shading, b = fin.
    Parts: 0 body, 1 fins, 2 eyes."""
    parts = []
    stations = [(0.12, 0.004), (0.112, 0.019), (0.095, 0.031), (0.07, 0.039), (0.035, 0.043), (0.0, 0.041), (-0.04, 0.035), (-0.075, 0.026), (-0.1, 0.017), (-0.118, 0.011)]
    if q < 0.7:
        stations = stations[::2] + [stations[-1]]
    path = [(0.0, -0.004 * smooth(0.1, -0.02, z), z) for z, _ in stations]
    radii = [(0.74 * r, r) for _, r in stations]
    body = tube(path, radii, seg(12, q, 7), caps=(True, True))

    def masks(v):
        patch_a = smooth(0.43, 0.5, fbm(v * (1, 0.6, 1), 15.0, 21, 2)) * smooth(-0.014, 0.002, v[:, 1])
        patch_b = smooth(0.47, 0.54, fbm(v * (1, 0.6, 1) + 3.1, 11.0, 37, 2)) * smooth(-0.018, -0.002, v[:, 1])
        black = smooth(0.57, 0.63, fbm(v + 7.7, 26.0, 53, 2)) * smooth(-0.004, 0.01, v[:, 1])
        return np.stack([patch_a, patch_b, black], axis=1)

    def shading(v):
        back = 0.86 + 0.14 * smooth(-0.036, 0.012, v[:, 1])
        scales = 0.93 + 0.07 * np.sin(v[:, 2] * 260.0) * np.sin(np.arctan2(v[:, 1], v[:, 0]) * 9.0)
        return back * scales

    body.paint(masks)
    body.glow = np.stack([np.full(len(body.v), 0.55), shading(body.v), np.zeros(len(body.v))], axis=1)
    parts.append(body.rig(0))

    def fin(piece, shine=1.0, pivot=(0, 0, 0)):
        piece = piece.both_sides()
        piece.paint((0.0, 0.0, 0.0))
        piece.glow = np.tile(np.array([shine, 1.0, 1.0]), (len(piece.v), 1))
        piece.ao = 0.35
        return piece.rig(1, pivot)

    upright = rot_z(math.pi / 2)
    # a long veil of a tail: two lobes and a short one between
    for pitch, length, width in ((0.5, 0.118, 0.03), (-0.5, 0.118, 0.03), (0.0, 0.07, 0.016)):
        if q < 0.7 and pitch == 0.0:
            continue
        lobe = leaf(length, width, seg(6, q, 3), fold=0.0, tip=0.75)
        lobe.place((0.0, 0.0, -0.108), rot_x(pitch) @ rot_y(math.pi) @ upright)
        parts.append(fin(lobe, 1.2))
    dorsal = leaf(0.1, 0.024, seg(5, q, 3), fold=0.0, tip=0.45)
    dorsal.v[:, 0] = np.maximum(dorsal.v[:, 0], 0.0)
    dorsal.place((0.0, 0.03, 0.045), rot_x(0.16) @ rot_y(math.pi) @ upright)
    parts.append(fin(dorsal, 0.9))
    for side in (-1, 1):
        for root, length, width, yaw, pitch in (((0.026, -0.014, 0.064), 0.062, 0.02, 2.2, 0.45), ((0.019, -0.03, -0.012), 0.036, 0.012, 2.5, 0.6)):
            piece = leaf(length, width, seg(4, q, 2), fold=0.1, tip=0.6)
            piece.place((side * root[0], root[1], root[2]), rot_y(side * yaw) @ rot_x(pitch))
            parts.append(fin(piece, 1.0, (side * root[0], root[1], root[2])))
    anal = leaf(0.04, 0.012, 2, fold=0.0, tip=0.6)
    anal.place((0.0, -0.022, -0.07), rot_x(-0.7) @ rot_y(math.pi) @ upright)
    parts.append(fin(anal, 0.9))
    for side in (-1, 1):
        eye = ellipsoid((side * 0.0205, 0.008, 0.094), (0.0055, 0.0065, 0.0065), 6, 4)
        eye.paint((0.0, 0.0, 0.0))
        eye.glow = np.tile(np.array([0.0, 1.0, 0.0]), (len(eye.v), 1))
        eye.ao = 0.0
        parts.append(eye.rig(2))
    return parts


def crane(q):
    """Paper crane, folded flat-faced. Parts: 0 body, 1 left wing (x < 0), 2 right wing; hinge at (0, .03, 0)."""
    paper = np.array([1.0, 1.0, 1.0])
    hinge = (0.0, 0.03, 0.0)
    parts = []

    def facet(points, shade, part=0):
        piece = fan(points)
        piece.flat = True
        piece.ao = 0.0
        piece.paint(paper * shade)
        return piece.rig(part, hinge)

    front, back, top, keel = (0, 0.0, 0.078), (0, 0.0, -0.078), (0, 0.04, 0.0), (0, -0.032, 0.0)
    for side in (-1, 1):
        flank = (side * 0.034, 0.004, 0.0)
        order = (lambda pts: pts) if side > 0 else (lambda pts: pts[::-1])
        parts.append(facet(order([front, top, flank]), 0.97))
        parts.append(facet(order([top, back, flank]), 0.9))
        parts.append(facet(order([front, flank, keel]), 0.8))
        parts.append(facet(order([flank, back, keel]), 0.74))
        # neck and head: a creased strip that folds down into the beak
        parts.append(facet(order([(0, -0.002, 0.046), (0, 0.128, 0.142), (side * 0.012, 0.024, 0.058)]), 0.99 if side > 0 else 0.84))
        parts.append(facet(order([(0, 0.128, 0.142), (0, 0.094, 0.19), (side * 0.008, 0.118, 0.15)]), 0.92 if side > 0 else 0.78))
        # tail
        parts.append(facet(order([(0, 0.122, -0.162), (0, -0.002, -0.046), (side * 0.012, 0.024, -0.058)]), 0.95 if side > 0 else 0.8))
        # the wing, creased from the root to the tip
        number = 2 if side > 0 else 1
        root_front, root_back = (side * 0.012, 0.03, 0.064), (side * 0.012, 0.03, -0.068)
        lead, tip, trail = (side * 0.15, 0.048, 0.092), (side * 0.33, 0.052, -0.04), (side * 0.14, 0.032, -0.088)
        ridge = (side * 0.155, 0.062, 0.004)
        parts.append(facet(order([root_front, ridge, lead]), 1.0, number))
        parts.append(facet(order([lead, ridge, tip]), 0.96, number))
        parts.append(facet(order([root_front, root_back, ridge]), 0.86, number))
        parts.append(facet(order([root_back, trail, ridge]), 0.82, number))
        parts.append(facet(order([trail, tip, ridge]), 0.88, number))
    return parts


def torus(major, minor, around=14, tube_sides=6, arc=2 * math.pi):
    """In the xy plane about z, like three.js TorusGeometry."""
    closed = arc >= 2 * math.pi - 1e-6
    steps = around if closed else around + 1
    path = [(major * math.cos(arc * i / around), major * math.sin(arc * i / around), 0.0) for i in range(steps)]
    verts = []
    for centre in path:
        centre = np.array(centre)
        outward = centre / (np.linalg.norm(centre) + 1e-12)
        for k in range(tube_sides):
            angle = 2 * math.pi * k / tube_sides
            verts.append(centre + outward * minor * math.cos(angle) + np.array([0.0, 0.0, 1.0]) * minor * math.sin(angle))
    faces = []
    spans = around if closed else around
    for i in range(spans):
        j = (i + 1) % steps
        for k in range(tube_sides):
            a = i * tube_sides + k
            b = i * tube_sides + (k + 1) % tube_sides
            c = j * tube_sides + (k + 1) % tube_sides
            d = j * tube_sides + k
            faces += [(a, b, c), (a, c, d)]
    return clean(Part(verts, faces)).outward()


def sparrow(q):
    """Wind sparrow. Parts: 0 body, 1 head (turns about its pivot), 2 left wing, 3 right wing (flap about z)."""
    brown, cream, dark = hexc("#8a6040"), hexc("#ead9b8"), hexc("#2a2018")
    parts = []
    body = ellipsoid((0, 0.04, -0.002), (0.037, 0.035, 0.052), seg(12, q, 7), seg(9, q, 5))

    def body_colour(v):
        under = smooth(0.048, 0.03, v[:, 1]) * smooth(-0.03, 0.01, v[:, 2])
        streak = 0.82 + 0.3 * smooth(0.45, 0.6, vnoise(v * (3.0, 1.0, 0.5), 150.0, 4))
        return mix(brown[None, :] * streak[:, None], cream, under)

    body.paint(body_colour)
    parts.append(body)
    for k in range(3):
        spread = (k - 1) * 0.32
        feather = leaf(0.058, 0.011, seg(3, q, 2), fold=0.12).both_sides()
        feather.place((0.0, 0.05, -0.04), euler(0, math.pi + spread, 0) @ rot_x(-0.32))
        feather.paint(lambda v: mix(dark, hexc("#cfe6ee"), smooth(-0.075, -0.097, v[:, 2])))
        feather.ao = 0.4
        parts.append(feather)
    for side in (-1, 1):
        foot = tube([(side * 0.012, 0.014, 0.004), (side * 0.013, 0.0, 0.01)], [0.0032, 0.0028], 4, caps=(False, True))
        foot.paint(hexc("#b8863a"))
        parts.append(foot)

    head_pivot = (0.0, 0.075, 0.03)
    head = ellipsoid(head_pivot, (0.0255, 0.0245, 0.026), seg(11, q, 7), seg(8, q, 5))

    def head_colour(v):
        cap = smooth(0.078, 0.088, v[:, 1])
        cheek = smooth(0.012, 0.02, np.abs(v[:, 0])) * smooth(0.083, 0.072, v[:, 1]) * smooth(0.02, 0.04, v[:, 2])
        bib = smooth(0.066, 0.058, v[:, 1]) * smooth(0.04, 0.05, v[:, 2])
        colour = mix(brown * 1.02, hexc("#6e4226"), cap)
        colour = mix(colour, cream, cheek * 0.9)
        return mix(colour, dark, bib)

    head.paint(head_colour)
    beak = cone((0, 0.072, 0.052), (0, 0.068, 0.074), 0.0075, 5)
    beak.paint(hexc("#d8a040"))
    pieces = [head, beak]
    for side in (-1, 1):
        eye = ellipsoid((side * 0.0175, 0.08, 0.044), (0.0046, 0.0052, 0.0046), 6, 4)
        eye.paint((0.02, 0.02, 0.02))
        eye.ao = 0.0
        pieces.append(eye)
    for piece in pieces:
        parts.append(piece.rig(1, head_pivot))

    for side, number in ((-1, 2), (1, 3)):
        hinge = (side * 0.03, 0.05, 0.0)
        wing = ellipsoid((side * 0.043, 0.05, -0.008), (0.021, 0.0075, 0.043), seg(9, q, 6), seg(6, q, 4))
        wing.paint(lambda v: mix(mix(brown * 0.62, dark, smooth(0.0, -0.045, v[:, 2])), hexc("#e6eef0"), 0.75 * smooth(0.006, 0.0, np.abs(v[:, 2] + 0.012))))
        parts.append(wing.rig(number, hinge))
        tip = leaf(0.05, 0.012, 2, fold=0.1).both_sides()
        tip.place((side * 0.05, 0.05, -0.03), euler(0, math.pi + side * 0.12, 0))
        tip.paint(dark)
        tip.ao = 0.3
        parts.append(tip.rig(number, hinge))
    return parts


def mossling(q):
    """Moss spirit. Parts: 0 body (squashes and stretches), 1 eyes (blink about their centres), 2 the sprout,
    3 the mushroom cap (each fellow wears one of the two), 4 feet (stay on the ground)."""
    deep, mid, light = hexc("#3f6a2c"), hexc("#5d8a3c"), hexc("#9cc566")
    parts = []
    body = ellipsoid((0, 0.075, 0), (0.085, 0.08, 0.08), seg(18, q, 10), seg(13, q, 7))
    unit = body.unit
    lumps = fbm(unit, 2.6, 15, 3)

    def lumpy(v):
        v = (v - (0, 0.075, 0)) * (1.0 + (lumps[:, None] - 0.5) * 0.24)
        low = v[:, 1] < -0.04
        v[low, 1] = -0.04 - (v[low, 1] + 0.04) * 0.3
        return v + (0, 0.075, 0)

    body.bend(lumpy)

    def moss(v):
        tone = fbm(v, 55.0, 8, 3)
        height = smooth(0.02, 0.15, v[:, 1])
        calm = smooth(-0.045, 0.06, v[:, 2])                 # the front of the body, round the face: short even velvet, no flecks; it gives way to the flecked moss over the whole flank, not at a line beside the cheeks
        colour = mix(deep, mid, smooth(0.3, 0.6, tone))
        colour = mix(colour, mix(deep, mid, 0.62), 0.8 * calm)
        colour = mix(colour, light, 0.45 * smooth(0.55, 0.8, tone) * (0.35 + 0.65 * height) * (1.0 - calm))  # and the pale flecks elsewhere are fewer by half
        return colour * (0.78 + 0.3 * height[:, None])

    body.paint(moss)
    parts.append(body)
    rng = np.random.default_rng(11)
    # cushions of moss: low domes that follow the body and are sunk into it, a few large and many small, each round in outline,
    # dark where it meets the body and pale on its crown, so that the fellow reads as one soft tussock and not as a ball with blocks on it
    # They are gathered: each of five clumps has one big cushion at its heart and smaller ones crowding it, on the crown, the back and
    # the flanks, and between the clumps the body's own moss shows. Only the hearts are pale.
    hearts = [np.array(d) / np.linalg.norm(d) for d in ((-0.5, 0.62, -0.6), (0.62, 0.42, -0.66), (0.12, 0.97, -0.2), (-0.93, 0.2, -0.3), (0.9, 0.3, -0.05))]
    reach = (0.5, 0.44, 0.4, 0.3, 0.28)
    want = seg(22, q, 12)
    placed = []
    for attempt in range(1200):
        if len(placed) == want:
            break
        clump = attempt % len(hearts)
        if len(placed) < len(hearts):       # the hearts first
            clump = len(placed)
            direction, radius = hearts[clump], 0.03 - 0.0035 * clump
        else:
            direction = hearts[clump] + rng.normal(0.0, reach[clump] * 0.62, 3)
            direction /= np.linalg.norm(direction)
            away = float(np.linalg.norm(direction - hearts[clump]))
            radius = max(0.0105, 0.021 - 0.014 * away + 0.004 * rng.uniform(-1.0, 1.0))
        if direction[1] < -0.12:
            continue
        if direction[2] > 0.16 and -0.45 < direction[1] < 0.84 and abs(direction[0]) < 0.84 + radius * 6:
            continue  # the face stays clear, chin and cheeks and all
        if any(np.linalg.norm(direction - other) * 0.08 < 0.62 * (radius + size) for other, size in placed):
            continue
        placed.append((direction, radius))
        root = np.array([0.0, 0.075, 0.0]) + direction * np.array([0.085, 0.08, 0.08]) * (1.0 + (float(fbm(direction[None, :], 2.6, 15, 3)[0]) - 0.5) * 0.24)
        if root[1] < 0.035:
            root[1] = 0.035
        out = direction / np.array([0.085, 0.08, 0.08])
        tuft = dome(root, out, radius * 1.12, radius * rng.uniform(0.5, 0.68), 9 if q > 0.7 else 7, wobble=(0.16, rng.uniform(0, 6.28)))
        # the pale crowns are for the top of the fellow: a cushion on the flank beside a cheek keeps to the body's greens, so the light does not jump at the edge of the face
        beside_cheek = float(smooth(0.45, 0.85, abs(direction[0])) * smooth(-0.5, 0.05, direction[2]) * smooth(0.75, 0.35, direction[1]))
        crown = mix(mid, light, (0.78 if len(placed) <= len(hearts) else rng.uniform(0.08, 0.4)) * (1.0 - 0.6 * beside_cheek)) * (0.9 + 0.18 * max(0.0, direction[1]))
        height = tuft.height
        tuft.paint(lambda v: mix(moss(v), crown, smooth(0.12, 0.9, height)))   # the skirt takes the colour of the moss it grows out of
        tuft.ao = 0.2
        parts.append(tuft)
    for side in (-1, 1):
        centre = (side * 0.03, 0.095, 0.071)
        eye = ellipsoid(centre, (0.0135, 0.0165, 0.0105), seg(8, q, 6), seg(6, q, 4))
        eye.paint((0.03, 0.025, 0.02))
        eye.ao = 0.0
        glint = ellipsoid((side * 0.03 + 0.0045, 0.1005, 0.0805), (0.0042, 0.0042, 0.003), 5, 3)
        glint.paint((1.0, 1.0, 1.0)).shine((1.0, 1.0, 1.0), 0.5)
        glint.ao = 0.0
        parts += [eye.rig(1, centre), glint.rig(1, centre)]
        cheek = ellipsoid((side * 0.052, 0.076, 0.063), (0.012, 0.008, 0.006), 6, 3)
        cheek.paint(hexc("#e89a8a"))
        cheek.ao = 0.0
        parts.append(cheek)
        foot = ellipsoid((side * 0.036, 0.012, 0.012), (0.026, 0.016, 0.032), seg(8, q, 6), seg(5, q, 3))
        foot.paint(hexc("#3a4a22"))
        parts.append(foot.rig(4))
    # the sprout
    stem = tube([(0, 0.148, 0), (0.002, 0.18, 0), (0, 0.208, 0)], [0.0055, 0.0045, 0.004], 5, up=(0, 0, 1), caps=(False, True))
    stem.paint(hexc("#5d7a32"))
    parts.append(stem.rig(2))
    for side in (-1, 1):
        blade = leaf(0.062, 0.021, seg(4, q, 3), fold=0.22, droop=0.25).both_sides()
        blade.place((0, 0.206, 0), euler(0, side * math.pi / 2, 0) @ rot_x(-0.42))
        blade.paint(lambda v: mix(hexc("#6aa83e"), hexc("#a8d86a"), smooth(0.0, 0.06, np.abs(v[:, 0]))))
        blade.shine(hexc("#6aff8a"), 0.9)
        blade.ao = 0.2
        parts.append(blade.rig(2))
    # the mushroom
    stalk = tube([(0, 0.145, 0), (0, 0.2, 0)], [0.011, 0.009], seg(7, q, 5), up=(0, 0, 1), caps=(False, False))
    stalk.paint(hexc("#efe6d6"))
    parts.append(stalk.rig(3))
    cap = lathe([(0.0, 0.232), (0.022, 0.229), (0.04, 0.216), (0.05, 0.2), (0.046, 0.192), (0.02, 0.196), (0.0, 0.197)], seg(12, q, 7))
    cap.paint(lambda v: mix(hexc("#c0392b"), hexc("#efe2cc"), smooth(0.199, 0.194, v[:, 1]) * smooth(0.048, 0.04, np.hypot(v[:, 0], v[:, 2]))))
    cap.shine(hexc("#ff6a4a"), lambda v: 0.8 * smooth(0.196, 0.205, v[:, 1]))
    parts.append(cap.rig(3))
    for k in range(5 if q > 0.7 else 3):
        angle = k * 1.257 + 0.4
        reach = 0.03 if k else 0.0
        height = 0.2315 if not k else 0.2235
        dot = ellipsoid((math.cos(angle) * reach, height, math.sin(angle) * reach), (0.0085, 0.004, 0.0085), 6, 3)
        dot.paint(hexc("#fff4e0"))
        dot.ao = 0.0
        parts.append(dot.rig(3))
    return parts


def mandrake(q):
    """A grumpy root. Parts: 0 body and leaves (waddle about the origin), 1 left leg, 2 right leg (swing from the hip)."""
    skin = hexc("#d8b48a")
    parts = []
    profile = [(0.0, -0.07), (0.011, -0.052), (0.024, -0.025), (0.039, 0.01), (0.049, 0.045), (0.051, 0.075), (0.045, 0.1), (0.031, 0.118), (0.014, 0.126), (0.0, 0.128)]
    if q < 0.7:
        profile = profile[::2] + [profile[-1]]
    body = lathe(profile, seg(12, q, 7))

    def wrinkled(v):
        v = v.copy()
        rings = 1.0 + 0.045 * np.sin(v[:, 1] * 150.0) * smooth(0.11, 0.0, v[:, 1])
        v[:, 0] *= rings
        v[:, 2] *= rings
        v[:, 0] += 0.006 * np.sin(v[:, 1] * 30.0)
        return v

    body.bend(wrinkled)

    def root_colour(v):
        tone = fbm(v, 60.0, 12, 2)
        colour = skin[None, :] * (0.86 + 0.24 * tone[:, None])
        colour = mix(colour, hexc("#8a5a3a"), 0.5 * smooth(-0.01, -0.07, v[:, 1]))
        return mix(colour, hexc("#b88a62"), 0.35 * smooth(0.6, 0.9, np.sin(v[:, 1] * 150.0)))

    body.paint(root_colour)
    parts.append(body)
    count = seg(7, q, 5)
    for k in range(count):
        angle = k / count * 2 * math.pi + 0.3
        size = 1.0 if k % 2 == 0 else 0.78
        blade = leaf(0.112 * size, 0.032 * size, seg(5, q, 3), fold=0.3, droop=0.28).both_sides()
        blade.place((0.0, 0.116, 0.0), euler(0, angle, 0) @ rot_x(-1.08 + 0.2 * (k % 2)))
        if k == 0:  # the one leaf that gives it away among the crops: half as long again, bowed out sideways and down, far past the tuft
            blade = leaf(0.2, 0.042, seg(6, q, 4), fold=0.34, droop=0.75).both_sides()
            blade.place((0.0, 0.114, 0.0), euler(0, angle, 0) @ rot_x(-0.95))   # it climbs a hand, then reaches three tufts' width out, clear of the soil when planted
        shade = 0.8 + 0.25 * ((k * 7) % 5) / 4.0
        blade.paint(lambda v, shade=shade: mix(hexc("#3f6a2c"), hexc("#6a9a40"), smooth(0.12, 0.2, v[:, 1])) * shade)
        blade.ao = 0.35
        parts.append(blade)
    for k in range(3):
        blade = leaf(0.086, 0.026, seg(4, q, 3), fold=0.35, droop=0.12).both_sides()
        blade.place((0.0, 0.12, 0.0), euler(0, k * 2.094 + 1.1, 0) @ rot_x(-1.36))
        blade.paint(lambda v: mix(hexc("#4f8032"), hexc("#86b84e"), smooth(0.13, 0.2, v[:, 1])))
        blade.ao = 0.3
        parts.append(blade)
    bud = ellipsoid((0.0, 0.146, 0.0), (0.012, 0.016, 0.012), 6, 4)
    bud.paint(hexc("#8a6ac8"))
    parts.append(bud)
    for side in (-1, 1):
        eye = ellipsoid((side * 0.0175, 0.076, 0.044), (0.0075, 0.0085, 0.0055), 6, 4)
        eye.paint((0.05, 0.035, 0.03))
        eye.ao = 0.0
        brow = tube([(side * 0.006, 0.086, 0.047), (side * 0.03, 0.094, 0.04)], [0.0032, 0.0026], 4, caps=(True, True))
        brow.paint(hexc("#5a3a24"))
        brow.ao = 0.0
        arm = tube([(side * 0.045, 0.05, 0.004), (side * 0.064, 0.036, 0.012), (side * 0.07, 0.016, 0.02)], [0.008, 0.006, 0.003], seg(5, q, 4), caps=(False, True))
        arm.paint(skin * 0.86)
        parts += [eye, brow, arm]
    mouth = tube([(-0.011, 0.052, 0.046), (0.0, 0.056, 0.049), (0.011, 0.052, 0.046)], [0.0028, 0.003, 0.0028], 4, caps=(True, True))
    mouth.paint(hexc("#5a2a20"))
    mouth.ao = 0.0
    parts.append(mouth)
    for side, number in ((-1, 1), (1, 2)):
        hip = (side * 0.02, -0.045, 0.0)
        leg = tube([hip, (side * 0.021, -0.072, 0.002), (side * 0.022, -0.097, 0.0)], [0.0075, 0.005, 0.0022], seg(5, q, 4), caps=(False, True))
        leg.paint(skin * 0.8)
        parts.append(leg.rig(number, hip))
    return parts


# ----------------------------------------------------------------------------------------------------------------
# single creatures (one skinned draw each; the bones are the page's own transform nodes, numbered as listed)
# ----------------------------------------------------------------------------------------------------------------
def cat(q):
    """Nao. Bones: 0 root, 1 body, 2 head, 3-6 legs (front left, front right, hind left, hind right), 7-12 tail.
    The tail stands straight up at rest, as the page builds it."""
    fur = hexc("#231f2e")
    body_origin = np.array([0.0, 0.17, 0.0])
    head_origin = body_origin + (0.0, 0.085, 0.16)
    parts = []

    def coat(v):
        tone = fbm(v, 45.0, 6, 2)
        chest = smooth(0.2, 0.11, v[:, 1]) * smooth(0.0, 0.14, v[:, 2])
        return mix(fur[None, :] * (0.84 + 0.3 * tone[:, None]), hexc("#353045"), 0.55 * chest)

    stations = [(0.19, 0.166, 0.02, 0.026), (0.172, 0.168, 0.05, 0.058), (0.125, 0.174, 0.066, 0.075), (0.05, 0.176, 0.074, 0.08),
                (-0.03, 0.178, 0.077, 0.082), (-0.1, 0.18, 0.08, 0.084), (-0.15, 0.176, 0.07, 0.074), (-0.185, 0.166, 0.038, 0.044)]
    if q < 0.7:
        stations = [stations[i] for i in (0, 1, 3, 5, 6, 7)]
    torso = tube([(0.0, y, z) for z, y, _, _ in stations], [(rx, ry) for _, _, rx, ry in stations], seg(12, q, 8), caps=(True, True))
    torso.paint(coat)
    parts.append(torso.bone(1))
    neck = tube([(0, 0.205, 0.125), (0, 0.232, 0.146), tuple(head_origin)], [(0.052, 0.05), (0.047, 0.046), (0.044, 0.044)], seg(10, q, 7), caps=(False, False))
    neck.paint(coat)
    parts.append(neck.bone(1).blend(2, lambda v: smooth(0.205, 0.25, v[:, 1])))

    head = ellipsoid(head_origin + (0, 0, 0.004), (0.074, 0.067, 0.07), seg(14, q, 9), seg(10, q, 6))
    head.paint(coat)
    pieces = [head]
    muzzle = ellipsoid(head_origin + (0, -0.019, 0.05), (0.034, 0.023, 0.031), seg(9, q, 6), seg(6, q, 4))
    muzzle.paint(fur * 1.12)
    pieces.append(muzzle)
    for side in (-1, 1):
        cheek = cone(head_origin + (side * 0.055, -0.018, 0.012), head_origin + (side * 0.095, -0.038, -0.004), 0.022, seg(6, q, 5))
        cheek.paint(fur * 0.95)
        ear = tube([head_origin + (side * 0.042, 0.045, -0.004), head_origin + (side * 0.058, 0.128, -0.01)], [(0.033, 0.019), (0.002, 0.002)], seg(6, q, 5), up=(0, 0, 1), caps=(False, True))
        ear.paint(fur * 0.96)
        inner = fan([head_origin + (side * 0.027, 0.062, 0.016), head_origin + (side * 0.062, 0.062, 0.012), head_origin + (side * 0.057, 0.114, 0.002)])
        if side < 0:
            inner.f = inner.f[:, ::-1]
        inner.paint(hexc("#6a4a66"))
        inner.ao = 0.2
        eye = ellipsoid(head_origin + (side * 0.032, 0.012, 0.061), (0.0158, 0.0182, 0.0085), seg(8, q, 6), seg(6, q, 4))
        eye.paint(hexc("#ffd76a")).shine(hexc("#ffb830"), 1.0)
        eye.ao = 0.0
        slit = ellipsoid(head_origin + (side * 0.032, 0.012, 0.0685), (0.0036, 0.0135, 0.0028), 5, 4)
        slit.paint((0.02, 0.015, 0.03))
        slit.ao = 0.0
        pieces += [cheek, ear, inner, eye, slit]
        # whiskers: two a side at both levels (a hair thicker at the root on the middle one, which is seen from further off)
        for lift, thick in ((-0.006, 0.0035 if q > 0.7 else 0.0045), (0.01, 0.0035 if q > 0.7 else 0.0045)):
            whisker = fan([head_origin + (side * 0.028, -0.0182 - thick / 2, 0.07), head_origin + (side * 0.105, -0.016 + lift * 2.2, 0.052), head_origin + (side * 0.028, -0.0182 + thick / 2, 0.07)]).both_sides()
            whisker.paint(hexc("#cfc8dc"))
            whisker.ao = 0.0
            pieces.append(whisker)
    nose = ellipsoid(head_origin + (0, -0.012, 0.081), (0.0085, 0.006, 0.0055), 6, 4)
    nose.paint(hexc("#c98a8f"))
    nose.ao = 0.0
    pieces.append(nose)
    for piece in pieces:
        parts.append(piece.bone(2))

    for number, (x, z) in enumerate(((-0.045, 0.1), (0.045, 0.1), (-0.05, -0.11), (0.05, -0.11))):
        origin = body_origin + (x, -0.05, z)
        thick = 1.0 if z > 0 else 1.18
        leg = tube([origin + (0, 0.02, 0), origin + (0, -0.03, 0), origin + (0, -0.075, 0.002), origin + (0, -0.1, 0.004)],
                   [0.026 * thick, 0.021 * thick, 0.0165, 0.0155], seg(8, q, 6), up=(0, 0, 1), caps=(False, False))
        leg.paint(coat)
        parts.append(leg.bone(3 + number).blend(1, lambda v, top=origin[1]: 0.6 * smooth(top - 0.02, top + 0.02, v[:, 1])))
        if z < 0:
            haunch = ellipsoid(origin + (x * 0.25, 0.022, 0.012), (0.036, 0.052, 0.05), seg(8, q, 6), seg(6, q, 4))
            haunch.paint(coat)
            parts.append(haunch.bone(3 + number).blend(1, 0.65))
        paw = ellipsoid(origin + (0, -0.103, 0.01), (0.0205, 0.0135, 0.027), seg(8, q, 6), seg(5, q, 4))
        paw.paint(fur * 1.1)
        parts.append(paw.bone(3 + number))

    # the tail: a joint every .055, a ring at every joint and one between
    base = body_origin + (0.0, 0.03, -0.17)
    joints = 6
    path, radii, owners = [], [], []
    for k in range(joints * 2 + 1):
        height = k * 0.0275
        path.append(base + (0.0, height, 0.0))
        radii.append(0.0148 - 0.0052 * (height / 0.33))
        owners.append(k)
    path.append(base + (0.0, 0.33 + 0.012, 0.0))
    radii.append(0.004)
    owners.append(joints * 2)
    tail = tube(path, radii, seg(7, q, 5), up=(0, 0, 1), caps=(False, True))
    tail.paint(coat)
    for index in range(len(tail.v)):
        k = owners[tail.ring[index]]
        if k == 0:
            tail.bones[index] = (7, 1)
            tail.weights[index] = (0.5, 0.5)
        elif k % 2 == 0 and k < joints * 2:
            tail.bones[index] = (7 + k // 2 - 1, 7 + k // 2)
            tail.weights[index] = (0.5, 0.5)
        else:
            owner = 7 + min(joints - 1, k // 2)
            tail.bones[index] = (owner, owner)
            tail.weights[index] = (1.0, 0.0)
    parts.append(tail)

    # the collar lies on the fur: a ring about the neck, pushed out until it clears the neck, the shoulders and the chin
    ordered = sorted(stations)
    span = [s[0] for s in ordered]

    def in_fur(p):
        if span[0] < p[2] < span[-1]:
            middle, across, tall = (np.interp(p[2], span, [s[k] for s in ordered]) for k in (1, 2, 3))
            if (p[0] / across) ** 2 + ((p[1] - middle) / tall) ** 2 < 1.0:
                return True
        for start, end, r0, r1 in (((0, 0.205, 0.125), (0, 0.232, 0.146), 0.052, 0.047), ((0, 0.232, 0.146), tuple(head_origin), 0.047, 0.044)):
            for u in np.linspace(0.0, 1.0, 6):
                if np.linalg.norm(p - (np.array(start) * (1 - u) + np.array(end) * u)) < r0 * (1 - u) + r1 * u:
                    return True
        return float(np.sum(((p - (head_origin + (0, 0, 0.004))) / (0.074, 0.067, 0.07)) ** 2)) < 1.0

    centre, axis, forward = np.array([0.0, 0.222, 0.138]), np.array([0.0, 0.79, 0.61]), np.array([0.0, -0.61, 0.79])
    steps = seg(20, q, 12)
    reach = []
    for k in range(steps):
        turn = k / steps * 2 * math.pi
        way = np.array([math.cos(turn), 0.0, 0.0]) + forward * math.sin(turn)
        r = 0.04
        while in_fur(centre + way * r) and r < 0.09:
            r += 0.002
        reach.append(r + 0.003)
    reach = [0.25 * reach[k - 1] + 0.5 * reach[k] + 0.25 * reach[(k + 1) % steps] for k in range(steps)]
    ring = [centre + (np.array([math.cos(k / steps * 2 * math.pi), 0.0, 0.0]) + forward * math.sin(k / steps * 2 * math.pi)) * reach[k % steps] for k in range(steps + 1)]
    collar = tube(ring, [0.0082] * len(ring), 5, up=tuple(axis), caps=(False, False))
    collar.paint(hexc("#6a4390"))
    parts.append(collar.bone(1))
    front = centre + forward * reach[steps // 4]
    moon = torus(0.013, 0.0042, 8, 4, 4.2)
    moon.place(front + (0, -0.019, 0.006), rot_z(0.9))
    moon.paint(hexc("#ffd76a")).shine(hexc("#ffb830"), 0.9)
    moon.ao = 0.0
    parts.append(moon.bone(1))
    for index, colour in enumerate(("#8fe3d0", "#ffd76a", "#b48cff")):
        charm = torus(0.011, 0.0036, 7, 4, 4.2)
        charm.place(front + ((index - 1) * 0.024, -0.012 - index * 0.004, 0.008 - abs(index - 1) * 0.012), euler(0.4, -0.3 + index * 0.3, 0.9))
        charm.paint(hexc(colour)).shine(hexc(colour), 0.8)
        charm.ao = 0.0
        parts.append(charm.bone(1).tagged("charm%d" % index))
    return parts


def owl(q):
    """Tower owl. Bones: 0 root, 1 head, 2 left eye, 3 right eye, 4 left wing, 5 right wing."""
    brown, dark, pale = hexc("#6e4e32"), hexc("#3c2a1a"), hexc("#ead9b8")
    parts = []
    body = ellipsoid((0, 0.1, 0), (0.077, 0.102, 0.07), seg(14, q, 8), seg(11, q, 6))

    def plumage(v):
        angle = np.arctan2(v[:, 0], v[:, 2])
        scallop = smooth(0.35, 0.85, np.sin(v[:, 1] * 150.0 + np.sin(angle * 7.0) * 1.6))
        chest = smooth(0.0, 0.045, v[:, 2]) * smooth(0.185, 0.14, v[:, 1])
        back = mix(brown, dark, 0.65 * scallop)
        front = mix(pale, brown, 0.6 * smooth(0.55, 0.9, np.sin(v[:, 1] * 170.0 + np.cos(v[:, 0] * 120.0) * 1.3)))
        return mix(back, front, chest)

    body.paint(plumage)
    parts.append(body.bone(0))
    # flecks: brown on the pale chest, pale on the back, as the old owl was speckled all over. Each is a feather mark
    # (round above, a point hanging down) lying on the plumage, larger and further apart low on the belly, a little askew
    spots = np.random.default_rng(23)
    belly, girth = np.array([0.0, 0.1, 0.0]), np.array([0.077, 0.102, 0.07])
    rows = ((-0.52, 4), (-0.24, 5), (0.04, 4), (0.3, 3), (0.52, 2)) if q > 0.7 else ((-0.5, 3), (-0.2, 4), (0.1, 3), (0.38, 2))
    for row, (lift, count) in enumerate(rows):
        for k in range(count):
            turn = (k - (count - 1) / 2) * (0.36 if q > 0.7 else 0.42) + (0.09 if row % 2 else -0.05) + spots.uniform(-0.04, 0.04)
            rise = lift + spots.uniform(-0.035, 0.035)
            direction = np.array([math.sin(turn) * math.cos(rise), math.sin(rise), math.cos(turn) * math.cos(rise)])
            size = (1.2 - 0.45 * (row / (len(rows) - 1))) * spots.uniform(0.85, 1.15) * (1.0 if q > 0.7 else 1.2)
            mark = fleck(belly, girth, direction, 0.0068 * size, 0.0125 * size, hexc("#b08a60"), hexc("#7a5636"), lean=spots.uniform(-0.25, 0.25) + turn * 0.5)
            parts.append(mark.bone(0))
    if q > 0.7:
        for k in range(9):
            turn = math.pi + (k % 3 - 1) * 0.55 + (0.2 if k // 3 == 1 else 0.0)
            lift = -0.3 + 0.42 * (k // 3)
            direction = np.array([math.sin(turn) * math.cos(lift), math.sin(lift), math.cos(turn) * math.cos(lift)])
            mark = fleck(belly, girth, direction, 0.0075, 0.012, pale * 0.9, pale * 0.7, lean=spots.uniform(-0.3, 0.3))
            mark.ao = 0.15
            parts.append(mark.bone(0))
    for k in range(3):
        feather = leaf(0.075, 0.02, seg(3, q, 2), fold=0.15).both_sides()
        feather.place((0, 0.04, -0.05), euler(0, math.pi + (k - 1) * 0.3, 0) @ rot_x(0.75))
        feather.paint(lambda v: mix(dark, brown * 1.15, smooth(0.5, 0.9, np.sin(v[:, 1] * 260.0))))
        feather.ao = 0.4
        parts.append(feather.bone(0))
    for side in (-1, 1):
        for angle in (-0.45, 0.0, 0.45):
            toe = cone((side * 0.025, 0.006, 0.03), (side * 0.025 + math.sin(angle) * 0.026, 0.002, 0.03 + math.cos(angle) * 0.03), 0.0065, 4)
            toe.paint(hexc("#d8a040"))
            parts.append(toe.bone(0))

    head_origin = np.array([0.0, 0.2, 0.0])
    head = ellipsoid(head_origin, (0.069, 0.063, 0.065), seg(14, q, 9), seg(10, q, 6))
    head.paint(lambda v: mix(brown, dark, 0.55 * smooth(0.45, 0.75, fbm(v, 95.0, 31, 2))))
    pieces = [head]
    for side in (-1, 1):
        centre = head_origin + (side * 0.025, -0.002, 0.046)
        disc = ellipsoid(centre, (0.041, 0.043, 0.023), seg(12, q, 8), seg(7, q, 4))

        def face(v, centre=centre):
            radius = np.hypot(v[:, 0] - centre[0], v[:, 1] - centre[1]) / 0.042
            streak = 0.93 + 0.07 * np.sin(np.arctan2(v[:, 1] - centre[1], v[:, 0] - centre[0]) * 14.0)
            return mix(hexc("#f4e8cf")[None, :] * streak[:, None], hexc("#8a6440"), smooth(0.8, 1.0, radius))

        disc.paint(face)
        tuft = cone(head_origin + (side * 0.04, 0.042, 0.008), head_origin + (side * 0.064, 0.098, -0.004), 0.015, seg(6, q, 4))
        tuft.paint(lambda v: mix(brown, dark, smooth(0.25, 0.3, v[:, 1])))
        pieces += [disc, tuft]
    beak = cone(head_origin + (0, -0.008, 0.064), head_origin + (0, -0.036, 0.076), 0.0095, 5)
    beak.paint(hexc("#3a2a1a"))
    pieces.append(beak)
    for piece in pieces:
        parts.append(piece.bone(1))
    for number, side in enumerate((-1, 1)):
        # the iris is a shallow lens whose rim stands clear of the facial disc, and the pupil a shallower lens whose
        # rim stands clear of the iris: both outlines are their own round edges, never a cut between two coarse shapes
        centre = head_origin + (side * 0.024, 0.004, 0.0675)
        eye = ellipsoid(centre, (0.0235, 0.0235, 0.006), seg(16, q, 12), seg(7, q, 5))
        eye.paint(hexc("#ffb52a")).shine(hexc("#ff9a10"), 1.0)
        eye.ao = 0.0
        pupil = ellipsoid(centre + (0, 0, 0.0062), (0.0118, 0.0126, 0.0026), seg(14, q, 10), seg(5, q, 4))
        pupil.paint((0.02, 0.015, 0.01))
        pupil.ao = 0.0
        glint = ellipsoid(centre + (0.0062, 0.0075, 0.0086), (0.004, 0.004, 0.0018), 6, 3)
        glint.paint((1.0, 1.0, 1.0)).shine((1.0, 1.0, 1.0), 0.6)
        glint.ao = 0.0
        for piece in (eye, pupil, glint):
            parts.append(piece.bone(2 + number))
    for number, side in enumerate((-1, 1)):
        origin = np.array([side * 0.062, 0.15, 0.0])
        wing = ellipsoid(origin + (side * 0.008, -0.055, -0.01), (0.03, 0.082, 0.064), seg(10, q, 6), seg(8, q, 5))
        wing.paint(lambda v: mix(brown * 0.82, dark, 0.7 * smooth(0.3, 0.8, np.sin(v[:, 1] * 190.0 + v[:, 2] * 60.0))))
        parts.append(wing.bone(4 + number))
        if q > 0.7:
            for across, down in ((-0.45, 0.45), (0.1, 0.5), (0.6, 0.3), (-0.3, 0.0), (0.3, -0.05), (-0.05, -0.45)):
                out = math.sqrt(max(0.0, 1.0 - across * across - down * down))
                mark = fleck(origin + (side * 0.008, -0.055, -0.01), (0.03, 0.082, 0.064), (side * out, down, across), 0.0068, 0.0115, pale * 0.9, pale * 0.68, lean=spots.uniform(-0.3, 0.3))
                mark.ao = 0.15
                parts.append(mark.bone(4 + number))
        for k in range(3):
            feather = leaf(0.07 - 0.01 * k, 0.017, seg(3, q, 2), fold=0.12).both_sides()
            feather.place(origin + (side * 0.016, -0.095, -0.018 + 0.016 * k), euler(0, math.pi, 0) @ rot_x(1.25 - 0.18 * k))
            feather.paint(lambda v: mix(dark, brown, smooth(0.5, 0.9, np.sin(v[:, 1] * 240.0))))
            feather.ao = 0.35
            parts.append(feather.bone(4 + number))
    return parts


SHEEP_PUFFS = [(0, 0, 0, 0.2), (0.13, 0.03, 0.05, 0.15), (-0.13, 0.03, 0.04, 0.16), (0.04, 0.1, -0.08, 0.15), (-0.05, 0.12, 0.07, 0.14),
               (0.1, 0.02, -0.11, 0.13), (-0.11, 0, -0.1, 0.14), (0, -0.04, 0.14, 0.13), (0.16, -0.02, -0.02, 0.12), (-0.17, -0.03, 0, 0.12)]


def sheep(q):
    """Nimbus, the cloud sheep. Bones: 0 root, 1-10 the puffs (each swells on its own), 11 head, 12-15 legs."""
    parts = []
    for number, (x, y, z, radius) in enumerate(SHEEP_PUFFS):
        puff = ellipsoid((x, y, z), (radius, radius * 0.9, radius), seg(13, q, 7), seg(9, q, 5))
        unit = puff.unit
        swirl = 0.5 + 0.5 * np.sin(unit[:, 0] * 5.0 + unit[:, 2] * 4.0 + number)
        colour = mix(hexc("#b9c4de"), hexc("#f6f8fc"), smooth(-0.75, 0.25, unit[:, 1]))
        puff.col = colour * (0.97 + 0.03 * swirl[:, None])
        puff.glow = np.tile(np.array([0.62, 0.66, 0.78]), (len(puff.v), 1))
        puff.ao = 0.4
        parts.append(puff.bone(1 + number))
    head_origin = np.array([0.0, 0.02, 0.22])
    face = ellipsoid(head_origin + (0, 0, 0.03), (0.075, 0.085, 0.09), seg(13, q, 8), seg(10, q, 6))
    face.paint(lambda v: mix(hexc("#3a3a42"), hexc("#55535e"), smooth(0.27, 0.34, v[:, 2]) * smooth(0.04, -0.03, v[:, 1])))
    pieces = [face]
    for side in (-1, 1):
        eye = ellipsoid(head_origin + (side * 0.04, 0.026, 0.1), (0.0125, 0.0135, 0.0105), 7, 5)
        eye.paint((0.02, 0.02, 0.03))
        eye.ao = 0.0
        glint = ellipsoid(head_origin + (side * 0.04 + 0.004, 0.031, 0.1085), (0.0038, 0.0038, 0.0025), 5, 3)
        glint.paint((1.0, 1.0, 1.0)).shine((1.0, 1.0, 1.0), 0.5)
        glint.ao = 0.0
        ear = ellipsoid(head_origin + (side * 0.088, 0.03, 0.0), (0.046, 0.019, 0.026), seg(8, q, 6), seg(6, q, 4), rot_z(side * -0.45))
        ear.paint(lambda v: mix(hexc("#3a3a42"), hexc("#7a606a"), 0.5 * smooth(0.22, 0.245, v[:, 2])))
        curl = ellipsoid(head_origin + (side * 0.036, 0.086, 0.028), (0.034, 0.03, 0.034), seg(8, q, 6), seg(6, q, 4))
        curl.paint(hexc("#f2f4f8"))
        pieces += [eye, glint, ear, curl]
    tuft = ellipsoid(head_origin + (0, 0.082, 0.0), (0.07, 0.042, 0.06), seg(10, q, 7), seg(7, q, 4))
    tuft.paint(hexc("#f6f8fc"))
    nose = ellipsoid(head_origin + (0, -0.022, 0.118), (0.013, 0.008, 0.006), 6, 3)
    nose.paint(hexc("#d9a0a8"))
    nose.ao = 0.0
    pieces += [tuft, nose]
    for piece in pieces:
        parts.append(piece.bone(11))
    for number, (x, z) in enumerate(((-0.08, 0.09), (0.08, 0.09), (-0.08, -0.08), (0.08, -0.08))):
        origin = np.array([x, -0.2, z])
        leg = tube([origin + (0, 0.06, 0), origin + (0, -0.035, 0), origin + (0, -0.06, 0)], [0.0185, 0.0145, 0.0165], seg(7, q, 5), up=(0, 0, 1), caps=(False, True))
        leg.paint(lambda v: mix(hexc("#3a3a42"), hexc("#1c1c22"), smooth(-0.225, -0.24, v[:, 1])))
        parts.append(leg.bone(12 + number))
    return parts


def dragon(q):
    """The baby dragon asleep along the roof ridge (head toward +x). Bones: 0 root, 1 body, 2 head, 3 jaw."""
    teal, belly, horn, web = hexc("#3f8f7f"), hexc("#cfe6c0"), hexc("#efe4c8"), hexc("#2f6a62")
    parts = []

    def hide(v):
        tone = fbm(v, 70.0, 23, 2)
        scales = 0.88 + 0.16 * smooth(0.3, 0.7, np.sin(v[:, 0] * 190.0) * np.sin(np.arctan2(v[:, 1], v[:, 2]) * 11.0) * 0.5 + 0.5)
        colour = teal[None, :] * (scales * (0.85 + 0.25 * tone))[:, None]
        under = smooth(-0.025, -0.055, v[:, 1])
        plates = belly[None, :] * (0.86 + 0.14 * smooth(0.3, 0.7, np.sin(v[:, 0] * 130.0)))[:, None]
        return mix(colour, plates, under)

    stations = [(-0.275, 0.0, 0.046, 0.042), (-0.22, 0.004, 0.07, 0.062), (-0.14, 0.01, 0.088, 0.077), (-0.05, 0.014, 0.096, 0.083),
                (0.04, 0.014, 0.092, 0.08), (0.12, 0.012, 0.082, 0.072), (0.19, 0.012, 0.07, 0.064), (0.24, 0.016, 0.06, 0.057)]
    if q < 0.7:
        stations = [stations[i] for i in (0, 1, 3, 5, 7)]
    torso = tube([(x, y, 0.0) for x, y, _, _ in stations], [(rx, ry) for _, _, rx, ry in stations], seg(12, q, 8), caps=(False, False))
    torso.paint(hide)
    parts.append(torso.bone(1).blend(2, lambda v: 0.5 * smooth(0.19, 0.24, v[:, 0])))
    for k, x in enumerate((-0.17, -0.1, -0.03, 0.04, 0.11, 0.175)):
        if q < 0.7 and k % 2:
            continue
        height = 0.05 - 0.012 * abs(k - 2.5) / 2.5
        top = 0.085 - 0.02 * abs(x) / 0.2
        spike = cone((x, top - 0.006, 0.0), (x - 0.012, top + height, 0.0), 0.016, seg(5, q, 4))
        spike.paint(horn)
        parts.append(spike.bone(1))
    steps = seg(9, q, 5)
    path, radii = [], []
    for s in range(steps + 1):
        t = s / steps
        path.append((-0.25 - t * 0.22, -0.02 - t * t * 0.32, t * 0.18 + t * t * 0.12))
        radii.append(0.058 + (0.012 - 0.058) * t)
    tail = tube(path, radii, seg(9, q, 6), caps=(False, True))
    tail.paint(lambda v: teal[None, :] * (0.82 + 0.25 * fbm(v, 70.0, 23, 2))[:, None])
    parts.append(tail.bone(1))
    end = np.array(path[-1])
    along = end - np.array(path[-2])
    along /= np.linalg.norm(along)
    across = np.cross(along, (1.0, 0.0, 0.0))
    across /= np.linalg.norm(across)
    spade = fan([end - along * 0.01, end + across * 0.036 + along * 0.02, end + along * 0.075, end - across * 0.036 + along * 0.02]).both_sides()
    spade.paint(web)
    spade.ao = 0.2
    parts.append(spade.bone(1))
    for side in (-1, 1):
        root = np.array([-0.02, 0.072, side * 0.04])
        tips = [np.array([-0.21, 0.092, side * 0.06]), np.array([-0.18, 0.05, side * 0.155]), np.array([-0.07, 0.03, side * 0.2])]
        membrane = fan([root] + (tips if side > 0 else tips[::-1])).both_sides()
        membrane.paint(lambda v: mix(web, hexc("#4f9f8a"), smooth(0.0, 0.2, np.abs(v[:, 2])) * 0.5))
        membrane.ao = 0.4
        parts.append(membrane.bone(1))
        for tip in tips:
            rib = tube([root, tip], [0.0065, 0.003], 4, caps=(False, True))
            rib.paint(teal * 0.75)
            parts.append(rib.bone(1))
        for x, reach in ((0.1, 0.03), (-0.13, -0.02)):
            thigh = ellipsoid((x, -0.03, side * 0.08), (0.042, 0.046, 0.032), seg(8, q, 6), seg(6, q, 4))
            thigh.paint(hide)
            foot = ellipsoid((x + reach, -0.082, side * 0.104), (0.032, 0.016, 0.024), seg(7, q, 5), seg(5, q, 3))
            foot.paint(teal * 0.9)
            parts += [thigh.bone(1), foot.bone(1)]
            for k in (-1, 0, 1):
                claw = cone((x + reach + 0.02, -0.086, side * 0.104 + k * 0.012), (x + reach + 0.05, -0.096, side * 0.108 + k * 0.016), 0.006, 4)
                claw.paint(horn)
                parts.append(claw.bone(1))

    head_origin = np.array([0.27, 0.02, 0.02])
    skull = ellipsoid(head_origin, (0.073, 0.063, 0.068), seg(13, q, 8), seg(10, q, 6))
    skull.paint(hide)
    snout = ellipsoid(head_origin + (0.072, -0.004, 0.0), (0.057, 0.032, 0.047), seg(11, q, 7), seg(8, q, 5))
    snout.paint(lambda v: teal[None, :] * (0.9 + 0.2 * fbm(v, 70.0, 23, 2))[:, None])
    pieces = [skull, snout]
    for side in (-1, 1):
        brow = ellipsoid(head_origin + (0.03, 0.04, side * 0.036), (0.026, 0.02, 0.024), 7, 4)
        brow.paint(teal * 1.05)
        lid = tube([head_origin + (0.012, 0.016, side * 0.062), head_origin + (0.034, 0.008, side * 0.064), head_origin + (0.056, 0.016, side * 0.056)], [0.004, 0.0048, 0.004], 4, caps=(True, True))
        lid.paint(hexc("#10201c"))
        lid.ao = 0.0
        horn_piece = cone(head_origin + (-0.018, 0.045, side * 0.032), head_origin + (-0.082, 0.108, side * 0.05), 0.015, seg(6, q, 4))
        horn_piece.paint(lambda v: mix(horn * 0.75, horn, smooth(0.07, 0.12, v[:, 1])))
        nostril = ellipsoid(head_origin + (0.122, 0.006, side * 0.017), (0.0065, 0.005, 0.0065), 5, 3)
        nostril.paint(hexc("#10201c"))
        nostril.ao = 0.0
        frill = fan([head_origin + (-0.02, 0.0, side * 0.06), head_origin + (-0.075, 0.03, side * 0.085), head_origin + (-0.05, 0.0, side * 0.075),
                     head_origin + (-0.08, -0.012, side * 0.092), head_origin + (-0.045, -0.026, side * 0.068), head_origin + (-0.01, -0.03, side * 0.055)]).both_sides()
        frill.paint(web)
        frill.ao = 0.3
        pieces += [brow, lid, horn_piece, nostril, frill]
    for piece in pieces:
        parts.append(piece.bone(2))
    jaw_origin = head_origin + (0.03, -0.025, 0.0)
    jaw = ellipsoid(jaw_origin + (0.04, -0.006, 0.0), (0.053, 0.018, 0.04), seg(10, q, 7), seg(6, q, 4))
    jaw.paint(belly)
    tongue = ellipsoid(jaw_origin + (0.045, 0.009, 0.0), (0.032, 0.006, 0.02), 7, 3)
    tongue.paint(hexc("#d8707a"))
    tongue.ao = 0.0
    parts += [jaw.bone(3), tongue.bone(3)]
    return parts


SALAMANDER_RADII = [0.022, 0.019, 0.021, 0.025, 0.027, 0.028, 0.027, 0.025, 0.022, 0.019, 0.016, 0.013, 0.011, 0.009, 0.007, 0.006, 0.005]
SALAMANDER_STEP = 0.016


def salamander(q):
    """The hearth salamander. Bones: 0-16 the spine from the head back, 17-20 legs (on bones 3 and 8, left then right).
    The page keeps every spine bone at the origin at rest and places each one along a curve, so the body is modelled
    stretched out along -z and every vertex is taken back to where its bones rest."""
    parts = []
    sides = seg(10, q, 6)

    def skin(v):
        # ember orange on the back, pale gold underneath; the dark saddle spots are small shapes of their own (below),
        # so they stay crisp and unlit when the body glows
        return mix(hexc("#ff6a1a"), hexc("#ffcf5a"), smooth(0.002, -0.008, v[:, 1]))

    def glowing(part):
        # hot orange, not white: the fire multiplies this by about two
        part.glow = hexc("#ff5a14")[None, :] * 0.42 * smooth(0.15, 0.45, part.col.mean(axis=1))[:, None]
        return part

    radii = SALAMANDER_RADII
    count = len(radii)
    path, cross, owners = [], [], []
    nose = [(0.036, 0.3), (0.028, 0.62), (0.016, 0.88)]
    for reach, size in nose:
        path.append((0.0, 0.0, reach))
        cross.append((radii[0] * size, radii[0] * 0.66 * size))
        owners.append((0, 0, 0.0))
    for index in range(count):
        path.append((0.0, 0.0, -index * SALAMANDER_STEP))
        cross.append((radii[index], radii[index] * 0.66))
        owners.append((index, index, 0.0))
        if index < count - 1 and q > 0.7:
            path.append((0.0, 0.0, -(index + 0.5) * SALAMANDER_STEP))
            mid = 0.5 * (radii[index] + radii[index + 1])
            cross.append((mid, mid * 0.66))
            owners.append((index, index + 1, 0.5))
    path.append((0.0, 0.0, -(count - 1) * SALAMANDER_STEP - 0.01))
    cross.append((0.0015, 0.0015))
    owners.append((count - 1, count - 1, 0.0))
    body = tube(path, cross, sides, caps=(True, True))
    body.paint(skin)
    glowing(body)
    for index in range(len(body.v)):
        first, second, share = owners[body.ring[index]]
        body.bones[index] = (first, second)
        body.weights[index] = (1.0 - share, share)
        body.shift[index] = (0.0, 0.0, -(first * (1.0 - share) + second * share) * SALAMANDER_STEP)
    parts.append(body)
    for side in (-1, 1):
        eye = ellipsoid((side * 0.0145, 0.0085, 0.011), (0.0062, 0.0062, 0.0062), 6, 4)
        eye.paint((0.03, 0.02, 0.02))
        eye.ao = 0.0
        parts.append(eye.bone(0))
    # two staggered rows of dark saddle spots down the back, as the old salamander had
    for order, index in enumerate(range(1, 13, 1 if q > 0.7 else 2)):
        side = -1 if order % 2 else 1
        base = np.array([0.0, 0.0, -index * SALAMANDER_STEP])
        wide, high = radii[index], radii[index] * 0.66
        lean = 0.42
        centre = base + (side * wide * lean, high * math.sqrt(1.0 - lean * lean) * 0.98, 0.0)
        spot = ellipsoid((0, 0, 0), (wide * 0.3, 0.0022, SALAMANDER_STEP * 0.34), 6, 3)
        spot.place(centre, rot_z(-side * 0.3))  # lies along the curve of the back
        spot.paint(hexc("#5a0e04"))
        spot.ao = 0.0
        parts.append(spot.bone(index).posed(base))
    number = 17
    for index in (3, 8):
        for side in (-1, 1):
            base = np.array([0.0, 0.0, -index * SALAMANDER_STEP])
            leg = tube([base + (side * 0.012, -0.004, 0.0), base + (side * 0.038, -0.008, 0.0), base + (side * 0.052, -0.019, 0.008)], [0.006, 0.005, 0.004], seg(5, q, 4), caps=(False, True))
            leg.paint(hexc("#f0601a"))
            glowing(leg)
            pieces = [leg]
            for angle in (-0.6, 0.0, 0.6):
                tip = base + (side * 0.052, -0.019, 0.008)
                toe = cone(tip, tip + (side * 0.012 * math.cos(angle), -0.002, 0.012 * math.sin(angle) + 0.006), 0.0028, 4)
                toe.paint(hexc("#ffb040"))
                glowing(toe)
                pieces.append(toe)
            for piece in pieces:
                parts.append(piece.bone(number).posed(base))
            number += 1
    return parts


# ----------------------------------------------------------------------------------------------------------------
# build, export, preview
# ----------------------------------------------------------------------------------------------------------------
# name: (builder, kind, occlusion reach, colour is masks)
SPECIES = {
    "hen": (hen, "flock", 0.12, False),
    "koi": (koi, "flock", 0.05, True),
    "crane": (crane, "flock", 0.0, False),
    "sparrow": (sparrow, "flock", 0.05, False),
    "mossling": (mossling, "flock", 0.08, False),
    "mandrake": (mandrake, "flock", 0.08, False),
    "cat": (cat, "skin", 0.1, False),
    "owl": (owl, "skin", 0.08, False),
    "sheep": (sheep, "skin", 0.14, False),
    "dragon": (dragon, "skin", 0.12, False),
    "salamander": (salamander, "skin", 0.02, False),
}
QUALITY = (1.0, 0.5)


def build(name):
    builder, kind, reach, masks = SPECIES[name]
    lods = []
    for quality in QUALITY:
        data = assemble(builder(quality))
        if reach > 0:
            plain = data["col"].copy()
            occlude(data, reach)
            if masks:
                shade = data["col"][:, 0] / np.maximum(plain[:, 0], 1e-6)
                shade = np.where(plain[:, 0] > 1e-6, shade, data["col"].sum(axis=1) / np.maximum(plain.sum(axis=1), 1e-6))
                shade = np.where(plain.sum(axis=1) > 1e-6, shade, 1.0)
                data["col"] = plain
                data["glow"][:, 1] *= np.clip(shade, 0.0, 1.0)
        lods.append(data)
        if len(data["f"]) < 40:
            break
    return lods


def pad(blob):
    while len(blob) % 4:
        blob.append(0)


def export(out_dir, built):
    blob = bytearray()
    meta = {"species": {}}
    for name, lods in built.items():
        kind = SPECIES[name][1]
        verts = np.concatenate([lod["v"] for lod in lods])
        pivots = np.concatenate([lod["pivot"] for lod in lods])
        extent = float(max(np.abs(verts).max(), np.abs(verts - np.concatenate([lod["shift"] for lod in lods])).max(), np.abs(pivots).max(), 1e-6))
        scale = 32000.0 / extent
        entry = {"kind": kind, "verts": int(len(verts)), "posScale": scale, "lods": []}

        def put(key, array):
            pad(blob)
            entry[key] = len(blob)
            blob.extend(np.ascontiguousarray(array).tobytes())

        rest = verts - np.concatenate([lod["shift"] for lod in lods])
        put("p", np.round(rest * scale).astype("<i2"))
        put("n", np.clip(np.round(np.concatenate([lod["n"] for lod in lods]) * 127.0), -127, 127).astype(np.int8))
        put("c", encode_srgb(np.concatenate([lod["col"] for lod in lods])))
        put("g", encode_srgb(np.concatenate([lod["glow"] for lod in lods])))
        if kind == "flock":
            put("r", np.round(pivots * scale).astype("<i2"))
            put("k", np.concatenate([lod["part"] for lod in lods]).astype(np.uint8))
        else:
            put("b", np.concatenate([lod["bones"] for lod in lods]).astype(np.uint8))
            weights = np.concatenate([lod["weights"] for lod in lods])
            first = np.clip(np.round(weights[:, 0] / np.maximum(weights.sum(axis=1), 1e-9) * 255.0), 0, 255)
            put("w", np.stack([first, 255 - first], axis=1).astype(np.uint8))
        index = []
        base = 0
        start = 0
        for lod in lods:
            faces = lod["f"].reshape(-1) + base
            level = {"start": start, "count": lod["plain"], "tris": lod["plain"] // 3}
            if lod["tags"]:
                level["extra"] = {tag: [start + first, count] for tag, first, count in lod["tags"]}
            entry["lods"].append(level)
            index.append(faces)
            start += len(faces)
            base += len(lod["v"])
        index = np.concatenate(index)
        if index.max() > 65535:
            raise ValueError(name + " needs more than 16-bit indices")
        put("i", index.astype("<u2"))
        entry["indices"] = int(len(index))
        for key, value in EXTRA.get(name, {}).items():
            entry[key] = value
        meta["species"][name] = entry
    pad(blob)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "critters.bin"), "wb") as handle:
        handle.write(blob)
    with open(os.path.join(out_dir, "critters.json"), "w", encoding="utf-8") as handle:
        json.dump(meta, handle, indent=1)
    return meta


EXTRA = {}


def preview_colours(name, data):
    """What the page's shader makes of the vertex data, near enough for a look in Blender."""
    colour = data["col"]
    glow = data["glow"]
    if name == "koi":
        shade = glow[:, 1:2]
        body = mix(np.array([0.96, 0.94, 0.9]), hexc("#e8501e"), colour[:, 0])
        body = mix(body, np.array([0.08, 0.08, 0.1]), colour[:, 2] * 0.6)
        fins = mix(np.array([0.96, 0.94, 0.9]), hexc("#e8501e"), 0.35)
        shown = mix(body, fins, glow[:, 2]) * shade
        shown = np.where((data["part"] == 2)[:, None], 0.02, shown)
        return shown, shown * 0.15
    return colour, glow


def show(built, out_dir, size=420):
    """A tile per species, level and side: pre-<species>-L<level>-<front|back>.png."""
    import bpy

    scene = bpy.data.scenes.get("Critters") or bpy.data.scenes.new("Critters")
    for obj in list(scene.collection.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    material = bpy.data.materials.get("CritterPaint") or bpy.data.materials.new("CritterPaint")
    material.use_nodes = True
    nodes, links = material.node_tree.nodes, material.node_tree.links
    nodes.clear()
    output = nodes.new("ShaderNodeOutputMaterial")
    shader = nodes.new("ShaderNodeBsdfPrincipled")
    paint = nodes.new("ShaderNodeVertexColor")
    paint.layer_name = "Col"
    light = nodes.new("ShaderNodeVertexColor")
    light.layer_name = "Glow"
    shader.inputs["Roughness"].default_value = 0.8
    links.new(paint.outputs["Color"], shader.inputs["Base Color"])
    links.new(light.outputs["Color"], shader.inputs["Emission Color"])
    shader.inputs["Emission Strength"].default_value = 1.2
    links.new(shader.outputs["BSDF"], output.inputs["Surface"])
    material.use_backface_culling = False

    sun_data = bpy.data.lights.get("CritterSun") or bpy.data.lights.new("CritterSun", "SUN")
    sun_data.energy = 3.0
    sun = bpy.data.objects.new("CritterSun", sun_data)
    sun.rotation_euler = (math.radians(48), 0.0, math.radians(28))
    scene.collection.objects.link(sun)
    camera_data = bpy.data.cameras.get("CritterCamera") or bpy.data.cameras.new("CritterCamera")
    camera_data.type = "ORTHO"
    camera = bpy.data.objects.new("CritterCamera", camera_data)
    camera.rotation_euler = (math.radians(68), 0.0, 0.0)
    scene.collection.objects.link(camera)
    scene.camera = camera
    world = bpy.data.worlds.get("CritterWorld") or bpy.data.worlds.new("CritterWorld")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.36, 0.5, 0.52, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.9
    scene.world = world
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = scene.render.resolution_y = size
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = "Standard"
    scene.render.image_settings.file_format = "PNG"

    written = []
    for species, lods in built.items():
        centre = (lods[0]["v"].max(axis=0) + lods[0]["v"].min(axis=0)) / 2
        extent = float(np.linalg.norm(lods[0]["v"].max(axis=0) - lods[0]["v"].min(axis=0)))
        camera_data.ortho_scale = extent * 1.08
        distance = extent * 4
        camera.location = (centre[0], -centre[2] - distance * math.sin(math.radians(68)), centre[1] + distance * math.cos(math.radians(68)))
        for level, data in enumerate(lods):
            mesh = bpy.data.meshes.new(f"{species}_L{level}")
            verts = [(float(x), float(-z), float(y)) for x, y, z in data["v"]]
            mesh.from_pydata(verts, [], [tuple(int(i) for i in face) for face in data["f"]])
            mesh.update()
            colour, glow = preview_colours(species, data)
            for layer_name, values in (("Col", colour), ("Glow", glow)):
                layer = mesh.color_attributes.new(layer_name, "FLOAT_COLOR", "POINT")
                linear = np.clip(values, 0, 1) ** 2.2
                layer.data.foreach_set("color", np.hstack([linear, np.ones((len(linear), 1))]).reshape(-1))
            for polygon in mesh.polygons:
                polygon.use_smooth = True
            mesh.materials.append(material)
            pivot = bpy.data.objects.new(f"{species}_L{level}_turn", None)
            pivot.location = (centre[0], -centre[2], centre[1])
            scene.collection.objects.link(pivot)
            obj = bpy.data.objects.new(mesh.name, mesh)
            obj.location = (-centre[0], centre[2], -centre[1])
            obj.parent = pivot
            scene.collection.objects.link(obj)
            for side, turn in (("front", -35.0), ("back", 150.0)):
                if level and side == "back":
                    continue
                pivot.rotation_euler = (0.0, 0.0, math.radians(turn))
                scene.render.filepath = os.path.join(out_dir, f"pre-{species}-L{level}-{side}.png")
                bpy.ops.render.render(write_still=True, scene=scene.name)
                written.append(scene.render.filepath)
            obj.hide_render = True
    return written


def main(out_dir, preview=True, only=None):
    built = {name: build(name) for name in SPECIES if not only or name in only}
    report = {name: [int(len(lod["f"])) for lod in lods] for name, lods in built.items()}
    report["verts"] = {name: int(sum(len(lod["v"]) for lod in lods)) for name, lods in built.items()}
    if not only:
        export(out_dir, built)
    if preview:
        report["preview"] = len(show(built, out_dir))
    return report
