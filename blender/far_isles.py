# Far isles for Dao Coi Nuoc: five small floating isles, rendered as pictures.
#
# The page shows each far isle as one camera-facing card (dao-far.js, built by blender/pack_far_isles.py from
# what this script writes). This script builds every isle twice, in leaf and in winter, and renders:
#   isle<N>_color.png   the isle in leaf, lit, transparent background (Standard view transform)
#   isle<N>_winter.png  the same isle in winter: round crowns bare with a little snow on the twigs, snow on
#                       the grass, the roofs and the tops of the pines, none on the stone underneath, falls frozen
#   isle<N>_mask.png    for the isle in leaf: R = blossom dots (pink in spring), G = leaves that change with
#                       the season (round crowns), B = water
#   isle<N>_lit.png     for the isle in leaf: how much direct sun each point gets (white = in the sun)
# and isles.json: for each isle its radius, the picture's size in world units, where the picture's middle
# sits relative to the isle's origin (right, up on the card), and where its windows are on the card.
# Both pictures of an isle share one frame, so the page can fade from one to the other.
#
# Units: 1 Blender unit = 1 page unit. Z is up here; the isle's origin is the middle of its grass top,
# as in the page (Deep.isles[i].g.position). The camera looks from -Y, 14 degrees above the horizon,
# which is about how the isles are seen from the main island.
#
# Run inside Blender:   import runpy; runpy.run_path("blender/far_isles.py")["main"]("blender/out/far_isles")
# or in the background: blender -b --factory-startup -P blender/far_isles.py -- blender/out/far_isles
# It works in a scene of its own ("FarIsles") and leaves every other scene alone.

import json
import math
import os
import random
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector, noise

ELEVATION = math.radians(14.0)
RENDER_SIZE = 512

# radius and kind of each isle, in the order of Deep.isles in the page
ISLES = [
    {"r": 3.0, "kind": "grove"},
    {"r": 4.4, "kind": "hamlet"},
    {"r": 2.0, "kind": "lone"},
    {"r": 3.6, "kind": "tower"},
    {"r": 3.2, "kind": "shrine"},
]


def srgb(hex_color):
    """Hex colour of the art bible to linear RGB."""
    value = hex_color.lstrip("#")
    channels = [int(value[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    return Vector([c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels])


def mix(a, b, t):
    t = max(0.0, min(1.0, t))
    return a * (1.0 - t) + b * t


def smoothstep(lo, hi, x):
    t = max(0.0, min(1.0, (x - lo) / (hi - lo)))
    return t * t * (3.0 - 2.0 * t)


# ---- colours of the art bible -------------------------------------------------------------------
ROCK_TOP, ROCK_MID, ROCK_LOW = srgb("#9a7250"), srgb("#7a5236"), srgb("#4d3626")
STONE, STONE_DARK = srgb("#8f8880"), srgb("#7d766e")
GRASS = [srgb("#7e9c40"), srgb("#8d8f3d"), srgb("#648636"), srgb("#93a84a")]
GRASS_EDGE = srgb("#4f6c2c")
LEAF = [srgb("#4d8c39"), srgb("#5c9b41"), srgb("#437e33"), srgb("#68a548")]
LEAF_LIGHT, LEAF_SHADE = srgb("#a9cf62"), srgb("#2c5a3c")
PINE, PINE_TIP = srgb("#2c4f33"), srgb("#47754a")
BARK = srgb("#54392a")
PLASTER, TIMBER = srgb("#e4d8bf"), srgb("#4d3221")
ROOF, ROOF_MOSS, SLATE = srgb("#6a4632"), srgb("#5f6c34"), srgb("#3d4250")
PANE = srgb("#3a2e22")
WATER, FALL, FALL_LOW = srgb("#3f8f8a"), srgb("#d3ecf0"), srgb("#9fd0da")
SNOW, SNOW_SHADE = srgb("#eef2f7"), srgb("#b9c9dd")
DRY_LEAF, DRY_GRASS = srgb("#8a6a4a"), srgb("#8f8c62")
ICE, ICE_DEEP = srgb("#d6e8f1"), srgb("#a3c4da")


def snowed(base, normal, amount=1.0):
    """base with snow lying on it where the face looks up; steep faces keep their colour."""
    lying = smoothstep(0.3, 0.72, normal.z) * amount
    return mix(base, mix(SNOW_SHADE, SNOW, smoothstep(0.5, 0.95, normal.z)), lying)


class Builder:
    """One isle's mesh: geometry is added piece by piece, each piece with its own colour rule."""

    def __init__(self, seed, winter):
        self.bm = bmesh.new()
        self.col = self.bm.loops.layers.float_color.new("Col")
        self.mask = self.bm.loops.layers.float_color.new("Mask")
        self.rng = random.Random(seed)
        self.winter = winter
        self.windows = []

    def paint(self, faces, colour, leaf=0.0, water=0.0, blossom=None, alpha=1.0, smooth=True):
        """colour and alpha: fixed, or functions of (point, face normal). blossom: a function of the face's middle giving 0 or 1."""
        for face in faces:
            face.smooth = smooth
            normal = face.normal
            dot = blossom(face.calc_center_median()) if blossom else 0.0
            for loop in face.loops:
                value = colour(loop.vert.co, normal) if callable(colour) else colour
                opacity = alpha(loop.vert.co, normal) if callable(alpha) else alpha
                loop[self.col] = (value.x, value.y, value.z, max(0.0, min(1.0, opacity)))
                loop[self.mask] = (dot, leaf, water, 1.0)

    def faces_of(self, verts):
        found = set()
        for vert in verts:
            found.update(vert.link_faces)
        return list(found)

    def ball(self, centre, radius, squash=1.0, detail=3, lumps=0.0, lump_scale=1.6):
        made = bmesh.ops.create_icosphere(self.bm, subdivisions=detail, radius=1.0)
        verts = made["verts"]
        # the lumps are placed by where the ball is, not by the shared random stream, so the leafy and the winter build of an isle stay in step
        offset = Vector((centre.x * 7.3 + 11.0, centre.y * 5.1 + 23.0, centre.z * 9.7 + 5.0))
        for vert in verts:
            direction = vert.co.copy()
            bump = 1.0 + lumps * (noise.noise(direction * lump_scale + offset) * 2.0)
            vert.co = Vector((direction.x * radius * bump, direction.y * radius * bump, direction.z * radius * bump * squash)) + centre
        faces = self.faces_of(verts)
        bmesh.ops.recalc_face_normals(self.bm, faces=faces)
        return verts, faces

    def cone(self, base, radius_bottom, radius_top, height, sides=8, tilt=None):
        matrix = Matrix.Translation(base + Vector((0, 0, height / 2.0)))
        if tilt is not None:
            matrix = Matrix.Translation(base) @ tilt @ Matrix.Translation(Vector((0, 0, height / 2.0)))
        made = bmesh.ops.create_cone(self.bm, cap_ends=True, cap_tris=True, segments=sides,
                                     radius1=radius_bottom, radius2=radius_top, depth=height, matrix=matrix)
        return made["verts"], self.faces_of(made["verts"])

    def limb(self, start, end, radius_start, radius_end, sides=6):
        """A tapered stick from start to end."""
        along = end - start
        tilt = along.to_track_quat("Z", "Y").to_matrix().to_4x4()
        return self.cone(start, radius_start, radius_end, along.length, sides=sides, tilt=tilt)

    def box(self, centre, size, turn=0.0):
        matrix = Matrix.Translation(centre) @ Matrix.Rotation(turn, 4, "Z") @ Matrix.Diagonal((size[0], size[1], size[2], 1.0))
        made = bmesh.ops.create_cube(self.bm, size=1.0, matrix=matrix)
        return made["verts"], self.faces_of(made["verts"])

    def lathe(self, rings, sides, radius_at):
        """rings: list of (radius, z). radius_at(angle, ring index, radius) gives the radius used. Closed at the last ring."""
        loops = []
        for index, (radius, z) in enumerate(rings):
            loop = []
            for side in range(sides):
                angle = side / sides * math.tau
                used = radius_at(angle, index, radius)
                loop.append(self.bm.verts.new((math.cos(angle) * used, math.sin(angle) * used, z)))
            loops.append(loop)
        faces = []
        for a, b in zip(loops, loops[1:]):
            for side in range(sides):
                nxt = (side + 1) % sides
                faces.append(self.bm.faces.new((a[side], a[nxt], b[nxt], b[side])))
        tip = self.bm.verts.new((0.0, 0.0, rings[-1][1] - 0.02))
        last = loops[-1]
        for side in range(sides):
            faces.append(self.bm.faces.new((last[side], last[(side + 1) % sides], tip)))
        bmesh.ops.recalc_face_normals(self.bm, faces=faces)
        return loops, faces


def add_rock(b, r):
    """The stone body under the grass: a lumpy cone with strata, darker towards the tip, a few hanging spikes. No snow lies on it."""
    depth = r * 1.75
    rings = []
    count = 11
    for index in range(count):
        t = index / (count - 1)
        radius = r * (1.0 - t) ** 0.6 * (1.0 + 0.10 * math.sin(t * 7.0 + r))
        rings.append((max(radius, r * 0.06), -0.05 - t * depth))
    offset = Vector((r * 3.1, r * 1.7, 0.0))

    def radius_at(angle, index, radius):
        t = index / (count - 1)
        point = Vector((math.cos(angle), math.sin(angle), t * 2.2)) * 1.3 + offset
        return radius * (1.0 + (0.05 + 0.3 * t) * noise.noise(point) * 2.0)

    _, faces = b.lathe(rings, 26, radius_at)
    cold = 0.92 if b.winter else 1.0

    def colour(point, normal):
        t = max(0.0, min(1.0, -point.z / depth))
        base = mix(mix(ROCK_TOP, ROCK_MID, smoothstep(0.0, 0.35, t)), ROCK_LOW, smoothstep(0.3, 1.0, t))
        strata = 0.5 + 0.5 * math.sin(point.z * 5.5 / max(r, 1.0) * 3.0 + noise.noise(point * 0.9 + offset) * 3.0)
        base = base * (0.8 + 0.34 * strata)
        if strata > 0.82:
            base = mix(base, ROCK_TOP * 1.12, 0.35)
        patch = noise.noise(point * 1.7 + offset * 2.0)
        if patch > 0.25:
            base = mix(base, STONE_DARK, 0.45)
        return base * (0.8 + 0.3 * smoothstep(-0.3, 0.6, normal.z)) * cold

    b.paint(faces, colour)
    for _ in range(5):
        angle = b.rng.uniform(0, math.tau)
        t = b.rng.uniform(0.45, 0.8)
        radius = r * (1.0 - t) ** 0.6 * 0.9
        length = r * b.rng.uniform(0.35, 0.6)
        base = Vector((math.cos(angle) * radius, math.sin(angle) * radius, -t * depth + 0.1 * r))
        tilt = Matrix.Rotation(math.pi + b.rng.uniform(-0.15, 0.15), 4, "X")
        _, spike = b.cone(base, r * b.rng.uniform(0.09, 0.14), 0.0, length, sides=7, tilt=tilt)
        b.paint(spike, lambda p, n: mix(ROCK_MID, ROCK_LOW, 0.55) * (0.85 + 0.25 * smoothstep(-0.4, 0.5, n.y * -1.0)) * cold)


def add_lid(b, r):
    """The grass top: a low dome with an uneven rim that hangs a little over the stone. In winter snow lies on it."""
    s = r / 3.0
    offset = Vector((r * 5.3, r * 0.7, 2.0))
    rings = [(0.0, 0.34 * s), (0.36, 0.33 * s), (0.7, 0.28 * s), (0.93, 0.2 * s), (1.05, 0.08 * s), (1.03, -0.1 * s), (0.9, -0.2 * s)]
    sides = 40
    loops = []
    centre = b.bm.verts.new((0.0, 0.0, rings[0][1]))
    for fraction, z in rings[1:]:
        loop = []
        for side in range(sides):
            angle = side / sides * math.tau
            wobble = 1.0 + 0.07 * noise.noise(Vector((math.cos(angle), math.sin(angle), 0.0)) * 1.8 + offset) * 2.0
            bump = 0.05 * s * noise.noise(Vector((math.cos(angle) * fraction, math.sin(angle) * fraction, 0.3)) * 3.0 + offset)
            loop.append(b.bm.verts.new((math.cos(angle) * r * fraction * wobble, math.sin(angle) * r * fraction * wobble, z + bump)))
        loops.append(loop)
    faces = []
    for side in range(sides):
        faces.append(b.bm.faces.new((centre, loops[0][side], loops[0][(side + 1) % sides])))
    for a, c in zip(loops, loops[1:]):
        for side in range(sides):
            nxt = (side + 1) % sides
            faces.append(b.bm.faces.new((a[side], c[side], c[nxt], a[nxt])))
    bmesh.ops.recalc_face_normals(b.bm, faces=faces)

    def colour(point, normal):
        n1 = noise.noise(point * 0.55 + offset)
        n2 = noise.noise(point * 1.6 + offset * 3.0)
        base = mix(GRASS[0], GRASS[1], smoothstep(-0.25, 0.35, n1))
        base = mix(base, GRASS[2], smoothstep(0.1, 0.5, n2))
        base = mix(base, GRASS[3], smoothstep(0.2, 0.6, -n2) * 0.6)
        edge = smoothstep(0.35, -0.3, normal.z)
        if b.winter:
            # dry grass shows through in a few patches and under the overhanging edge
            dry = mix(DRY_GRASS, GRASS_EDGE, 0.35) * (0.9 + 0.15 * n2)
            cover = 0.94 - 0.5 * smoothstep(0.32, 0.6, n2)
            return mix(mix(dry, SNOW * (0.96 + 0.05 * n1), smoothstep(0.2, 0.6, normal.z) * cover), mix(dry, ROCK_MID, 0.4) * 0.8, smoothstep(0.0, -0.5, normal.z))
        return mix(base, GRASS_EDGE, edge) * (0.9 + 0.12 * n2)

    b.paint(faces, colour)


def ground(r, x, y):
    """Height of the grass top at (x, y), close enough to stand things on."""
    s = r / 3.0
    f = min(1.0, math.hypot(x, y) / r)
    return (0.34 - 0.14 * f * f) * s


def add_round_tree(b, r, x, y, size, blossom=False):
    """Trunk, boughs and a crown of leaf clouds. In winter the crown is gone: bare boughs with snow along them and a little on the twig ends."""
    z = ground(r, x, y) - 0.05
    lean = Matrix.Rotation(b.rng.uniform(-0.08, 0.08), 4, "X") @ Matrix.Rotation(b.rng.uniform(-0.08, 0.08), 4, "Y")
    bark = (lambda p, n: snowed(BARK * (0.75 + 0.35 * smoothstep(-0.6, 0.6, -n.y)), n, 0.8)) if b.winter else (lambda p, n: BARK * (0.75 + 0.35 * smoothstep(-0.6, 0.6, -n.y)))
    _, trunk = b.cone(Vector((x, y, z)), 0.12 * size, 0.075 * size, 1.05 * size, sides=7, tilt=lean)
    b.paint(trunk, bark)
    base = b.rng.choice(LEAF)
    top = Vector((x, y, z + 1.35 * size))
    blobs = [(Vector((0, 0, 0.1 * size)), 0.66 * size)]
    for index in range(4):
        angle = index / 4 * math.tau + b.rng.uniform(-0.5, 0.5)
        reach = b.rng.uniform(0.34, 0.5) * size
        blobs.append((Vector((math.cos(angle) * reach, math.sin(angle) * reach, b.rng.uniform(-0.22, 0.12) * size)), b.rng.uniform(0.42, 0.55) * size))
    tones = [mix(base, b.rng.choice(LEAF), 0.5) * b.rng.uniform(0.92, 1.08) for _ in blobs]
    # boughs: one into each leaf cloud. Every random number is drawn in both builds; the twigs and the snow on them are only built in winter
    fork = Vector((x, y, z + 0.95 * size))
    twigs = []
    for index, (centre, radius) in enumerate(blobs):
        end = top + centre * 0.9 + Vector((0, 0, radius * (0.3 if index else 0.6)))
        start = fork + Vector((0, 0, b.rng.uniform(-0.12, 0.1) * size))
        _, bough = b.limb(start, end, 0.055 * size, 0.022 * size)
        b.paint(bough, bark)
        for _ in range(3 if index else 2):
            spread = Vector((b.rng.uniform(-1, 1), b.rng.uniform(-1, 1), b.rng.uniform(0.2, 1.0))).normalized()
            along = (end - start).normalized()
            twigs.append((end, end + (along * 0.6 + spread * 0.7).normalized() * b.rng.uniform(0.22, 0.4) * size, b.rng.random(), b.rng.uniform(0.05, 0.09)))
    seed = Vector((b.rng.uniform(0, 40), b.rng.uniform(0, 40), b.rng.uniform(0, 40)))
    if b.winter:
        for start, tip, chance, tuft_size in twigs:
            _, twig = b.limb(start, tip, 0.02 * size, 0.006 * size, sides=5)
            b.paint(twig, bark)
            if chance < 0.7:
                # what is left of the crown: a little snow on a few dry leaves at the twig's end
                _, tuft = b.ball(tip, tuft_size * size, squash=0.5, detail=2, lumps=0.1)
                b.paint(tuft, lambda p, n: mix(DRY_LEAF * 0.9, SNOW, smoothstep(-0.3, 0.2, n.z)))
        return
    low, high = z + 0.75 * size, z + 2.05 * size
    threshold = 0.3 if blossom else 0.52

    def dots(point):
        # blossom sits in small clusters on the outside of the crown, more of it on the trees that blossom
        return 1.0 if noise.noise(point * (5.5 / size) + seed) > threshold else 0.0

    for (centre, radius), tone in zip(blobs, tones):
        _, faces = b.ball(top + centre, radius, squash=0.86, detail=3, lumps=0.07, lump_scale=2.6)

        def colour(point, normal, tone=tone):
            height = smoothstep(low, high, point.z)
            shade = mix(mix(tone, LEAF_SHADE, 0.55), tone, smoothstep(0.0, 0.45, height))
            shade = mix(shade, LEAF_LIGHT, 0.4 * smoothstep(0.55, 1.0, height) + 0.12 * max(0.0, normal.z))
            return shade * (0.94 + 0.12 * noise.noise(point * 3.1))

        b.paint(faces, colour, leaf=1.0, blossom=dots)


def add_pine(b, r, x, y, size):
    z = ground(r, x, y) - 0.05
    _, trunk = b.cone(Vector((x, y, z)), 0.09 * size, 0.05 * size, 0.6 * size, sides=6)
    b.paint(trunk, BARK * 0.8)
    tiers = 4
    for tier in range(tiers):
        f = tier / (tiers - 1)
        radius = (0.62 - 0.36 * f) * size
        height = (0.95 - 0.2 * f) * size
        base = Vector((x + b.rng.uniform(-0.02, 0.02) * size, y, z + (0.38 + 0.52 * tier) * size))
        _, faces = b.cone(base, radius, 0.0, height, sides=10)
        low = base.z

        def colour(point, normal, low=low, height=height, f=f):
            up = smoothstep(0.0, 1.0, (point.z - low) / height)
            green = mix(PINE, PINE_TIP, 0.25 + 0.5 * up + 0.2 * f) * (0.8 + 0.3 * smoothstep(-0.5, 0.5, -normal.y))
            if b.winter:
                # snow lies on the upper part of each tier; the hem of the tier stays dark green
                lying = smoothstep(0.22, 0.5, up + 0.12 * noise.noise(point * 4.0)) * (0.0 if normal.z < 0.0 else 1.0)
                return mix(green * 0.92, mix(SNOW_SHADE, SNOW, smoothstep(-0.4, 0.5, -normal.y)), 0.88 * lying)
            return green

        b.paint(faces, colour)


def add_boulder(b, r, x, y, size):
    z = ground(r, x, y)
    _, faces = b.ball(Vector((x, y, z + size * 0.3)), size, squash=0.7, detail=2, lumps=0.16, lump_scale=1.3)

    def colour(point, normal):
        stone = mix(STONE_DARK, STONE, smoothstep(-0.2, 0.6, normal.z))
        if b.winter:
            return snowed(stone, normal)
        return mix(stone, GRASS[2], 0.55 * smoothstep(0.55, 0.9, normal.z))

    b.paint(faces, colour)


def add_fall(b, r, angle, width, length):
    """A pond near the rim and a thin fall from it. The water runs to the rim, bends over it in a soft arc, widens a little
    as it breaks up and thins out to nothing; it is see-through, more so towards its foot. In winter it is a frozen ribbon."""
    s = r / 3.0
    out = Vector((math.cos(angle), math.sin(angle), 0.0))
    side = Vector((-out.y, out.x, 0.0))
    pond = out * (r * 0.72)
    made = bmesh.ops.create_circle(b.bm, cap_ends=True, cap_tris=True, segments=16, radius=r * 0.2,
                                   matrix=Matrix.Translation(Vector((pond.x, pond.y, ground(r, pond.x, pond.y) + 0.03))) @ Matrix.Diagonal((1.25, 0.9, 1.0, 1.0)))
    b.paint(b.faces_of(made["verts"]), mix(ICE, ICE_DEEP, 0.4) if b.winter else WATER, water=0.0 if b.winter else 0.35, smooth=False)
    edge = out * (r * 1.02)
    lip = 0.1 * s
    wide = width * (0.7 if b.winter else 1.35)
    steps = 30
    rows = []
    for index in range(steps + 1):
        t = index / steps
        if t < 0.18:
            u = t / 0.18
            centre = mix(pond, edge, u) + side * (0.05 * r * math.sin(u * math.pi)) + Vector((0, 0, ground(r, pond.x, pond.y) * (1 - u) + lip * u + 0.04))
            half = wide * 0.42
            fade = 0.9
        else:
            u = (t - 0.18) / 0.82
            # over the rim: it keeps going out for a moment, then gravity takes it (out grows like a square root, the drop like a square)
            reach = 0.3 * r * (1.0 - math.exp(-3.2 * u))
            drop = length * (0.12 * u + 0.88 * u * u)
            sway = 0.035 * r * math.sin(u * 5.0 + r)
            centre = edge + out * reach + side * sway + Vector((0, 0, lip - drop))
            half = wide * (0.42 + 0.2 * math.sin(math.pi * min(1.0, u * 1.25)) - 0.3 * u * u)
            fade = 0.9 * (1.0 - smoothstep(0.25, 1.0, u)) if not b.winter else 0.9 - 0.45 * u
        rows.append((b.bm.verts.new(centre - side * half), b.bm.verts.new(centre + side * half), fade))
    faces = []
    for a, c in zip(rows, rows[1:]):
        faces.append(b.bm.faces.new((a[0], a[1], c[1], c[0])))
    opacity = {}
    for left, right, fade in rows:
        opacity[left] = opacity[right] = fade
    top, bottom = rows[0][0].co.z, rows[-1][0].co.z
    spans = [(left.co.copy(), right.co.copy()) for left, right, _ in rows]  # kept as points: adding the spray below makes the vertex handles stale
    for face in faces:
        face.smooth = False
        for loop in face.loops:
            u = (top - loop.vert.co.z) / max(0.01, top - bottom)
            value = mix(ICE, ICE_DEEP, 0.7 * u) if b.winter else mix(FALL, FALL_LOW, 0.8 * u)
            loop[b.col] = (value.x, value.y, value.z, opacity[loop.vert])
            loop[b.mask] = (0.0, 0.0, 0.0 if b.winter else 1.0, 1.0)
    if not b.winter:
        # mist at the foot, where the fall has broken up: a few large, very faint puffs (their own random numbers, so the winter build stays in step)
        local = random.Random(int(abs(edge.x * 977 + edge.y * 131)))
        for index in range(3):
            u = 0.8 + 0.09 * index
            left, right = spans[min(steps, int((0.18 + 0.82 * u) * steps))]
            spot = left.lerp(right, local.uniform(0.3, 0.7)) + Vector((local.uniform(-0.12, 0.12), -0.02, local.uniform(-0.1, 0.1))) * s
            _, puff = b.ball(spot, local.uniform(0.2, 0.3) * s, squash=1.2, detail=2)
            b.paint(puff, FALL, water=0.5, alpha=0.07)


def add_window(b, centre, width, height, facing=-1.0):
    """A dark pane on a wall that faces the camera; the page lights it with a lantern-coloured quad."""
    _, faces = b.box(centre + Vector((0, facing * 0.015, 0)), (width, 0.03, height))
    b.paint(faces, PANE, smooth=False)
    _, frame = b.box(centre + Vector((0, facing * 0.005, -height * 0.56)), (width * 1.3, 0.05, height * 0.14))
    b.paint(frame, TIMBER, smooth=False)
    b.windows.append({"at": [centre.x, centre.y + facing * 0.04, centre.z], "w": width, "h": height})


def add_cottage(b, r, x, y, scale, turn=0.0, windows=2, chimney=True):
    z = ground(r, x, y) - 0.04
    w, d, h = 1.5 * scale, 1.15 * scale, 0.82 * scale
    rot = Matrix.Rotation(turn, 4, "Z")
    place = lambda v: Vector((x, y, z)) + rot @ Vector(v)
    _, walls = b.box(place((0, 0, h / 2)), (w, d, h), turn)
    b.paint(walls, lambda p, n: mix(PLASTER * 0.86, PLASTER, smoothstep(z, z + h, p.z)), smooth=False)
    _, foot = b.box(place((0, 0, 0.07 * scale)), (w * 1.04, d * 1.04, 0.14 * scale), turn)
    b.paint(foot, STONE_DARK, smooth=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            _, post = b.box(place((sx * w / 2, sy * d / 2, h / 2)), (0.1 * scale, 0.1 * scale, h), turn)
            b.paint(post, TIMBER, smooth=False)
    _, beam = b.box(place((0, -d / 2, h * 0.98)), (w * 1.02, 0.08 * scale, 0.09 * scale), turn)
    b.paint(beam, TIMBER, smooth=False)
    # gable roof: two slopes that meet at the ridge and hang over the walls
    rise, over = 0.62 * scale, 0.16 * scale
    half = d / 2 + over
    slope = math.atan2(rise, d / 2)
    length = math.hypot(half, rise * half / (d / 2))
    ridge = z + h + rise
    for sy in (-1, 1):
        middle = place((0, sy * half / 2, h + rise * half / (d / 2) / 2 - over * math.tan(slope) + 0.02))
        matrix = Matrix.Translation(middle) @ rot @ Matrix.Rotation(-sy * slope, 4, "X") @ Matrix.Diagonal((w + 2 * over, length, 0.09 * scale, 1.0))
        made = bmesh.ops.create_cube(b.bm, size=1.0, matrix=matrix)

        def tiles(p, n):
            tone = mix(mix(ROOF * 0.82, ROOF, smoothstep(z + h, ridge, p.z)), ROOF_MOSS, 0.6 * smoothstep(0.1, 0.5, noise.noise(p * 2.3 + Vector((x, y, 0)))))
            if b.winter:
                # snow on the slope, thinner towards the eaves where the tiles show
                return mix(tone, mix(SNOW_SHADE, SNOW, 0.7), (0.9 if n.z > 0.3 else 0.0) * smoothstep(z + h - 0.05 * scale, z + h + 0.22 * scale, p.z))
            return tone

        b.paint(b.faces_of(made["verts"]), tiles, smooth=False)
    for sx in (-1, 1):
        verts = [b.bm.verts.new(place((sx * w / 2, -d / 2, h))), b.bm.verts.new(place((sx * w / 2, d / 2, h))), b.bm.verts.new(place((sx * w / 2, 0, h + rise)))]
        face = b.bm.faces.new(verts if sx > 0 else verts[::-1])
        b.paint([face], PLASTER * 0.92, smooth=False)
    if chimney:
        _, stack = b.box(place((w * 0.28, d * 0.12, h + rise * 0.75)), (0.2 * scale, 0.2 * scale, 0.6 * scale), turn)
        b.paint(stack, (lambda p, n: snowed(STONE, n)) if b.winter else STONE, smooth=False)
    _, door = b.box(place((w * 0.02, -d / 2 - 0.01, 0.3 * scale)), (0.28 * scale, 0.04, 0.5 * scale), turn)
    b.paint(door, TIMBER * 1.15, smooth=False)
    spots = [(-0.34, 0.48), (0.36, 0.48)][:windows]
    for wx, wz in spots:
        add_window(b, place((wx * w, -d / 2, wz * h + 0.1 * scale)), 0.24 * scale, 0.27 * scale)


def add_tower(b, r, x, y, scale):
    """A round stone tower with a slate cone roof, like the one on the main island but old and small."""
    z = ground(r, x, y) - 0.05
    height = 2.5 * scale
    _, shaft = b.cone(Vector((x, y, z)), 0.6 * scale, 0.48 * scale, height, sides=14)

    def stone(point, normal):
        course = 0.5 + 0.5 * math.sin(point.z * 9.0 / scale)
        tone = mix(STONE_DARK, STONE, 0.35 + 0.5 * course) * (0.9 + 0.14 * noise.noise(point * 2.4))
        return mix(tone, ROOF_MOSS, 0.5 * smoothstep(0.25, 0.6, noise.noise(point * 1.3 + Vector((3, 1, 7)))) * smoothstep(z + height * 0.7, z, point.z))

    b.paint(shaft, stone)
    _, ring = b.cone(Vector((x, y, z + height - 0.05 * scale)), 0.52 * scale, 0.62 * scale, 0.26 * scale, sides=14)
    b.paint(ring, (lambda p, n: snowed(STONE * 0.95, n)) if b.winter else STONE * 0.95)
    _, roof = b.cone(Vector((x, y, z + height + 0.2 * scale)), 0.7 * scale, 0.0, 1.05 * scale, sides=14)
    eaves, top = z + height + 0.2 * scale, z + height + 1.25 * scale

    def slate(p, n):
        tone = mix(SLATE * 0.9, srgb("#525a6c"), smoothstep(eaves, top, p.z)) * (0.85 + 0.3 * smoothstep(-0.5, 0.5, -n.y))
        if b.winter:
            # snow holds on the upper part of the cone and in streaks lower down
            return mix(tone, mix(SNOW_SHADE, SNOW, smoothstep(-0.4, 0.5, -n.y)), 0.85 * smoothstep(0.18, 0.5, (p.z - eaves) / (top - eaves) + 0.2 * noise.noise(p * 3.0)))
        return tone

    b.paint(roof, slate)
    for ax, az in [(-0.18, 0.3), (0.2, 0.5), (-0.12, 0.7), (0.14, 0.88)]:
        radius = (0.6 - 0.12 * az) * scale
        add_window(b, Vector((x + ax * scale, y - math.sqrt(max(0.0, radius * radius - (ax * scale) ** 2)), z + az * height)), 0.17 * scale, 0.26 * scale)


def add_lantern(b, r, x, y, scale):
    z = ground(r, x, y) - 0.03
    _, post = b.box(Vector((x, y, z + 0.35 * scale)), (0.12 * scale, 0.12 * scale, 0.7 * scale))
    b.paint(post, STONE_DARK, smooth=False)
    _, cap = b.cone(Vector((x, y, z + 0.92 * scale)), 0.26 * scale, 0.0, 0.2 * scale, sides=4)
    b.paint(cap, (lambda p, n: snowed(STONE, n, 0.9)) if b.winter else STONE, smooth=False)
    add_window(b, Vector((x, y - 0.1 * scale, z + 0.8 * scale)), 0.2 * scale, 0.2 * scale)


def build_isle(index, spec, winter):
    r, kind = spec["r"], spec["kind"]
    b = Builder(4100 + index * 17, winter)
    add_rock(b, r)
    add_lid(b, r)
    if kind == "grove":
        add_fall(b, r, math.radians(-128), 0.3, r * 1.45)
        for x, y, size, blossom in [(-0.3, 0.42, 1.45, False), (0.42, 0.1, 1.2, True), (-0.62, -0.05, 1.0, True)]:
            add_round_tree(b, r, x * r, y * r, size, blossom)
        for x, y, size in [(0.2, 0.62, 1.5), (0.7, 0.36, 1.15)]:
            add_pine(b, r, x * r, y * r, size)
        add_boulder(b, r, 0.25 * r, -0.5 * r, 0.42)
        add_boulder(b, r, 0.52 * r, -0.36 * r, 0.26)
    elif kind == "hamlet":
        add_fall(b, r, math.radians(-52), 0.4, r * 1.5)
        add_cottage(b, r, -0.18 * r, -0.12 * r, 1.25, turn=0.12, windows=2)
        add_cottage(b, r, -0.62 * r, 0.22 * r, 0.9, turn=-0.3, windows=1, chimney=False)
        add_lantern(b, r, -0.42 * r, -0.52 * r, 1.0)
        for x, y, size, blossom in [(0.3, 0.5, 1.9, True), (-0.05, 0.62, 1.5, False), (0.66, 0.2, 1.35, True), (-0.82, -0.12, 1.1, True)]:
            add_round_tree(b, r, x * r, y * r, size, blossom)
        for x, y, size in [(0.52, 0.56, 1.7), (-0.36, 0.66, 1.4)]:
            add_pine(b, r, x * r, y * r, size)
        for x, y, size in [(0.2, -0.62, 0.45), (0.05, -0.74, 0.28), (0.74, -0.2, 0.36)]:
            add_boulder(b, r, x * r, y * r, size)
    elif kind == "lone":
        add_round_tree(b, r, -0.1 * r, 0.1 * r, 1.55, blossom=True)
        add_round_tree(b, r, 0.5 * r, -0.2 * r, 0.8, blossom=True)
        add_boulder(b, r, -0.52 * r, -0.36 * r, 0.3)
    elif kind == "tower":
        add_fall(b, r, math.radians(-135), 0.32, r * 1.4)
        add_tower(b, r, 0.24 * r, -0.08 * r, 1.25)
        for x, y, size, blossom in [(-0.4, 0.3, 1.5, True), (-0.7, -0.05, 1.05, True), (0.68, 0.34, 1.2, False)]:
            add_round_tree(b, r, x * r, y * r, size, blossom)
        for x, y, size in [(-0.12, 0.6, 1.6), (0.5, 0.6, 1.3), (-0.6, 0.5, 1.2)]:
            add_pine(b, r, x * r, y * r, size)
        add_boulder(b, r, -0.2 * r, -0.56 * r, 0.4)
        add_boulder(b, r, 0.72 * r, -0.3 * r, 0.3)
    elif kind == "shrine":
        add_cottage(b, r, 0.16 * r, -0.05 * r, 1.05, turn=-0.15, windows=2)
        add_lantern(b, r, -0.42 * r, -0.4 * r, 1.0)
        add_lantern(b, r, 0.66 * r, -0.44 * r, 0.85)
        for x, y, size, blossom in [(-0.5, 0.3, 1.5, True), (0.6, 0.42, 1.2, True), (-0.12, 0.6, 1.1, False)]:
            add_round_tree(b, r, x * r, y * r, size, blossom)
        add_pine(b, r, 0.3 * r, 0.62 * r, 1.5)
        add_boulder(b, r, -0.7 * r, -0.12 * r, 0.34)
    return b


def make_materials():
    def fresh(name):
        old = bpy.data.materials.get(name)
        if old is not None:
            bpy.data.materials.remove(old)
        material = bpy.data.materials.new(name)
        material.use_nodes = True
        material.node_tree.nodes.clear()
        return material

    # the picture: colour and opacity from the mesh's "Col" attribute
    lit = fresh("FarIsleLit")
    nodes, links = lit.node_tree.nodes, lit.node_tree.links
    colour = nodes.new("ShaderNodeVertexColor")
    colour.layer_name = "Col"
    shader = nodes.new("ShaderNodeBsdfPrincipled")
    shader.inputs["Roughness"].default_value = 0.92
    out = nodes.new("ShaderNodeOutputMaterial")
    links.new(colour.outputs["Color"], shader.inputs["Base Color"])
    links.new(colour.outputs["Alpha"], shader.inputs["Alpha"])
    links.new(shader.outputs["BSDF"], out.inputs["Surface"])

    # the masks, unlit
    flat = fresh("FarIsleMask")
    nodes, links = flat.node_tree.nodes, flat.node_tree.links
    colour = nodes.new("ShaderNodeVertexColor")
    colour.layer_name = "Mask"
    shader = nodes.new("ShaderNodeEmission")
    out = nodes.new("ShaderNodeOutputMaterial")
    links.new(colour.outputs["Color"], shader.inputs["Color"])
    links.new(shader.outputs["Emission"], out.inputs["Surface"])

    # white, for the picture of where the sun falls
    white = fresh("FarIsleWhite")
    nodes, links = white.node_tree.nodes, white.node_tree.links
    shader = nodes.new("ShaderNodeBsdfDiffuse")
    shader.inputs["Color"].default_value = (1.0, 1.0, 1.0, 1.0)
    out = nodes.new("ShaderNodeOutputMaterial")
    links.new(shader.outputs["BSDF"], out.inputs["Surface"])
    return lit, flat, white


def make_scene():
    old = bpy.data.scenes.get("FarIsles")
    if old is not None:
        for obj in list(old.collection.all_objects):
            data = obj.data
            bpy.data.objects.remove(obj, do_unlink=True)
            if data is not None and data.users == 0 and isinstance(data, bpy.types.Mesh):
                bpy.data.meshes.remove(data)
        bpy.data.scenes.remove(old)
    scene = bpy.data.scenes.new("FarIsles")
    world = bpy.data.worlds.get("FarIslesWorld") or bpy.data.worlds.new("FarIslesWorld")
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    if background is not None:
        sky = srgb("#b8d8d2")
        background.inputs["Color"].default_value = (sky.x, sky.y, sky.z, 1.0)
        background.inputs["Strength"].default_value = 0.9
    scene.world = world
    engines = {item.identifier for item in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items}
    scene.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in engines else "BLENDER_EEVEE_NEXT"
    scene.render.film_transparent = True
    scene.render.resolution_x = RENDER_SIZE
    scene.render.resolution_y = RENDER_SIZE
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.image_settings.color_depth = "8"
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"

    sun_data = bpy.data.lights.new("FarIslesSun", "SUN")
    sun_data.energy = 3.4
    warm = srgb("#fff1dc")
    sun_data.color = (warm.x, warm.y, warm.z)
    sun_data.angle = math.radians(6.0)
    sun = bpy.data.objects.new("FarIslesSun", sun_data)
    scene.collection.objects.link(sun)
    # light comes from the upper left, a little from the camera's side, so fronts are lit and the right side is in shade
    travel = Vector((0.55, 0.5, -0.67)).normalized()
    sun.rotation_euler = travel.to_track_quat("-Z", "Y").to_euler()

    camera_data = bpy.data.cameras.new("FarIslesCamera")
    camera_data.type = "ORTHO"
    camera_data.clip_start = 1.0
    camera_data.clip_end = 400.0
    camera = bpy.data.objects.new("FarIslesCamera", camera_data)
    scene.collection.objects.link(camera)
    scene.camera = camera
    return scene, camera, sun, background


def main(out_dir, size=RENDER_SIZE):
    out_dir = os.path.abspath(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    scene, camera, sun, background = make_scene()
    scene.render.resolution_x = scene.render.resolution_y = size
    lit, flat, white = make_materials()
    right = Vector((1.0, 0.0, 0.0))
    forward = Vector((0.0, math.cos(ELEVATION), -math.sin(ELEVATION)))
    up = Vector((0.0, math.sin(ELEVATION), math.cos(ELEVATION)))
    report = []
    objects = []
    for index, spec in enumerate(ISLES):
        pair = []
        extent = [1e9, -1e9, 1e9, -1e9]
        windows = None
        triangles = 0
        for winter in (False, True):
            builder = build_isle(index, spec, winter)
            mesh = bpy.data.meshes.new(f"FarIsle{index}{'Winter' if winter else ''}")
            builder.bm.normal_update()
            builder.bm.to_mesh(mesh)
            builder.bm.free()
            mesh.set_sharp_from_angle(angle=math.radians(42.0))
            mesh.materials.append(lit)
            obj = bpy.data.objects.new(mesh.name, mesh)
            obj.location = (index * 30.0, 60.0 if winter else 0.0, 0.0)
            scene.collection.objects.link(obj)
            pair.append(obj)
            # the square the camera has to hold: the extent of both versions across and up the picture
            for vert in mesh.vertices:
                u, v = vert.co.dot(right), vert.co.dot(up)
                extent = [min(extent[0], u), max(extent[1], u), min(extent[2], v), max(extent[3], v)]
            if not winter:
                windows = builder.windows
                triangles = sum(len(p.vertices) - 2 for p in mesh.polygons)
        span = max(extent[1] - extent[0], extent[3] - extent[2]) * 1.06
        mid_u, mid_v = (extent[0] + extent[1]) / 2.0, (extent[2] + extent[3]) / 2.0
        placed = []
        for window in windows:
            at = Vector(window["at"])
            placed.append({"x": round(at.dot(right) - mid_u, 3), "y": round(at.dot(up) - mid_v, 3), "w": round(window["w"], 3), "h": round(window["h"], 3)})
        report.append({"r": spec["r"], "kind": spec["kind"], "size": round(span, 3), "cx": round(mid_u, 3), "cy": round(mid_v, 3), "windows": placed, "triangles": triangles})
        objects.append(pair)

    everything = [obj for pair in objects for obj in pair]
    sun_energy, world_strength = sun.data.energy, background.inputs["Strength"].default_value if background else 0.9
    for index, pair in enumerate(objects):
        info = report[index]
        # (file, object, material, view transform, sun, sky): the lit picture, the winter picture, the masks, and the sun alone on white
        passes = [("color", pair[0], lit, "Standard", sun_energy, world_strength), ("winter", pair[1], lit, "Standard", sun_energy, world_strength),
                  ("mask", pair[0], flat, "Raw", sun_energy, world_strength), ("lit", pair[0], white, "Standard", 1.0, 0.0)]
        for kind, obj, material, transform, energy, strength in passes:
            for other in everything:
                other.hide_render = other is not obj
            centre = Vector(obj.location) + right * info["cx"] + up * info["cy"]
            camera.location = centre - forward * 80.0
            camera.rotation_euler = forward.to_track_quat("-Z", "Z").to_euler()
            camera.data.ortho_scale = info["size"]
            obj.data.materials[0] = material
            scene.view_settings.view_transform = transform
            sun.data.energy = energy
            if background:
                background.inputs["Strength"].default_value = strength
            scene.render.filepath = os.path.join(out_dir, f"isle{index}_{kind}.png")
            bpy.ops.render.render(write_still=True, scene=scene.name)
            obj.data.materials[0] = lit
    sun.data.energy = sun_energy
    if background:
        background.inputs["Strength"].default_value = world_strength
    scene.view_settings.view_transform = "Standard"
    for obj in everything:
        obj.hide_render = False
    with open(os.path.join(out_dir, "isles.json"), "w", encoding="utf-8") as handle:
        json.dump({"elevationDegrees": math.degrees(ELEVATION), "isles": report}, handle, indent=1)
    return report


if __name__ == "__main__":
    arguments = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    main(arguments[0] if arguments else "blender/out/far_isles")
