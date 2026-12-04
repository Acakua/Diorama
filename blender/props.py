"""The props of Dao Coi Nuoc on the architecture trim sheet of the house (trim_sheet.py), round B7:
the waterwheel and its works, the kitchen garden and the moon garden, the wood store, the yard and porch clutter,
the stone circle, boulders, pebbles, mushrooms, path lamps and the meadow furniture.

Run inside Blender (after trim_sheet.py):
    import runpy
    runpy.run_path(r"...\\blender\\props.py")["main"](r"...\\blender\\out\\props")

It is small.py's recipe: every prop is one mesh that holds three levels of detail (the last one also casts the shadow),
the parts of a level are stored by the tiers they show at, and a prop is built either in the frame of the page object it
hangs on or as "pieces" that the page moves to named anchors, because only the page knows the ground there.
Some props are a shape, not a place: the page draws them many times (boulders, pebbles, mushrooms, lamps).
"""
import json
import math
import os
import random
import runpy

import bmesh
import bpy
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
SMALL = runpy.run_path(os.path.join(HERE, "small.py"))
Small, tube, rope, gable_roof, stone_block, pebble, lantern, vine, sack, tone = (
    SMALL[k] for k in ("Small", "tube", "rope", "gable_roof", "stone_block", "pebble", "lantern", "vine", "sack", "tone")
)
finish, assemble, span, to_object, STRIP_BASE, weld = (SMALL[k] for k in ("finish", "assemble", "span", "to_object", "STRIP_BASE", "weld"))
paint, lin, flower, leaf, UNITS = (SMALL[k] for k in ("paint", "lin", "flower", "leaf", "UNITS"))
MOSS_TINT, DAMP_TINT, FLOWERS, LEAVES, TINT_MAX = (SMALL[k] for k in ("MOSS_TINT", "DAMP_TINT", "FLOWERS", "LEAVES", "TINT_MAX"))

# the art bible's wood, stone and moss
WOOD_DARK, WOOD_WARM, STONE_A, STONE_B, MOSS = "#4d3221", "#a0704c", "#8f8880", "#7d766e", "#5f6c34"


def dark_wood(b, gain=1.0):
    return tone("timber", b.rng.choice(["#4d3221", "#563925", "#432c1d"]), gain) * b.jit(0.06)


def warm_wood(b, hex_colour=WOOD_WARM, gain=1.0):
    return tone("plank", hex_colour, gain) * b.jit(0.07)


def mossy(tint, amount):
    """A tint on its way to moss green (amount 0..1)."""
    tint = np.asarray(tint, dtype=float) * np.ones(3)
    return tint * (1 - amount) + tone("plaster", MOSS) * amount


# ------------------------------------------------------------------------------------------------ shared shapes
def annulus(b, y, r_in, r_out, segs, up, strip="plank", tint=1.0, sub=0, tints=None):
    """A flat ring about the y axis of the frame at height y, facing up or down."""
    u_off = b.rand()
    for k in range(segs):
        ta, tb = 2 * math.pi * k / segs, 2 * math.pi * (k + 1) / segs
        pts = [
            (math.cos(ta) * r_in, y, math.sin(ta) * r_in), (math.cos(tb) * r_in, y, math.sin(tb) * r_in),
            (math.cos(tb) * r_out, y, math.sin(tb) * r_out), (math.cos(ta) * r_out, y, math.sin(ta) * r_out),
        ]
        if not up:
            pts = [pts[1], pts[0], pts[3], pts[2]]
        colour = tints[k] if tints is not None else tint
        b.quad(pts, strip, colour, sub, ulen=(tb - ta) * r_out, u0=u_off + ta * r_out / UNITS)


def hoop(b, cx, cz, radius, y, height=0.03, proud=0.006, segs=12):
    """An iron band round a tub or a hub (about the y axis of the frame)."""
    b.ring(cx, cz, radius + proud, radius + proud, y - height / 2, y + height / 2, "iron", 0, 1.0, segs=segs)


def geodesic(frequency):
    """Unit sphere points and faces: an icosahedron with every edge cut into `frequency` parts."""
    t = (1 + 5 ** 0.5) / 2
    base = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    faces = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
             (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    base = [np.array(p, dtype=float) / np.linalg.norm(p) for p in base]
    points, index, tris = [], {}, []

    def vertex(p):
        p = p / np.linalg.norm(p)
        key = tuple(np.round(p, 6))
        if key not in index:
            index[key] = len(points)
            points.append(p)
        return index[key]

    for a, c, d in faces:
        grid = {}
        for i in range(frequency + 1):
            for j in range(frequency + 1 - i):
                grid[(i, j)] = vertex(base[a] + (base[c] - base[a]) * i / frequency + (base[d] - base[a]) * j / frequency)
        for i in range(frequency):
            for j in range(frequency - i):
                tris.append((grid[(i, j)], grid[(i + 1, j)], grid[(i, j + 1)]))
                if i + j < frequency - 1:
                    tris.append((grid[(i + 1, j)], grid[(i + 1, j + 1)], grid[(i, j + 1)]))
    return np.array(points), tris


def noise3(p, seed):
    """Smooth value noise in [-1, 1] from a few sines (cheap, good enough for a lumpy rock)."""
    r = random.Random(seed)
    total = 0.0
    for octave in range(3):
        freq = 1.1 * 2 ** octave
        d = np.array([r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1)])
        d /= np.linalg.norm(d)
        e = np.array([r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1)])
        e /= np.linalg.norm(e)
        total += math.sin(np.dot(p, d) * freq * 2.2 + r.uniform(0, 6.28)) * math.cos(np.dot(p, e) * freq * 1.7 + r.uniform(0, 6.28)) / 2 ** octave
    return total / 1.75


def rock(b, centre, size, seed, strip="plaster", colours=(STONE_A, STONE_B), moss=0.7, damp=0.5, cuts=5, lumps=0.2, frequency=None, sink=0.12,
         ry=0.0, strata=0.12, base_y=None, top_flat=0.0, centred=False, floor=-0.55, faces=(), taper=0.0, lean=(0.0, 0.0), moss_from=0.28, cut_depth=(0.74, 0.9)):
    """A weathered rock: a lumpy ball cut by a few planes into chamfered faces, greened on its upward faces and damp at its foot.
    size = (half width x, half height, half depth z); the rock sits `sink` of its height into the ground at centre."""
    lod = b.lod
    frequency = frequency or (3 if lod == 0 else 2 if lod == 1 else 1)
    points, tris = geodesic(frequency)
    r = random.Random(seed)
    planes = [(np.asarray(n, dtype=float) / np.linalg.norm(n), d) for n, d in faces]  # the faces the caller asks for
    for _ in range(cuts):
        n = np.array([r.uniform(-1, 1), r.uniform(-0.25, 1.0), r.uniform(-1, 1)])
        n /= np.linalg.norm(n)
        planes.append((n, r.uniform(*cut_depth)))
    if top_flat:
        planes.append((np.array([0.0, 1.0, 0.0]), top_flat))
    shaped, flat_normal = [], []
    for p in points:
        q = p * (1 + lumps * noise3(p * 1.3, seed))
        normal = None
        for n, d in planes:
            over = np.dot(q, n) - d
            if over > 0:
                q = q - n * over
                normal = n
        if q[1] < floor:  # a flat underside, in the ground
            q = np.array([q[0], floor, q[2]])
        if taper or lean[0] or lean[1]:  # narrower towards the top, and leaning
            t = (q[1] - floor) / (1.0 - floor)
            q = np.array([q[0] * (1 - taper * t) + lean[0] * t, q[1], q[2] * (1 - taper * t) + lean[1] * t])
        shaped.append(q)
        flat_normal.append(normal)
    shaped = np.array(shaped)
    c, s = math.cos(ry), math.sin(ry)
    turn = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    scale = np.array(size, dtype=float)
    world = (shaped * scale) @ turn.T
    lift = np.array(centre, dtype=float) + (np.zeros(3) if centred else np.array([0.0, scale[1] * (-floor - sink * 2), 0.0]))
    world = world + lift
    normals = np.zeros_like(world)
    for a, c2, d in tris:
        n = np.cross(world[c2] - world[a], world[d] - world[a])
        for k in (a, c2, d):
            normals[k] += n
    normals /= np.maximum(np.linalg.norm(normals, axis=1), 1e-9)[:, None]
    foot = lift[1] + scale[1] * floor if base_y is None else base_y
    height = max(scale[1] * 1.3, 1e-6)
    tint_a, tint_b = tone(strip, colours[0]), tone(strip, colours[1])
    moss_tint = tone(strip, MOSS)
    damp_tint = tone(strip, "#566238")
    vertex_tint = []
    for k, p in enumerate(world):
        up = normals[k][1]
        level = (p[1] - foot) / height
        band = 0.5 + 0.5 * math.sin(level * 9.0 + seed * 1.7 + 0.6 * noise3(shaped[k] * 2.0, seed + 5))
        tint = tint_a * (1 - band * 0.55) + tint_b * band * 0.55
        tint = tint * (1 - strata * (0.5 - band)) * (0.9 + 0.2 * r.random()) * 0.92
        green = moss * max(0.0, min(1.0, (up - moss_from) / 0.34)) * (0.72 + 0.4 * noise3(shaped[k] * 2.6, seed + 9))
        green = max(0.0, min(1.0, green))
        tint = tint * (1 - green) + moss_tint * green
        wet = damp * max(0.0, 1.0 - level / (0.26 + 0.1 * noise3(shaped[k] * 3.1, seed + 13)))
        tint = tint * (1 - wet) + damp_tint * wet
        vertex_tint.append(tint)
    s_lo, s_hi, s_n = b.layout[strip]
    strip_height = (s_hi - s_lo) / max(1, int(s_n)) * UNITS

    def uv(p, n):
        axis = int(np.argmax(np.abs(n)))
        u, v = (p[2], p[1]) if axis == 0 else (p[0], p[2]) if axis == 1 else (p[0], p[1])
        t = (v / strip_height) % 2.0
        return (u / UNITS + 7.0, b.vmap(strip, 0, t if t <= 1 else 2 - t))

    for a, c2, d in tris:
        face_n = np.cross(world[c2] - world[a], world[d] - world[a])
        length = np.linalg.norm(face_n)
        if length < 1e-12:
            continue
        face_n /= length
        if face_n[1] < -0.9 and max(world[a][1], world[c2][1], world[d][1]) < foot + 0.02:
            continue  # the underside is never seen
        corner_n = []
        for k in (a, c2, d):
            flat = flat_normal[k]
            # a cut face keeps its own crisp normal where the whole face lies on the cut; elsewhere the rock is soft
            corner_n.append(normals[k] * 0.3 + face_n * 0.7 if flat is not None else normals[k] * 0.62 + face_n * 0.38)
        b.poly([world[a], world[c2], world[d]], [uv(world[k], face_n) for k in (a, c2, d)], np.array([vertex_tint[k] for k in (a, c2, d)]), corner_n)


# ------------------------------------------------------------------------------------------------ the waterwheel
WHEEL_BANDS = ["1+"]
WHEEL_R, WHEEL_HALF = 0.95, 0.22
BUCKETS = 16


def build_wheel(b):
    """The wheel about its axle (the frame's x axis), centred on the origin: two felloe rims, eight spokes a side,
    a sole of boards and sixteen buckets, an octagonal hub with iron bands. The page turns it."""
    lod = b.lod
    b.at("1+")
    segs = 24 if lod == 0 else 16 if lod == 1 else 10
    b.push(rz=math.pi / 2)  # the frame's y axis now lies along the axle
    rim_in, rim_out, rim_t = WHEEL_R - 0.045, WHEEL_R + 0.04, 0.055
    felloe = lambda: [warm_wood(b, b.rng.choice(["#7d4f30", "#8a5a36", "#6f4629"]))] * 3
    for side in (-1, 1):
        y_out, y_in = side * (WHEEL_HALF + rim_t / 2), side * (WHEEL_HALF - rim_t / 2)
        tints = []
        while len(tints) < segs:  # a rim is six felloes: each takes a few segments and a tone of its own
            tints.extend(felloe()[: max(1, segs // 6)] * 2)
        tints = tints[:segs]
        annulus(b, y_out, rim_in, rim_out, segs, up=side > 0, tints=tints, sub=0)
        if lod < 2:
            annulus(b, y_in, rim_in, rim_out, segs, up=side < 0, tints=[t * 0.82 for t in tints], sub=1)
        lo, hi = min(y_out, y_in), max(y_out, y_in)
        b.ring(0, 0, rim_out, rim_out, lo, hi, "plank", 2, warm_wood(b, "#7d4f30"), segs=segs)
        b.ring(0, 0, rim_in, rim_in, lo, hi, "plank", 2, warm_wood(b, "#6b4228", 0.9), segs=segs, inward=True)
        if lod < 2:  # the inner ring that ties the spokes
            r0, r1 = 0.66, 0.73
            face = side * (WHEEL_HALF + 0.02)
            annulus(b, face, r0, r1, segs // 2, up=side > 0, tint=warm_wood(b, "#6b4228"), sub=1)
            b.ring(0, 0, r1, r1, min(face, face - side * 0.04), max(face, face - side * 0.04), "plank", 1, warm_wood(b, "#6b4228", 0.9), segs=segs // 2)
            b.ring(0, 0, r0, r0, min(face, face - side * 0.04), max(face, face - side * 0.04), "plank", 1, warm_wood(b, "#5a3a24", 0.9), segs=segs // 2, inward=True)
        spokes = 8 if lod < 2 else 4
        for k in range(spokes):
            ang = 2 * math.pi * k / spokes + 0.2
            direction = np.array([math.cos(ang), 0.0, math.sin(ang)])
            a = direction * 0.1 + np.array([0.0, side * WHEEL_HALF, 0.0])
            c = direction * (rim_in + 0.015) + np.array([0.0, side * WHEEL_HALF, 0.0])
            b.beam(a, c, 0.06, 0.045, dark_wood(b, 1.5), up=(0, 1, 0), chamfer=0, caps=False)
    # the paddles: boards across the rims, standing a little proud of them, that the stream pushes
    count = BUCKETS if lod < 2 else BUCKETS // 2
    for k in range(count):
        ang = 2 * math.pi * k / count + 0.1
        foot = np.array([math.cos(ang) * 0.72, 0.0, math.sin(ang) * 0.72])
        tip = np.array([math.cos(ang + 0.07) * (WHEEL_R + 0.11), 0.0, math.sin(ang + 0.07) * (WHEEL_R + 0.11)])
        axis = (tip - foot) / np.linalg.norm(tip - foot)
        up = np.cross(axis, np.array([0.0, 1.0, 0.0]))
        wet = 0.84 if k % 5 == 2 else 1.0  # a few boards are darker with damp
        b.beam(foot, tip, 2 * WHEEL_HALF + 0.1, 0.028, warm_wood(b, b.rng.choice(["#8f5f3a", "#9a6a40", "#7a5232"]), wet), strip="plank", up=up, chamfer=0, sub=k % 3)
    # the scoops: bamboo tubes lashed aslant to the rim on the house side; each lifts a little water and tips it into the flume
    scoops = (BUCKETS // 2) if lod < 2 else 0
    bamboo = tone("paint", "#9a9552")
    for k in range(scoops):
        ang = 2 * math.pi * (k + 0.5) / scoops + 0.1
        radial = np.array([math.cos(ang), 0.0, math.sin(ang)])
        tangent = np.array([-math.sin(ang), 0.0, math.cos(ang)])
        mouth = radial * (WHEEL_R + 0.06) + np.array([0.0, -(WHEEL_HALF + 0.2), 0.0]) + tangent * 0.1
        tail = radial * (WHEEL_R - 0.02) + np.array([0.0, -(WHEEL_HALF + 0.03), 0.0]) - tangent * 0.1
        tube(b, [tail, mouth], [0.05, 0.046], "paint", bamboo * b.jit(0.1), segs=6 if lod == 0 else 4, caps=True, cap_tint=bamboo * 0.35)
        if lod == 0:  # the lashing
            middle = (tail + mouth) / 2
            b.beam(middle - radial * 0.06, middle + radial * 0.06, 0.02, 0.105, tone("paint", "#6b5a3a"), strip="paint", up=tangent, chamfer=0, caps=False)
    # the hub: an octagonal drum bound in iron, the axle through it
    hub_segs = 8 if lod < 2 else 6
    hub = WHEEL_HALF + 0.07
    b.lathe(0, 0, [(0.085, -hub), (0.13, -hub + 0.03), (0.13, hub - 0.03), (0.085, hub)], "timber", dark_wood(b, 1.3), segs=hub_segs)
    b.disc(0, hub, 0, 0.085, "timber", dark_wood(b, 1.5), segs=hub_segs, up=True)
    b.disc(0, -hub, 0, 0.085, "timber", dark_wood(b, 1.5), segs=hub_segs, up=False)
    if lod < 2:
        for y in (-hub + 0.06, hub - 0.06):
            hoop(b, 0, 0, 0.13, y, 0.035, segs=hub_segs)
    b.pop()


# ------------------------------------------------------------------------------------------------ the wheel's works
WORKS_BANDS = ["1+", "2+"]
AXLE = (-3.12, 0.61, 0.3)       # the wheel's centre in house units
WALL_X = -2.6                    # the west wall
FLUME_FROM, FLUME_TO = (-2.76, 1.36, 0.42), (-2.86, 0.6, -1.78)   # from beside the wheel's top, where the scoops tip, to the tub
TUB = (-2.9, 0.0, -1.9)


def build_works(b):
    """In the frame of the house: the axle from the wall to a trestle in the stream, then the flume on its trestles
    and the cistern tub by the west corner."""
    lod = b.lod
    ax, ay, az = AXLE
    b.at("1+")
    outer = ax - 0.42
    # the axle, a bearing block on the wall and the cap of the trestle
    tube(b, [(WALL_X + 0.02, ay, az), (outer - 0.08, ay, az)], 0.05, "iron", 1.0, segs=8 if lod == 0 else 5, caps=lod < 2)
    b.box((WALL_X - 0.09, ay, az), (0.18, 0.26, 0.3), dark_wood(b, 1.2), chamfer=0.02)
    b.box((WALL_X - 0.09, ay - 0.2, az), (0.14, 0.14, 0.2), dark_wood(b), chamfer=0.015)
    if lod < 2:
        for dz in (-0.1, 0.1):
            b.box((WALL_X - 0.19, ay, az + dz), (0.03, 0.05, 0.03), 1.0, strip="iron", chamfer=0)
    # the trestle: two splayed legs footed in the stream bed, a cap that carries the bearing, a tie between them
    for sd in (-1, 1):
        b.beam((outer, ay + 0.02, az + sd * 0.07), (outer - 0.06, -0.62, az + sd * 0.42), 0.11, 0.11, dark_wood(b, 1.15), up=(1, 0, 0), chamfer=0.016)
        if lod < 2:
            b.box((outer - 0.055, -0.33, az + sd * 0.385), (0.16, 0.05, 0.16), mossy(tone("course", STONE_B), 0.35), strip="course", chamfer=0.01, sub=1)
    b.box((outer, ay + 0.05, az), (0.15, 0.13, 0.36), dark_wood(b, 1.25), chamfer=0.02)
    if lod < 2:
        b.beam((outer - 0.03, ay - 0.5, az - 0.26), (outer - 0.03, ay - 0.5, az + 0.26), 0.05, 0.08, dark_wood(b, 1.1), chamfer=0.008)
        hoop_y = ay
        b.push(outer + 0.085, hoop_y, az, rz=math.pi / 2)
        b.ring(0, 0, 0.075, 0.075, -0.012, 0.012, "iron", 0, 1.0, segs=8)
        b.pop()

    # ---- tier 2: the flume, a trough of three boards with water in it, on X trestles, down to the cistern tub
    b.at("2+")
    p0, p1 = np.array(FLUME_FROM), np.array(FLUME_TO)
    axis = (p1 - p0) / np.linalg.norm(p1 - p0)
    side = np.cross(np.array([0.0, 1.0, 0.0]), axis)
    side /= np.linalg.norm(side)
    up = np.cross(axis, side)
    start, end = p0 - axis * 0.12, p1 + axis * 0.1
    board = lambda: warm_wood(b, b.rng.choice(["#7a5232", "#86593a", "#6f4a2e"]))
    b.beam(start - up * 0.06, end - up * 0.06, 0.2, 0.024, board(), strip="plank", up=up, chamfer=0, sub=0)
    for sd in (-1, 1):
        b.beam(start + side * sd * 0.1, end + side * sd * 0.1, 0.022, 0.13, board(), strip="plank", up=up, chamfer=0, sub=1 + (sd > 0))
    water = tone("paint", "#8fc3cc")
    b.quad([start + side * 0.088 + up * 0.0, start - side * 0.088 + up * 0.0, end - side * 0.088, end + side * 0.088], "paint", water, ulen=0.02, v0=0.4, v1=0.6)
    if lod < 2:  # battens that tie the trough
        for t in (0.08, 0.36, 0.64, 0.92):
            p = start + (end - start) * t
            b.beam(p - side * 0.125 - up * 0.08, p + side * 0.125 - up * 0.08, 0.04, 0.024, dark_wood(b, 1.2), up=up, chamfer=0)
    for i in (1, 2, 3):
        t = i / 4
        p = p0 + (p1 - p0) * t
        foot = -0.04
        reach = (p[1] - 0.1 - foot) * 0.42
        for sd in (-1, 1):
            b.beam(p + side * sd * 0.14 - up * 0.09, np.array([p[0], foot, p[2]]) - side * sd * reach, 0.05, 0.05, dark_wood(b, 1.15), up=axis, chamfer=0.006 if lod == 0 else 0)
        if lod < 2:
            b.beam(p - side * 0.17 - up * 0.1, p + side * 0.17 - up * 0.1, 0.05, 0.04, dark_wood(b, 1.2), up=up, chamfer=0)
    # the tub: staves, two hoops, a lip, dark water
    tx, ty, tz = TUB
    tub_segs = 14 if lod == 0 else 10 if lod == 1 else 6
    stave = warm_wood(b, "#7a5232")
    b.lathe(tx, tz, [(0.2, ty), (0.235, ty + 0.2), (0.245, ty + 0.42)], "plank", stave, segs=tub_segs, sub=1)
    if lod < 2:
        b.ring(tx, tz, 0.225, 0.225, ty + 0.3, ty + 0.44, "plank", 2, stave * 0.7, segs=tub_segs, inward=True)
        annulus_at = ty + 0.44
        b.push(tx, 0, tz)
        annulus(b, annulus_at, 0.225, 0.25, tub_segs, up=True, tint=stave * 1.1, sub=0)
        b.pop()
        for y in (ty + 0.09, ty + 0.33):
            hoop(b, tx, tz, 0.2 + (y - ty) * 0.107, y, 0.028, segs=tub_segs)
    b.disc(tx, ty + 0.39, tz, 0.226, "paint", tone("paint", "#2c4a52"), segs=tub_segs)
    if lod < 2:  # a lily pad of spilled leaves on the water, and the ladle hooked on the rim
        b.disc(tx + 0.06, ty + 0.392, tz - 0.05, 0.06, "paint", tone("paint", "#5d8a3c"), segs=6)
        b.beam((tx + 0.25, ty + 0.46, tz + 0.02), (tx + 0.27, ty + 0.2, tz + 0.03), 0.018, 0.018, warm_wood(b, "#a0704c"), chamfer=0, caps=False)
        b.blob((tx + 0.275, ty + 0.17, tz + 0.03), 0.045, tone("paint", "#7d766e"), (1.0, 0.7, 1.0))


# ------------------------------------------------------------------------------------------------ along the stream
STREAM_BANDS = ["3+", "4+"]
STREAM_PIECES = [f"lantern{k}" for k in range(6)] + [f"lily{k}" for k in range(5)] + ["wheel2"]
WHEEL2_SCALE, WHEEL2_LIFT = 0.6, 0.6   # the second wheel is the first at 0.6, its axle 0.6 above the bank


def paper_lantern(b, seed, height=1.12):
    """A paper lantern on a leaning bamboo pole: its paper is on the glass strip, so the page's lamps light it."""
    lod = b.lod
    r = random.Random(seed)
    lean_x, lean_z = r.uniform(-0.05, 0.05), r.uniform(-0.05, 0.05)
    bamboo = tone("paint", r.choice(["#8a8a4a", "#7f8446", "#93895a"]))
    joints = 5 if lod == 0 else 3 if lod == 1 else 1
    pts = [(lean_x * k / joints, -0.08 + (height + 0.08) * k / joints, lean_z * k / joints) for k in range(joints + 1)]
    tube(b, pts, [0.026 - 0.006 * k / joints for k in range(joints + 1)], "paint", bamboo, segs=6 if lod == 0 else 4, caps=False)
    if lod == 0:
        for k in range(1, joints):
            x, y, z = pts[k]
            b.ring(x, z, 0.03 - 0.006 * k / joints, 0.03 - 0.006 * k / joints, y - 0.008, y + 0.008, "paint", 0, bamboo * 0.7, segs=6)
    top = np.array(pts[-1])
    arm = top + np.array([0.16, 0.02, 0.0])
    if lod < 2:
        b.beam(top - np.array([0.03, 0.03, 0.0]), arm, 0.02, 0.02, bamboo * 0.85, strip="paint", chamfer=0, caps=False)
        b.beam(arm, arm - np.array([0.0, 0.06, 0.0]), 0.006, 0.006, 1.0, strip="iron", chamfer=0, caps=False)
    hang = arm - np.array([0.0, 0.06, 0.0])
    segs = 8 if lod == 0 else 6 if lod == 1 else 4
    x, y, z = hang
    # the paper: a round lantern, ribbed by its uv, capped dark above and below
    profile = [(0.035, y - 0.2), (0.075, y - 0.16), (0.085, y - 0.1), (0.075, y - 0.04), (0.035, y)] if lod < 2 else [(0.05, y - 0.2), (0.085, y - 0.1), (0.05, y)]
    u_off = b.rand()
    for (r0, y0), (r1, y1) in zip(profile[:-1], profile[1:]):
        b.ring(x, z, r0, r1, y0, y1, "glass", 0, 1.0, segs=segs, u_off=u_off, v0=0.3, v1=0.7)
    cap = tone("timber", WOOD_DARK, 1.2)
    b.lathe(x, z, [(0.042, y - 0.22), (0.042, y - 0.2), (0.0, y - 0.2)], "timber", cap, segs=segs)
    b.lathe(x, z, [(0.042, y), (0.042, y + 0.016), (0.0, y + 0.016)], "timber", cap, segs=segs)
    b.disc(x, y - 0.22, z, 0.042, "timber", cap, segs=segs, up=False)
    if lod < 2:  # two cream paper bands, so that it reads as a paper lantern by day
        cream = tone("paint", "#eadfc4")
        for band_y, band_r in ((y - 0.152, 0.081), (y - 0.048, 0.081)):
            b.ring(x, z, band_r, band_r, band_y - 0.011, band_y + 0.011, "paint", 0, cream, segs=segs)
    if lod == 0:  # a tassel
        b.beam((x, y - 0.215, z), (x, y - 0.29, z), 0.012, 0.012, tone("paint", "#b23a2e"), strip="paint", chamfer=0, caps=False)


def lily(b, seed):
    """A lily pad with its notch, a second small pad, and a pink flower; the piece lies on the water."""
    lod = b.lod
    r = random.Random(seed)
    turn = r.uniform(0, 6.28)
    segs = 10 if lod == 0 else 7 if lod == 1 else 5
    v = b.vmap("paint", 0, 0.5)

    def pad(cx, cz, radius, spin, colour):
        tint = tone("paint", colour)
        for k in range(segs - 1):  # one segment is left out: the notch
            ta, tb = spin + 2 * math.pi * k / segs, spin + 2 * math.pi * (k + 1) / segs
            rim = tint * np.array([0.82, 0.9, 0.8])
            b.poly([(cx, 0.012, cz), (cx + math.cos(tb) * radius, 0.02, cz + math.sin(tb) * radius), (cx + math.cos(ta) * radius, 0.02, cz + math.sin(ta) * radius)],
                   [(0.3, v), (0.32, v), (0.34, v)], np.array([tint * 1.12, rim, rim]), [(0, 1, 0)] * 3)

    pad(0.0, 0.0, 0.13, turn, "#4f7433")
    if lod < 2:
        pad(0.17 * math.cos(turn + 2), 0.17 * math.sin(turn + 2), 0.075, turn + 1.0, "#5d8a3c")
    petals = 7 if lod == 0 else 5 if lod == 1 else 0
    fx, fz = 0.03 * math.cos(turn), 0.03 * math.sin(turn)
    pink, pale = tone("paint", "#d98aa6"), tone("paint", "#f3d3dc")
    for ring_k, (count, reach, rise) in enumerate(((petals, 0.058, 0.03), (max(0, petals - 2), 0.036, 0.055))):
        for k in range(count):
            ang = turn + 2 * math.pi * k / max(1, count) + ring_k * 0.4
            ca, sa = math.cos(ang), math.sin(ang)
            base_l = (fx + ca * 0.008 - sa * 0.016, 0.03, fz + sa * 0.008 + ca * 0.016)
            base_r = (fx + ca * 0.008 + sa * 0.016, 0.03, fz + sa * 0.008 - ca * 0.016)
            tip = (fx + ca * reach, 0.03 + rise, fz + sa * reach)
            b.both([base_r, base_l, tip], [(0.3, v), (0.32, v), (0.34, v)], np.array([pink, pink, pale]), back=0.85)
    if petals:
        b.blob((fx, 0.045, fz), 0.014, tone("paint", "#e9c23f"))


def build_stream(b):
    lod = b.lod
    b.at("3+")
    for k in range(4):
        b.at("3+", STREAM_PIECES.index(f"lantern{k}"))
        paper_lantern(b, 30 + k)
    for k in range(5):
        b.at("3+", STREAM_PIECES.index(f"lily{k}"))
        lily(b, 50 + k)
    for k in (4, 5):
        b.at("4+", STREAM_PIECES.index(f"lantern{k}"))
        paper_lantern(b, 30 + k)
    # the second wheel's frame: a trestle either side of it, footed on the bank and in the stream
    b.at("4+", STREAM_PIECES.index("wheel2"))
    half = WHEEL_HALF * WHEEL2_SCALE + 0.11
    for sd in (-1, 1):
        x = sd * half
        for lean in (-1, 1):
            b.beam((x, WHEEL2_LIFT + 0.02, lean * 0.05), (x + sd * 0.03, -0.5, lean * 0.36), 0.085, 0.085, dark_wood(b, 1.15), up=(1, 0, 0), chamfer=0.012)
        b.box((x, WHEEL2_LIFT + 0.04, 0.0), (0.11, 0.11, 0.27), dark_wood(b, 1.25), chamfer=0.016)
        if lod < 2:
            b.beam((x + sd * 0.012, WHEEL2_LIFT - 0.42, -0.2), (x + sd * 0.012, WHEEL2_LIFT - 0.42, 0.2), 0.04, 0.06, dark_wood(b, 1.1), chamfer=0)
    tube(b, [(-half - 0.06, WHEEL2_LIFT, 0.0), (half + 0.06, WHEEL2_LIFT, 0.0)], 0.032, "iron", 1.0, segs=6 if lod == 0 else 4, caps=lod < 2)


# ------------------------------------------------------------------------------------------------ the kitchen garden
# The frame: the garden's centre on the ground, x east, z south (the page's GARDEN: half sizes 1.9 x 1.5; flat ground).
GARDEN_BANDS = ["1-3", "0+", "1+", "2+", "3+", "4+"]
GX, GZ = 1.9, 1.5
GATE_Z, GATE_HALF = -0.2, 0.35           # the gap in the west side that Tomori walks through
BED_A = (-1.4, 1.65, -1.35, -0.5)        # x0, x1, z0, z1: the greens
BED_C = (-1.4, 1.65, 0.45, 1.12)         # the tall crops
ROW_Z = [-1.08, -0.61, 0.33, 0.8]        # greens, greens, pumpkins, tall crops (the walk runs between them at z = -0.14)
ROW_X = [-1.15 + 0.34 * i for i in range(8)]
SCARECROW = (1.2, 0.9)
POT = (-1.6, 0.5)                        # the clay pot of the flytrap at the last tier


def fence_runs():
    """The fence as runs of (start, end, spans): three whole sides and the west side either side of the gate."""
    return [
        ((-GX, -GZ), (GX, -GZ), 6), ((GX, -GZ), (GX, GZ), 5), ((GX, GZ), (-GX, GZ), 6),
        ((-GX, GZ), (-GX, GATE_Z + GATE_HALF), 3), ((-GX, GATE_Z - GATE_HALF), (-GX, -GZ), 2),
    ]


def fence_post(b, x, z, height=0.6, lean=(0.0, 0.0), width=0.075, tint=None):
    """A split post with a pointed, weathered top."""
    lod = b.lod
    tint = dark_wood(b, 1.25) if tint is None else tint
    top = (x + lean[0], height, z + lean[1])
    b.beam((x, -0.06, z), top, width, width, tint, up=(1, 0, 0), chamfer=0.012 if lod == 0 else 0, caps=False)
    if lod < 2:
        half = width / 2
        peak = (top[0], height + 0.05, top[2])
        ring = [(top[0] - half, height, top[2] - half), (top[0] + half, height, top[2] - half), (top[0] + half, height, top[2] + half), (top[0] - half, height, top[2] + half)]
        v = b.vmap("timber", 0, 0.5)
        for k in range(4):
            b.poly([ring[k], peak, ring[(k + 1) % 4]], [(0.2, v), (0.22, v), (0.24, v)], tint * 1.25)


def bed_frame(b, x0, x1, z0, z1, height=0.11):
    """A raised bed: four planks on edge, pegged at the corners."""
    lod = b.lod
    plank = lambda: warm_wood(b, b.rng.choice(["#a0704c", "#946545", "#8d6743"]))
    for z in (z0, z1):
        b.box(((x0 + x1) / 2, height / 2 - 0.01, z), (x1 - x0 + 0.05, height, 0.035), plank(), strip="plank", chamfer=0.006, sub=b.rng.randrange(3))
    for x in (x0, x1):
        b.box((x, height / 2 - 0.01, (z0 + z1) / 2), (0.035, height, z1 - z0 - 0.03), plank(), strip="plank", chamfer=0.006, sub=b.rng.randrange(3))
    if lod < 2:
        for x in (x0, x1):
            for z in (z0, z1):
                b.box((x + (0.03 if x == x0 else -0.03), height / 2 + 0.01, z + (0.03 if z == z0 else -0.03)), (0.04, height + 0.05, 0.04), dark_wood(b, 1.2), chamfer=0)


def soil(b, x0, x1, z0, z1, top=0.07, rows=3, colour="#4a3324"):
    """Tilled soil: ridges along x, a shade lighter on their crowns."""
    lod = b.lod
    v = b.vmap("paint", 0, 0.5)
    ridges = rows if lod < 2 else 1
    dark, light = tone("paint", colour) * 0.8, tone("paint", colour) * 1.18
    width = (z1 - z0) / ridges
    for k in range(ridges):
        za, zm, zb = z0 + width * k, z0 + width * (k + 0.5), z0 + width * (k + 1)
        for (zl, yl, cl), (zr, yr, cr) in (((za, top - 0.03, dark), (zm, top, light)), ((zm, top, light), (zb, top - 0.03, dark))):
            b.poly([(x0, yl, zl), (x0, yr, zr), (x1, yr, zr), (x1, yl, zl)], [(0.3, v), (0.3, v), (0.34, v), (0.34, v)], np.array([cl, cr, cr, cl]) * b.jit(0.05))


def scarecrow(b):
    """Pole and crossbar at every tier; a sack head under a straw hat and straw at the cuffs from tier 1;
    a patched blue coat for the first two tiers, a brown one after; a scarf and a bird at the last."""
    lod = b.lod
    x, z = SCARECROW
    straw = tone("paint", "#d6bd7d")
    b.at("0+")
    b.beam((x, -0.05, z), (x + 0.02, 1.06, z), 0.05, 0.05, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0.008 if lod == 0 else 0)
    b.beam((x - 0.33, 0.72, z), (x + 0.33, 0.74, z), 0.04, 0.04, dark_wood(b, 1.3), chamfer=0)
    b.at("1+")
    head_segs = 8 if lod == 0 else 6 if lod == 1 else 4
    sack_tint = tone("canvas", "#d9c79a")
    b.lathe(x + 0.02, z, [(0.05, 0.86), (0.1, 0.9), (0.105, 0.97), (0.08, 1.04), (0.0, 1.06)], "canvas", sack_tint, segs=head_segs)
    hat = tone("canvas", "#c9ad69")
    b.lathe(x + 0.02, z, [(0.21, 1.03), (0.1, 1.07), (0.05, 1.15), (0.0, 1.17)], "canvas", hat, segs=head_segs)
    if lod < 2:
        b.disc(x + 0.02, 1.03, z, 0.21, "canvas", hat * 0.7, segs=head_segs, up=False)
        stitch = tone("paint", "#3a2a1c")
        for sd in (-1, 1):  # stitched eyes and a crooked mouth, on the side that faces the gate (-x)
            ex, ey, ez = x + 0.02 - 0.104, 0.965, z + sd * 0.035
            for da, dc in (((-0.014, -0.014), (0.014, 0.014)), ((-0.014, 0.014), (0.014, -0.014))):
                b.beam((ex, ey + da[0], ez + da[1]), (ex, ey + dc[0], ez + dc[1]), 0.006, 0.006, stitch, strip="paint", chamfer=0, caps=False)
        b.beam((x - 0.082, 0.915, z - 0.04), (x - 0.084, 0.905, z + 0.04), 0.006, 0.006, stitch, strip="paint", chamfer=0, caps=False)
        for sd in (-1, 1):  # straw at the cuffs and the neck
            for k in range(4 if lod == 0 else 2):
                b.beam((x + sd * 0.3, 0.73, z), (x + sd * (0.38 + b.rand(0, 0.04)), 0.73 + b.rand(-0.07, 0.05), z + b.rand(-0.05, 0.05)), 0.012, 0.012, straw * b.jit(0.1), strip="paint", chamfer=0, caps=False)
        for k in range(5 if lod == 0 else 3):
            ang = 2 * math.pi * k / 5
            b.beam((x + 0.02, 0.87, z), (x + 0.02 + math.cos(ang) * 0.09, 0.82, z + math.sin(ang) * 0.09), 0.012, 0.012, straw * b.jit(0.1), strip="paint", chamfer=0, caps=False)

    def coat(colour, patch):
        cloth = tone("canvas", colour)
        # the tunic hangs from the crossbar: wide at the shoulders, a ragged hem
        b.box((x + 0.01, 0.6, z), (0.3, 0.34, 0.11), cloth, strip="canvas", chamfer=0.02)
        for sd in (-1, 1):
            b.box((x + sd * 0.21, 0.72, z), (0.2, 0.09, 0.09), cloth * 0.92, strip="canvas", chamfer=0.015)
        if lod < 2:
            b.box((x - 0.06, 0.56, z - 0.058), (0.09, 0.1, 0.012), tone("canvas", patch), strip="canvas", chamfer=0, tilt=0.0)
            b.box((x + 0.07, 0.66, z + 0.058), (0.07, 0.07, 0.012), tone("canvas", patch) * 0.9, strip="canvas", chamfer=0)

    b.at("1-3")
    coat("#3f5f87", "#c9b48a")
    b.at("3+")
    coat("#8a4f3b", "#c9a85a")
    b.at("4+")
    scarf = tone("canvas", "#b23a2e")
    b.box((x + 0.02, 0.83, z), (0.2, 0.05, 0.2), scarf, strip="canvas", chamfer=0.015)
    b.box((x - 0.07, 0.7, z - 0.07), (0.05, 0.24, 0.03), scarf * 0.9, strip="canvas", chamfer=0.008)
    if lod < 2:  # a sparrow on the arm
        bx, by, bz = x + 0.27, 0.8, z
        b.blob((bx, by, bz), 0.045, tone("paint", "#8a6248"), (1.0, 0.85, 1.25))
        b.blob((bx, by + 0.045, bz + 0.035), 0.03, tone("paint", "#6a4a36"))
        v = b.vmap("paint", 0, 0.5)
        b.poly([(bx - 0.008, by + 0.045, bz + 0.062), (bx + 0.008, by + 0.045, bz + 0.062), (bx, by + 0.04, bz + 0.085)], [(0.3, v), (0.32, v), (0.34, v)], tone("paint", "#e0a838"))
        b.both([(bx - 0.02, by + 0.01, bz - 0.04), (bx + 0.02, by + 0.01, bz - 0.04), (bx, by + 0.03, bz - 0.1)], [(0.3, v), (0.32, v), (0.34, v)], tone("paint", "#5a4030"))


def build_garden(b):
    lod = b.lod
    # ---- tier 1: the fence with its little gate, the first bed, tilled rows
    b.at("1+")
    rail = lambda: warm_wood(b, b.rng.choice(["#8d6743", "#96704a", "#7f5c3c"]))
    for (xa, za), (xb, zb), spans in fence_runs():
        for k in range(spans + 1):
            t = k / spans
            fence_post(b, xa + (xb - xa) * t, za + (zb - za) * t, height=b.rand(0.56, 0.64), lean=(b.rand(-0.02, 0.02), b.rand(-0.02, 0.02)))
        for k in range(spans):
            t0, t1 = k / spans, (k + 1) / spans
            p0, p1 = np.array([xa + (xb - xa) * t0, 0.0, za + (zb - za) * t0]), np.array([xa + (xb - xa) * t1, 0.0, za + (zb - za) * t1])
            for h in ((0.2, 0.43) if lod < 2 else (0.32,)):
                dip = np.array([0.0, h + b.rand(-0.012, 0.012), 0.0])
                b.beam(p0 + dip, p1 + np.array([0.0, h + b.rand(-0.012, 0.012), 0.0]), 0.032, 0.05 if lod < 2 else 0.2, rail(), strip="plank", chamfer=0, caps=False, sub=b.rng.randrange(3))
    # the gate: a low leaf of three pickets on two rails, swung open against the fence inside
    hinge = np.array([-GX, 0.0, GATE_Z + GATE_HALF])
    swing = np.array([0.3, 0.0, 0.954])  # it stands open, a little off the fence
    if lod < 2:
        for h in (0.18, 0.4):
            b.beam(hinge + np.array([0.05, h, 0.03]), hinge + swing * 0.62 + np.array([0.05, h, 0.03]), 0.028, 0.045, rail(), strip="plank", chamfer=0)
        for k in range(4):
            foot = hinge + swing * (0.06 + 0.17 * k) + np.array([0.07, 0.06, 0.03])
            b.beam(foot, foot + np.array([0.0, 0.44 + 0.03 * (k % 2), 0.0]), 0.05, 0.02, warm_wood(b, "#a0704c"), strip="plank", up=(1, 0, 0), chamfer=0)
        b.beam(hinge + np.array([0.085, 0.19, 0.03]), hinge + swing * 0.6 + np.array([0.085, 0.4, 0.03]), 0.026, 0.02, rail(), strip="plank", chamfer=0, caps=False)
    bed_frame(b, *BED_A)
    soil(b, BED_A[0] + 0.02, BED_A[1] - 0.02, BED_A[2] + 0.02, BED_A[3] - 0.02, top=0.085, rows=2)
    soil(b, BED_C[0] + 0.02, BED_C[1] - 0.02, 0.14, BED_C[3] - 0.02, top=0.05, rows=3, colour="#553a28")
    if lod < 2:  # a hoe against the fence and a pail by the gate
        b.beam((0.95, 0.0, -1.4), (0.9, 0.92, -1.47), 0.024, 0.024, warm_wood(b, "#a0704c"), chamfer=0)
        b.box((0.95, 0.03, -1.38), (0.13, 0.06, 0.03), tone("paint", "#7d766e"), strip="paint", chamfer=0)
        px, pz = -1.62, -0.95
        b.lathe(px, pz, [(0.06, 0.0), (0.085, 0.16), (0.09, 0.165)], "paint", tone("paint", "#8a8f8a"), segs=8 if lod == 0 else 5)
        b.disc(px, 0.13, pz, 0.078, "paint", tone("paint", "#2c4a52"), segs=8 if lod == 0 else 5)

    # ---- tier 2: the third bed framed, a sack of charmed feed and a row of markers
    b.at("2+")
    bed_frame(b, BED_C[0], BED_C[1], 0.12, BED_C[3])
    sack(b, (1.78, 0.0, -0.95), radius=0.1, height=0.3, hex_colour="#cdb98a")  # in the strip east of the beds, clear of where Tomori stands to harvest
    if lod < 2:
        for i in (0, 3, 6):
            x = ROW_X[i] - 0.17
            b.beam((x, 0.0, BED_C[3] - 0.05), (x, 0.2, BED_C[3] - 0.05), 0.012, 0.012, warm_wood(b, "#a0704c"), chamfer=0, caps=False)
            b.box((x, 0.2, BED_C[3] - 0.05), (0.07, 0.05, 0.008), tone("paint", "#e8dcc0"), strip="paint", chamfer=0)

    # ---- tier 3: willow wattle woven between the posts, a basket for the harvest
    b.at("3+")
    willow = lambda: tone("paint", b.rng.choice(["#8a6a45", "#7a5a3a", "#96744c"])) * b.jit(0.08)
    if lod < 2:
        # a low skirt of wattle under the bottom rail: withies woven in front of and behind two thin stakes a span
        for (xa, za), (xb, zb), spans in fence_runs():
            along = np.array([xb - xa, 0.0, zb - za])
            length = np.linalg.norm(along)
            along /= length
            across = np.array([-along[2], 0.0, along[0]])
            step = length / spans
            for k in range(spans):
                origin = np.array([xa, 0.0, za]) + along * step * k
                rows = (0.035, 0.085, 0.135) if lod == 0 else (0.085,)
                for row, h in enumerate(rows):
                    sign = 1 if row % 2 else -1
                    pts = [origin + along * (step * j / 3) + across * (0.018 * sign * (1 if j % 2 else -1)) + np.array([0.0, h, 0.0]) for j in range(4)]
                    for a, c in zip(pts[:-1], pts[1:]):
                        b.beam(a, c, 0.012, 0.045 if lod == 0 else 0.15, willow(), strip="paint", chamfer=0, caps=False)
                if lod == 0:
                    for j in (1, 2):
                        foot = origin + along * (step * j / 3)
                        b.beam(foot, foot + np.array([0.0, 0.19, 0.0]), 0.016, 0.016, dark_wood(b, 1.4), chamfer=0, caps=False)
        bx, bz = 1.76, 0.66
        b.lathe(bx, bz, [(0.1, 0.0), (0.14, 0.1), (0.15, 0.17)], "canvas", tone("canvas", "#a8834f"), segs=8 if lod == 0 else 5)
        b.disc(bx, 0.12, bz, 0.135, "paint", tone("paint", "#5a3e2a"), segs=8 if lod == 0 else 5)
        for k in range(3):
            b.blob((bx + 0.05 * math.cos(k * 2.1), 0.15, bz + 0.05 * math.sin(k * 2.1)), 0.05, tone("paint", ["#d8742a", "#86ad58", "#c9463a"][k]))

    # ---- tier 4: the rose arch over the gate and the clay pot
    b.at("4+")
    arch_y, arch_half = 1.93, 0.45
    post = lambda: dark_wood(b, 1.2)
    for sd in (-1, 1):
        b.beam((-GX, -0.06, GATE_Z + sd * arch_half), (-GX, arch_y, GATE_Z + sd * arch_half), 0.1, 0.1, post(), up=(1, 0, 0), chamfer=0.014)
        if lod < 2:
            b.box((-GX, 0.04, GATE_Z + sd * arch_half), (0.15, 0.1, 0.15), post(), chamfer=0.01)
    steps = 10 if lod == 0 else 6 if lod == 1 else 3
    arch = [(-GX, arch_y + math.sin(math.pi * k / steps) * 0.47, GATE_Z - arch_half + 2 * arch_half * k / steps) for k in range(steps + 1)]
    tube(b, arch, 0.05, "timber", dark_wood(b, 1.2), segs=6 if lod == 0 else 4, caps=False)
    if lod < 2:
        tube(b, [(p[0], p[1] - 0.16, p[2] * 0.92 + GATE_Z * 0.08) for p in arch], 0.022, "timber", dark_wood(b, 1.3), segs=4, caps=False)
        for sd in (-1, 1):
            vine(b, (-GX, 0.1, GATE_Z + sd * arch_half), (-GX, arch_y, GATE_Z + sd * arch_half), turns=1.6, radius=0.085, blossoms=("#e88aa8", "#f3c9d6"), count=16 if lod == 0 else 8)
        rose = lambda: paint(b.rng.choice(["#e88aa8", "#f3c9d6", "#d96a8c"]))
        for k in range(steps + 1):  # the arch is thick with leaves and roses
            p = np.array(arch[k])
            b.blob(tuple(p + np.array([b.rand(-0.03, 0.03), 0.045, 0.0])), 0.085, paint(b.rng.choice(LEAVES)), (1.0, 0.6, 1.15))
            if lod == 0:
                b.blob(tuple(p + np.array([b.rand(-0.05, 0.05), -0.05, b.rand(-0.03, 0.03)])), 0.06, paint(b.rng.choice(LEAVES)) * 0.85, (1.0, 0.6, 1.1))
                leaf(b, tuple(p + np.array([0.0, 0.06, 0.0])), b.rand(0, 6.28), 0.1, paint(b.rng.choice(LEAVES)), droop=0.7)
            b.blob(tuple(p + np.array([b.rand(-0.07, 0.07), 0.095, b.rand(-0.03, 0.03)])), 0.042, rose())
            if k % 2 == 0:
                b.blob(tuple(p + np.array([b.rand(-0.08, 0.08), 0.0, b.rand(-0.05, 0.05)])), 0.034, rose())
        for sd in (-1, 1):  # and roses climb the posts
            for k in range(4 if lod == 0 else 2):
                y = 1.05 + 0.26 * k * (1 if lod == 0 else 2)
                z = GATE_Z + sd * arch_half
                b.blob((-GX - 0.05, y, z + b.rand(-0.03, 0.03)), 0.075, paint(b.rng.choice(LEAVES)), (0.8, 0.9, 1.0))
                b.blob((-GX - 0.09, y + 0.07, z + b.rand(-0.04, 0.04)), 0.036, rose())
    else:
        for k in range(steps + 1):
            b.blob((arch[k][0], arch[k][1] + 0.05, arch[k][2]), 0.08, paint("#5d8a3c"), (1.0, 0.6, 1.0))
    px, pz = POT
    pot_segs = 10 if lod == 0 else 6 if lod == 1 else 4
    b.lathe(px, pz, [(0.09, 0.0), (0.135, 0.15), (0.15, 0.17), (0.15, 0.2)], "paint", tone("paint", "#b8643a"), segs=pot_segs)
    b.disc(px, 0.185, pz, 0.14, "paint", tone("paint", "#4a3322"), segs=pot_segs)
    scarecrow(b)


# ------------------------------------------------------------------------------------------------ the crops, by season
# One mesh, drawn one season at a time: its "tiers" are the page's season index (0 spring, 1 summer, 2 autumn, 3 winter).
CROP_BANDS = ["0-1", "1-2", "2-3", "3-4"]


def frond(b, base, angle, length, colour, lift=0.5, width=0.3, fold=0.25):
    """A leaf of two faces folded along its midrib, seen from both sides: wider and stiffer than house.py's leaf."""
    ca, sa = math.cos(angle), math.sin(angle)
    base = np.array(base, dtype=float)
    out, side = np.array([ca, 0.0, sa]), np.array([-sa, 0.0, ca])
    mid = base + out * length * 0.55 + np.array([0.0, length * lift, 0.0])
    tip = base + out * length + np.array([0.0, length * lift * 0.55, 0.0])
    half = side * length * width
    v = b.vmap("paint", 0, 0.5)
    dark = np.asarray(colour, dtype=float) * 0.78
    for sd in (-1, 1):
        edge = mid + half * sd + np.array([0.0, length * fold, 0.0])
        pts = [base, edge, tip] if sd > 0 else [base, tip, edge]
        b.both(pts, [(0.3, v), (0.32, v), (0.34, v)], np.array([dark, colour, colour]) if sd > 0 else np.array([dark, colour, colour]), back=0.8)


def cabbage(b, x, z, size, colours):
    """A head of greens: a round heart in a rosette of broad leaves. From far away it is a low green mound of the same size."""
    lod = b.lod
    heart = tone("paint", colours[1])
    if lod == 2:
        b.blob((x, size * 0.5, z), size, tone("paint", colours[0]) * 1.1, (1.25, 0.6, 1.25))
        return
    b.blob((x, size * 0.6, z), size * 0.7, heart, (1.0, 0.85, 1.0))
    for k in range(7 if lod == 0 else 5):
        ang = 2 * math.pi * k / (7 if lod == 0 else 5) + b.rand(-0.2, 0.2)
        frond(b, (x, 0.02, z), ang, size * b.rand(1.35, 1.6), tone("paint", colours[0]) * b.jit(0.12), lift=0.4, width=0.62, fold=0.14)


def tuft(b, x, z, height, colour, count, spread=0.6):
    """Thin leaves fanning from one point (carrot tops, onions, seedlings); from far away a small green tussock."""
    if b.lod == 2:
        b.blob((x, height * 0.45, z), height * 0.55, tone("paint", colour), (1.0, 0.9, 1.0))
        return
    for k in range(count):
        ang = 2 * math.pi * k / count + b.rand(-0.3, 0.3)
        frond(b, (x, 0.0, z), ang, height * b.rand(0.8, 1.1), tone("paint", colour) * b.jit(0.12), lift=1.6 / spread * 0.5, width=0.16, fold=0.02)


def stalk(b, x, z, height, colour, leaves, cob=None, tassel=None, lean=None):
    """A tall stalk (maize, sunflower stem, bean pole) with arching leaves."""
    lod = b.lod
    lean = lean or (b.rand(-0.04, 0.04), b.rand(-0.04, 0.04))
    top = (x + lean[0], height, z + lean[1])
    green = tone("paint", colour)
    b.beam((x, 0.0, z), top, 0.024, 0.024, green * 0.9, strip="paint", chamfer=0, caps=False)
    for k in range(leaves if lod < 2 else 0):
        t = (k + 1) / (leaves + 1)
        ang = k * 2.4 + b.rand(-0.3, 0.3)
        frond(b, (x + lean[0] * t, height * t, z + lean[1] * t), ang, height * b.rand(0.34, 0.46), green * b.jit(0.12), lift=0.25, width=0.16, fold=0.06)
    if cob and lod < 2:
        b.blob((x + lean[0] * 0.6 + 0.03, height * 0.58, z + lean[1] * 0.6), 0.036, tone("paint", cob), (0.85, 1.9, 0.85))
    if tassel:
        b.blob(top, 0.03 if lod < 2 else 0.05, tone("paint", tassel), (1.0, 1.5, 1.0))
    if lod == 2 and leaves:  # from far away the leaves are one soft mass round the stalk
        b.blob((x + lean[0] * 0.5, height * 0.52, z + lean[1] * 0.5), height * 0.24, green, (1.0, 1.5, 1.0))


# A1: the plants of a row are not all one size. Along the eight places of a row they come in clumps of two or three, about 15 % larger
# or smaller than the row's measure, and each row starts the pattern at another place, so two rows never rise and fall together.
# The places themselves do not move: the rows can still be counted.
CLUMP = (1.13, 1.10, 0.90, 0.86, 1.02, 1.15, 0.93, 0.88)


def clump(i, row):
    return CLUMP[(i + (0, 3, 5)[row]) % len(CLUMP)]


def build_crops(b):
    lod = b.lod
    back, mid, front = ROW_Z[0], ROW_Z[1], ROW_Z[3]
    vine_z = ROW_Z[2]
    straw = "#d6c48a"

    def pumpkin_vine(colour, leaves):
        """Leaves and a trailing stem between the page's pumpkins (which sit at the even places of the row)."""
        green = tone("paint", colour)
        if lod < 2:
            tube(b, [(ROW_X[0] - 0.1, 0.03, vine_z + 0.05 * math.sin(k * 1.3)) if k == 0 else (ROW_X[0] - 0.1 + 0.36 * k, 0.03, vine_z + 0.06 * math.sin(k * 1.3)) for k in range(8)], 0.012, "paint", green * 0.7, segs=3, caps=False)
        for i in range(8):
            if i % 2 == 0 and lod == 2:
                continue
            for k in range(leaves if i % 2 else 1):
                frond(b, (ROW_X[i] + b.rand(-0.08, 0.08), 0.03, vine_z + b.rand(-0.1, 0.1)), b.rand(0, 6.28), b.rand(0.13, 0.19), green * b.jit(0.12), lift=0.35, width=0.55, fold=0.05)

    # ---- spring: seedlings in every row, pea sticks with the first shoots, blossom on the vine
    b.at("0-1")
    for i, x in enumerate(ROW_X):
        tuft(b, x, back, 0.09 * clump(i, 0), "#86ad58", 4 if lod < 2 else 3)
        tuft(b, x, mid, 0.07 * clump(i, 1), "#9bc06a", 3)
        height = b.rand(0.42, 0.5)
        stalk(b, x, front, height, "#a08a5a", 0)
        if lod < 2:
            for k in range(3):
                frond(b, (x, 0.05 + 0.1 * k, front), k * 2.2 + i, 0.1, tone("paint", "#7fb04f") * b.jit(0.1), lift=0.5, width=0.4, fold=0.05)
    pumpkin_vine("#7fae52", 1)
    if lod < 2:
        for i in (1, 3, 5, 7):
            flower(b, (ROW_X[i], 0.07, vine_z), 0.035, paint("#f2c63f"))

    # ---- summer: full heads of cabbage, feathery carrot tops, beans in flower on their poles, broad vine leaves
    b.at("1-2")
    for i, x in enumerate(ROW_X):
        cabbage(b, x, back, b.rand(0.125, 0.15) * clump(i, 0), ("#5f8f3c", "#93c25e"))
        tuft(b, x, mid, 0.2 * clump(i, 1), "#4f8a3a", 6 if lod == 0 else 4 if lod == 1 else 3, spread=0.8)
        if lod < 2:
            b.blob((x, 0.012, mid), 0.022, tone("paint", "#e07a2a"), (1.0, 0.8, 1.0))
        height = b.rand(0.58, 0.72) * clump(i, 2)
        stalk(b, x, front, height, "#5d8a3c", 5 if lod == 0 else 3)
        if lod < 2:
            for k in range(3):
                flower(b, (x + b.rand(-0.06, 0.06), height * b.rand(0.45, 0.95), front + b.rand(-0.06, 0.06)), 0.026, paint("#d84a33"))
    pumpkin_vine("#55803a", 3 if lod == 0 else 2)

    # ---- autumn: maize gone gold with ripe cobs, the cabbages tight and blue-green, turnip tops, the vine yellowing
    b.at("2-3")
    for i, x in enumerate(ROW_X):
        cabbage(b, x, back, b.rand(0.13, 0.155) * clump(i, 0), ("#5d8a4c", "#a3c880"))
        tuft(b, x, mid, 0.16 * clump(i, 1), "#6f9a44", 5 if lod == 0 else 4 if lod == 1 else 3, spread=0.9)
        if lod < 2:
            b.blob((x, 0.02, mid), 0.034, tone("paint", "#c9a0c0"), (1.0, 0.75, 1.0))
        stalk(b, x, front, b.rand(0.6, 0.78) * clump(i, 2), "#b3a548", 5 if lod == 0 else 3, cob="#e3b93c", tassel="#c98f3a")
    pumpkin_vine("#8a8f3a", 3 if lod == 0 else 2)

    # ---- winter: straw mulch on the beds, kale standing through the snow, bound maize shocks, the vine cut back
    b.at("3-4")
    v = b.vmap("paint", 0, 0.5)
    for row_z in (back, mid):
        for i, x in enumerate(ROW_X):
            if lod < 2:
                b.blob((x, 0.02, row_z), 0.1, tone("paint", straw) * b.jit(0.1), (1.25, 0.28, 1.0))
            if row_z == back:
                tuft(b, x, row_z, 0.17, "#3f6a4a", 5 if lod == 0 else 3, spread=1.1)
    for i in (0, 2, 5, 7):  # four shocks of dry stalks tied at the waist
        x = ROW_X[i] + 0.1
        dry = tone("paint", "#c2a35a")
        for k in range(6 if lod == 0 else 4 if lod == 1 else 3):
            ang = 2 * math.pi * k / (6 if lod == 0 else 4 if lod == 1 else 3)
            b.beam((x + math.cos(ang) * 0.12, 0.0, front + math.sin(ang) * 0.12), (x - math.cos(ang) * 0.05, 0.62 + b.rand(-0.05, 0.05), front - math.sin(ang) * 0.05), 0.022, 0.022, dry * b.jit(0.12), strip="paint", chamfer=0, caps=False)
        if lod < 2:
            b.ring(x, front, 0.055, 0.055, 0.36, 0.385, "paint", 0, tone("paint", "#7a5a3a"), segs=6)
    if lod < 2:
        for i in (1, 3, 5, 7):
            b.blob((ROW_X[i], 0.02, vine_z), 0.09, tone("paint", straw) * b.jit(0.1), (1.2, 0.25, 1.0))


# ------------------------------------------------------------------------------------------------ shapes the page repeats
SHAPE_BANDS = ["0+"]
LAMP_BANDS = ["1+", "4+"]


def boulder(seed, squash=(1.0, 1.0, 1.0), cuts=5, lumps=0.22, face=0.0):
    """A boulder about its own centre, radius about one: the page scales, turns and sinks it as it did the old ball.
    Besides its random cuts it has one broad face split off towards `face` (an angle about y): too steep for moss, so it
    stays bare stone from the ground up and gives the boulder a side that is read at a glance."""
    def build(b):
        b.at("0+")
        split = ((math.cos(face) * 0.96, 0.16, math.sin(face) * 0.96), 0.5)
        rock(b, (0, 0, 0), squash, seed, cuts=cuts, lumps=lumps, centred=True, floor=-0.7, moss=0.95, damp=0.75, base_y=-0.45, strata=0.24, moss_from=0.22, cut_depth=(0.64, 0.84),
             faces=(split,))
    return build


def build_pebble(b):
    """A smooth river stone, radius one; the page flattens and tumbles it, so it carries no moss."""
    b.at("0+")
    rock(b, (0, 0, 0), (1.0, 1.0, 1.0), 61, cuts=3, lumps=0.14, centred=True, floor=-2.0, moss=0.0, damp=0.0, strata=0.05,
         frequency=2 if b.lod == 0 else 1, colours=("#a39a8c", "#8f8880"))


def build_mushroom(b):
    """A toadstool one unit to the middle of its cap (the page scales it to 0.05-0.11): a bent stem with a skirt,
    a domed cap whose colour and glow are the page's (its uv says "cap"), pale spots and gills that are not."""
    lod = b.lod
    b.at("0+")
    segs = 8 if lod == 0 else 6 if lod == 1 else 4
    cream = tone("paint", "#efe6d6")
    bend = lambda t: (0.16 * math.sin(t * 1.4), 0.0)
    rings = 4 if lod == 0 else 2 if lod == 1 else 1
    pts = [(bend(k / rings)[0], -0.08 + 1.2 * k / rings, 0.0) for k in range(rings + 1)]
    tube(b, pts, [0.3 - 0.1 * k / rings for k in range(rings + 1)], "paint", cream, segs=segs, caps=False)
    cx = bend(1.0)[0]
    if lod == 0:
        b.ring(cx - 0.02, 0, 0.34, 0.2, 0.74, 0.86, "paint", 0, cream * 0.9, segs=segs)
    # the cap: on the glass strip of the sheet only so that the page's own material can tell cap from stem by uv
    cap = [(1.0, 1.02), (0.96, 1.2), (0.74, 1.45), (0.4, 1.62), (0.0, 1.68)] if lod < 2 else [(1.0, 1.05), (0.7, 1.45), (0.0, 1.68)]
    cap_segs = 10 if lod == 0 else 7 if lod == 1 else 5
    v_cap = b.vmap("glass", 0, 0.5)

    def dome(radius, y, ang):
        # a point of the cap and its normal: the cap is close to half an egg, so its normals are an egg's and it shades round
        normal = np.array([math.cos(ang) * radius / 1.0, (y - 0.95) / 0.55, math.sin(ang) * radius / 1.0])
        return np.array([cx + math.cos(ang) * radius, y, math.sin(ang) * radius]), normal / np.linalg.norm(normal)

    for (r0, y0), (r1, y1) in zip(cap[:-1], cap[1:]):
        for k in range(cap_segs):
            ta, tb = 2 * math.pi * k / cap_segs, 2 * math.pi * (k + 1) / cap_segs
            corners = [dome(r0, y0, tb), dome(r0, y0, ta), dome(r1, y1, ta), dome(r1, y1, tb)]
            if r1 == 0.0:
                corners = corners[:3]
            b.poly([p for p, _ in corners], [(0.3 + 0.01 * i, v_cap) for i in range(len(corners))], 1.0, [n for _, n in corners])
    b.disc(cx, 1.02, 0, 1.0, "paint", cream * 0.72, segs=segs, up=False)
    if lod < 2:
        spots = [(0.55, 0.4, 0.14), (-0.5, 0.2, 0.12), (0.05, -0.62, 0.13), (-0.2, 0.66, 0.1), (0.1, 0.05, 0.12)][: 5 if lod == 0 else 3]
        v = b.vmap("paint", 0, 0.5)
        for sx, sz, radius in spots:
            reach = math.hypot(sx, sz)
            dome = [(0.0, 1.68), (0.4, 1.62), (0.74, 1.45), (0.96, 1.2), (1.0, 1.02)]
            (ra, ya), (rb, yb) = next(pair for pair in zip(dome[:-1], dome[1:]) if pair[0][0] <= reach <= pair[1][0])
            radial, rise = ya - yb, rb - ra  # the dome's outward normal there, in (radial, y)
            normal = np.array([sx / reach * radial, rise, sz / reach * radial]) if reach > 0.25 else np.array([0.0, 1.0, 0.0])
            normal /= np.linalg.norm(normal)
            sy = ya + (yb - ya) * (reach - ra) / (rb - ra)
            side = np.cross(normal, np.array([0.0, 0.0, 1.0]) if abs(normal[2]) < 0.9 else np.array([1.0, 0.0, 0.0]))
            side /= np.linalg.norm(side)
            other = np.cross(normal, side)
            centre = np.array([cx + sx, sy, sz]) + normal * 0.035
            ring = [centre + (side * math.cos(a) + other * math.sin(a)) * radius for a in (0, 1.57, 3.14, 4.71)]
            b.poly(ring, [(0.3, v), (0.32, v), (0.34, v), (0.32, v)], cream * 1.15, [normal] * 4)


def build_lamp(b):
    """A path lamp, its foot on the ground at the origin: a stone plinth, a turned iron post, a cage under a pointed roof
    with a pale crystal in it (the page lays its glowing one over that), and from tier 4 a basket of flowers on an arm."""
    lod = b.lod
    b.at("1+")
    segs = 8 if lod == 0 else 5 if lod == 1 else 4
    if lod < 2:
        b.lathe(0, 0, [(0.11, -0.04), (0.11, 0.05), (0.085, 0.075), (0.0, 0.075)], "course", mossy(tone("course", STONE_B), 0.25), segs=segs, sub=1)
    post = [(0.05, 0.05), (0.036, 0.16), (0.03, 0.55), (0.036, 0.9), (0.03, 0.97)] if lod < 2 else [(0.05, 0.0), (0.03, 0.97)]
    b.lathe(0, 0, post, "iron", 1.0, segs=segs)
    if lod == 0:
        for y in (0.2, 0.86):
            b.ring(0, 0, 0.046, 0.046, y - 0.014, y + 0.014, "iron", 0, 1.15, segs=segs)
    # the cage: a floor plate, four corner bars, a roof with eaves and a finial
    b.box((0, 0.985, 0), (0.17, 0.02, 0.17), 1.0, strip="iron", chamfer=0)
    if lod < 2:
        for k in range(4):
            ang = math.pi / 4 + math.pi / 2 * k
            x, z = math.cos(ang) * 0.092, math.sin(ang) * 0.092
            b.beam((x, 0.99, z), (x, 1.2, z), 0.014, 0.014, 1.0, strip="iron", chamfer=0, caps=False)
    b.push(ry=math.pi / 4)
    b.lathe(0, 0, [(0.15, 1.2), (0.06, 1.3), (0.0, 1.33)] if lod < 2 else [(0.15, 1.2), (0.0, 1.33)], "iron", 1.0, segs=4)
    b.disc(0, 1.2, 0, 0.15, "iron", 0.8, segs=4, up=False)
    b.pop()
    if lod == 0:
        b.blob((0, 1.345, 0), 0.02, tone("paint", "#3a3330"))
    crystal = tone("paint", "#e9e2cf")
    v = b.vmap("paint", 0, 0.5)
    top, bottom, waist = (0, 1.165, 0), (0, 1.015, 0), 0.036
    ring = [(waist, 1.09, 0), (0, 1.09, waist), (-waist, 1.09, 0), (0, 1.09, -waist)]
    for k in range(4):
        a, c = ring[k], ring[(k + 1) % 4]
        b.poly([a, top, c], [(0.3, v), (0.32, v), (0.34, v)], crystal)
        b.poly([c, bottom, a], [(0.3, v), (0.32, v), (0.34, v)], crystal * 0.8)
    # ---- tier 4: the flower basket
    b.at("4+")
    if lod < 2:
        b.beam((0.0, 0.93, 0.0), (0.15, 0.95, 0.0), 0.014, 0.014, 1.0, strip="iron", chamfer=0, caps=False)
        b.beam((0.14, 0.95, 0.0), (0.14, 0.84, 0.0), 0.006, 0.006, 1.0, strip="iron", chamfer=0, caps=False)
    b.lathe(0.14, 0, [(0.045, 0.72), (0.075, 0.8), (0.08, 0.82)], "canvas", tone("canvas", "#a8834f"), segs=segs)
    b.disc(0.14, 0.72, 0, 0.045, "canvas", tone("canvas", "#8a6a40"), segs=segs, up=False)
    colours = ["#d98aa6", "#f2c86a", "#8a6ab0", "#f0e6d0"]
    for k in range(5 if lod == 0 else 3 if lod == 1 else 1):
        ang = 2 * math.pi * k / 5
        centre = (0.14 + math.cos(ang) * 0.04, 0.845 + 0.012 * (k % 2), math.sin(ang) * 0.04)
        if lod == 0:
            flower(b, centre, 0.032, paint(colours[k % 4]))
        else:
            b.blob(centre, 0.035 if lod == 1 else 0.07, paint(colours[k % 4]), (1.0, 0.7, 1.0))
    if lod < 2:
        for k in range(3):
            leaf(b, (0.14 + 0.07 * math.cos(k * 2.1 + 1), 0.81, 0.07 * math.sin(k * 2.1 + 1)), k * 2.1 + 1, 0.09, paint(LEAVES[k % 3]), droop=1.0)


# ------------------------------------------------------------------------------------------------ the stone circle
# Tiers: 0 three stones stand and five lie fallen; 1 two more are raised; 2 all eight stand (and the star deck is built;
# 3 the telescope and the awning: a prop of its own, on the sheet, while the stones are drawn with the page's rock grain). Every stone is a piece that the page sets on its own ground, its face to the middle (-z).
STONE_COUNT = 8
CIRCLE_BANDS = ["0-1", "0-2", "0+", "1+", "2+"]
CIRCLE_PIECES = [f"up{k}" for k in range(STONE_COUNT)] + [f"fall{k}" for k in range(3, STONE_COUNT)] + ["centre"]
DECK_BANDS = ["2+", "3+"]
# half width, height above ground, half depth, lean towards the middle
MENHIRS = [(0.24, 1.42, 0.16, 0.05), (0.21, 1.12, 0.15, -0.03), (0.27, 1.62, 0.17, 0.08), (0.2, 1.0, 0.14, 0.02),
           (0.25, 1.5, 0.16, -0.04), (0.22, 1.28, 0.15, 0.06), (0.26, 1.7, 0.17, 0.0), (0.2, 1.06, 0.14, 0.04)]
RUNE_SIZE = 0.2
# where the post of each deck corner meets the ground, below the deck top (from the page's terrain; the posts run 0.2 deeper)
DECK_DROP = {(-1, -1): 0.946, (-1, 1): 1.239, (1, -1): 0.251, (1, 1): 0.665}


def menhir(b, seed, half_w, height, half_d, lean):
    """A standing stone with a dressed face to the middle of the circle and a rune cut lightly into it."""
    lod = b.lod
    half_h = height / 1.45
    reach = half_d / 0.8
    slant = random.Random(seed)
    top = (slant.choice([-1, 1]) * slant.uniform(0.35, 0.7), 1.0, slant.uniform(-0.25, 0.25))
    rock(b, (0, 0, 0), (half_w / 0.8, half_h, reach), seed, colours=("#8c8a86", "#7d766e"), cuts=3, lumps=0.1, sink=0.0, floor=-0.45,
         faces=(((0, 0, -1), 0.8), ((0, 0.04, 1), 0.8), ((1, 0.1, 0.12), 0.8), ((-1, 0.08, -0.1), 0.8), (top, slant.uniform(0.7, 0.82))), taper=0.2, lean=(0.0, -lean / reach),
         moss=0.85, damp=0.6, frequency=3 if lod == 0 else 2 if lod == 1 else 1, base_y=0.0)
    rune_y = height * 0.6 * 0.86  # the slanted top takes a little off the height
    face_z = -half_d * (1 - 0.2 * 0.6) - lean * 0.6 - 0.006  # the dressed face at the rune's height (taper and lean at t = 0.6)
    if lod < 2:
        groove = tone("plaster", "#4f504c")
        k = RUNE_SIZE / 0.14 * 0.14 / 128
        px = lambda x, y: np.array([-(x - 64) * k, rune_y - (y - 64) * k, face_z])
        r = random.Random(7)
        strokes = [((64, 14), (64, 114)), ((64, 40), (32 + r.random() * 16, 62)), ((64, 62), (88 + r.random() * 12, 86)), ((40, 100), (88, 100)),
                   ((64, 20), (74, 30)), ((74, 30), (64, 40)), ((64, 40), (54, 30)), ((54, 30), (64, 20))]
        for a, c in strokes[: 8 if lod == 0 else 4]:
            b.beam(px(*a), px(*c), 0.016, 0.004, groove, strip="plaster", up=(0, 0, -1), chamfer=0, caps=False, sub=0)
    return [round(face_z - 0.02, 4), round(rune_y, 4)]


def fallen(b, seed, half_w, height, half_d):
    """The same stone where it fell: a long dressed block, not a slab. It keeps the standing stones' grey and their
    slanted head, tapers to that head, lies with its foot sunk in the turf and its head propped a hand's breadth up on a
    chock stone, and is mossed only along its upper side. Two of the five broke in the fall: the head lies flat beside the shaft.
    The block lies along x, within the 0.6 the page clears of grass."""
    lod = b.lod
    r = random.Random(seed * 13 + 5)
    tilt, roll, yaw = r.uniform(0.13, 0.2), r.uniform(-0.16, 0.16), r.uniform(-0.12, 0.12)
    broken = seed % 3 == 0
    side = r.choice([-1, 1])
    head_slant = [(1.0, r.uniform(0.1, 0.3), side * r.uniform(0.9, 1.3)), (1.0, r.uniform(-0.2, 0.2), -side * r.uniform(0.25, 0.5))]   # the two cuts of a standing stone's slanted head
    half_len = min(0.78, height * 0.5)
    half_t, half_b = half_d * 1.3, half_w * 0.92          # thicker than the standing stone is deep: at this size a true section reads as a plank
    frequency = 3 if lod == 0 else 2 if lod == 1 else 1
    colours = ("#8c8a86", "#7d766e")

    def block(x0, x1, at, turn, slant, lean, seed_, freq, moss):
        """A length of the stone from x0 to x1 (along its own axis), set down at `at` and turned (yaw, tilt, roll)."""
        half = (x1 - x0) / 2
        b.push(at[0], at[1], at[2], ry=turn[0], rz=turn[1], rx=turn[2])
        start = b.mark()
        faces = [((0, 1, 0.05), 0.62), ((0, -1, 0), 0.62), ((0.04, 0, 1), 0.68), ((0, 0.06, -1), 0.68), ((-1, lean[0], lean[1]), 0.82)] + [(s, 0.8) for s in slant]
        rock(b, (0, 0, 0), (half / 0.8, half_t / 0.62, half_b / 0.68), seed_, colours=colours, cuts=2, lumps=0.07, centred=True, floor=-0.99, faces=faces,
             moss=moss, damp=0.75, moss_from=0.5, frequency=freq, base_y=-half_t - 0.05, strata=0.14, cut_depth=(0.78, 0.92))
        thin = lambda p: (p[0], p[1] * (1 - lean[2] * 0.6 * (p[0] / half + 1) / 2), p[2] * (1 - lean[2] * (p[0] / half + 1) / 2))   # narrower towards the head
        b.warp(start, thin)
        b.pop()

    foot_sunk = 0.1
    lift = half_t * math.cos(tilt) + half_len * math.sin(tilt) - foot_sunk
    if not broken:
        block(-half_len, half_len, (0.0, lift, 0.0), (yaw, tilt, roll), head_slant, (0.1, -0.12, 0.34), seed + 40, frequency, 0.85)
        chock_x = half_len * 0.55
    else:
        cut = half_len * r.uniform(0.08, 0.3)           # where it snapped; the shaft keeps its tilt, the head has dropped flat and slid aside
        shaft = (cut + half_len) / 2
        lift = half_t * math.cos(tilt) + shaft * math.sin(tilt) - foot_sunk
        block(-shaft, shaft, (-(half_len - shaft), lift, 0.0), (yaw, tilt, roll), [(1.0, r.uniform(-0.5, 0.5), r.uniform(-0.6, 0.6))], (0.1, -0.12, 0.16), seed + 40, frequency, 0.85)
        head = (half_len - cut) / 2
        block(-head, head, (cut + head + 0.07, half_t * 0.62, r.uniform(-0.12, 0.12)), (yaw + r.uniform(-0.45, 0.45), r.uniform(-0.05, 0.05), roll + r.uniform(-0.3, 0.3)),
              head_slant, (r.uniform(-0.5, 0.5), r.uniform(-0.6, 0.6), 0.3), seed + 41, max(1, frequency - 1), 0.9)
        chock_x = cut - 0.14
    if lod < 2:  # the stone it came to rest on, and one or two it knocked loose
        rock(b, (chock_x, 0.0, r.uniform(-0.08, 0.08)), (0.13, 0.11, 0.12), seed + 42, colours=("#857a6e", "#7d766e"), cuts=4, lumps=0.2, sink=0.2, moss=0.5, damp=0.8, frequency=1 if lod else 2)
        for k in range(2 if lod == 0 else 1):
            ang = r.uniform(0, 6.28)
            rock(b, (-half_len - 0.08 + 0.2 * math.cos(ang), 0.0, (half_b + 0.1) * (1 if k else -1) * 0.9), (r.uniform(0.07, 0.1), r.uniform(0.05, 0.07), r.uniform(0.06, 0.09)), seed + 43 + k,
                 colours=colours, cuts=3, lumps=0.2, sink=0.22, moss=0.6, damp=0.9, frequency=1)


def build_circle(b):
    lod = b.lod
    runes = []
    for k, (half_w, height, half_d, lean) in enumerate(MENHIRS):
        b.at("0+" if k < 3 else "1+" if k < 5 else "2+", CIRCLE_PIECES.index(f"up{k}"))
        runes.append(menhir(b, 300 + k, half_w, height, half_d, lean))
        if k >= 3:
            b.at("0-1" if k < 5 else "0-2", CIRCLE_PIECES.index(f"fall{k}"))
            fallen(b, 300 + k, half_w, height, half_d)
    b.meta = {"rune": runes, "runeSize": RUNE_SIZE, "drape": ["centre"]}
    # the worn slabs in the middle: one large one and six round it, moss in the joints
    b.at("0+", CIRCLE_PIECES.index("centre"))
    for i in range(7):
        ang, reach = 2 * math.pi * i / 6 + 0.3, (0.57 if i else 0.0)
        rock(b, (math.cos(ang) * reach, 0.0, math.sin(ang) * reach), (0.3 if i else 0.34, 0.07, 0.27 if i else 0.33), 330 + i, colours=("#9a958c", "#8f8880"),
             cuts=2, lumps=0.1, sink=0.2, floor=-0.5, top_flat=0.55, moss=0.35, damp=0.9, ry=b.rand(0, 6.28), frequency=2 if lod == 0 else 1)



def build_deck(b):
    """The star deck, in a frame whose origin is the middle of the deck's top (the page finds the height on its slope)."""
    lod = b.lod
    # ---- tier 2: planks on four posts that find the slope, rails on three sides, a stool
    b.at("2+")
    for i in range(10):
        x = -0.855 + i * 0.19
        # weathered boards of the same dark timber as the rails and posts (one step lighter, where feet have worn them), not the yellow of new planks
        b.box((x, -0.022, 0.0), (0.18, 0.045, 1.45), warm_wood(b, b.rng.choice(["#6a4a33", "#725038", "#7b573c"])), strip="plank", chamfer=0.006 if lod == 0 else 0, sub=i % 3)
    for (sx, sz), drop in DECK_DROP.items():
        x, z = sx * 0.8, sz * 0.62
        b.beam((x, -drop - 0.2, z), (x, 0.66, z), 0.09, 0.09, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0.012 if lod == 0 else 0)
    for sz in (-1, 1):
        b.beam((-0.84, -0.09, sz * 0.62), (0.84, -0.09, sz * 0.62), 0.06, 0.09, dark_wood(b, 1.15), chamfer=0)
        b.beam((-0.83, 0.6, sz * 0.62), (0.83, 0.6, sz * 0.62), 0.05, 0.05, dark_wood(b, 1.3), chamfer=0.008 if lod == 0 else 0)
        if lod < 2:
            b.beam((-0.83, 0.3, sz * 0.62), (0.83, 0.3, sz * 0.62), 0.03, 0.04, dark_wood(b, 1.3), chamfer=0)
    b.beam((-0.8, 0.6, -0.65), (-0.8, 0.6, 0.65), 0.05, 0.05, dark_wood(b, 1.3), chamfer=0.008 if lod == 0 else 0)
    if lod < 2:
        b.beam((-0.8, 0.3, -0.62), (-0.8, 0.3, 0.62), 0.03, 0.04, dark_wood(b, 1.3), chamfer=0)
        # braces down the tall side
        b.beam((-0.8, -0.1, -0.62), (-0.8, -0.85, 0.62), 0.04, 0.06, dark_wood(b, 1.1), chamfer=0, caps=False)
    stool_segs = 10 if lod == 0 else 6
    b.lathe(0.4, 0.2, [(0.0, 0.3), (0.16, 0.3), (0.16, 0.34), (0.0, 0.34)][1:3], "plank", warm_wood(b, "#8a6440"), segs=stool_segs)
    b.disc(0.4, 0.34, 0.2, 0.16, "plank", warm_wood(b, "#96704a"), segs=stool_segs)
    for k in range(3):
        ang = 2.094 * k
        b.beam((0.4 + math.cos(ang) * 0.11, 0.0, 0.2 + math.sin(ang) * 0.11), (0.4 + math.cos(ang) * 0.07, 0.31, 0.2 + math.sin(ang) * 0.07), 0.03, 0.03, dark_wood(b, 1.2), chamfer=0, caps=False)

    # ---- tier 3: the brass telescope on its tripod, a star-map awning on two poles, a string of lights, a constellation
    b.at("3+")
    tx, tz = -0.25, -0.25
    for k in range(3):
        ang = 2.094 * k + 0.4
        b.beam((tx + math.cos(ang) * 0.24, 0.0, tz + math.sin(ang) * 0.24), (tx, 0.72, tz), 0.026, 0.026, dark_wood(b, 1.2), chamfer=0, caps=False)
    brass = tone("paint", "#b08a4a")
    aim = np.array([-0.42, 0.62, -0.5])
    aim /= np.linalg.norm(aim)
    eye, mouth = np.array([tx, 0.76, tz]) - aim * 0.3, np.array([tx, 0.76, tz]) + aim * 0.52
    scope_segs = 8 if lod == 0 else 5 if lod == 1 else 4
    tube(b, [eye, np.array([tx, 0.76, tz]), mouth], [0.03, 0.042, 0.058], "paint", brass, segs=scope_segs, caps=True, cap_tint=tone("paint", "#26303a"))
    if lod < 2:
        tube(b, [mouth - aim * 0.02, mouth + aim * 0.02], 0.064, "paint", brass * 0.75, segs=scope_segs, caps=False)
        tube(b, [eye - aim * 0.05, eye], 0.022, "paint", tone("paint", "#3a3330"), segs=scope_segs, caps=True)
    # the awning: a star-map cloth, high at the back and low towards the island's middle, on two short poles and two tall ones.
    # (The string of lights across it and the constellation over the deck stay the page's: they glow at night and are pale by day.)
    cloth = tone("canvas", "#5b4b7a")
    high, low = (2.44, 0.22), (1.68, 0.95)
    for sx in (-1, 1):
        b.beam((sx * 0.8, 0.6, 0.62), (sx * 0.9, low[0] + 0.03, low[1] + 0.02), 0.04, 0.04, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0)
        b.beam((sx * 0.84, 0.0, 0.12), (sx * 0.9, high[0] + 0.03, high[1]), 0.045, 0.045, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0)
    spans = 6 if lod == 0 else 3 if lod == 1 else 1
    for k in range(spans):
        ta, tb = k / spans, (k + 1) / spans
        sag_a, sag_b = 0.07 * math.sin(math.pi * ta), 0.07 * math.sin(math.pi * tb)
        xa, xb = -0.9 + 1.8 * ta, -0.9 + 1.8 * tb
        b.both([(xa, low[0] - sag_a, low[1]), (xb, low[0] - sag_b, low[1]), (xb, high[0] - sag_b * 0.5, high[1]), (xa, high[0] - sag_a * 0.5, high[1])],
               [(0.1 + 0.2 * ta, b.vmap("canvas", 0, 0.1)), (0.1 + 0.2 * tb, b.vmap("canvas", 0, 0.1)), (0.1 + 0.2 * tb, b.vmap("canvas", 0, 0.9)), (0.1 + 0.2 * ta, b.vmap("canvas", 0, 0.9))], cloth, back=0.8)
    if lod < 2:  # a pale hem along both edges
        hem = tone("canvas", "#cbbfe0")
        for (y, z) in (low, high):
            b.beam((-0.9, y + 0.004, z), (0.9, y + 0.004, z), 0.02, 0.03, hem, strip="canvas", chamfer=0, caps=False)


# ------------------------------------------------------------------------------------------------ the moon garden
# In the frame of the page's bed (1.62 x 1.02, turned 0.55): the ring of stones, the soil with a crescent of white pebbles,
# the stems of the moonflowers and the signpost. The flowers themselves move, so they are shapes of their own below.
MOON_BANDS = ["1-3", "1+", "3+"]
MOONFLOWERS = [(-0.55, -0.25), (-0.25, 0.2), (0.05, -0.3), (0.4, 0.15), (0.6, -0.2)]


def build_moon(b):
    lod = b.lod
    b.at("1+")
    count = 22
    for k in range(count if lod < 2 else count // 2):
        d = (k / (count if lod < 2 else count // 2)) * 5.6
        if d < 1.7:
            x, z = -0.85 + d, -0.55
        elif d < 2.8:
            x, z = 0.85, -0.55 + (d - 1.7)
        elif d < 4.5:
            x, z = 0.85 - (d - 2.8), 0.55
        else:
            x, z = -0.85, 0.55 - (d - 4.5)
        size = b.rand(0.085, 0.12) * (1.0 if lod < 2 else 1.5)
        rock(b, (x + b.rand(-0.02, 0.02), 0.0, z + b.rand(-0.02, 0.02)), (size * 1.15, size * 0.8, size), 400 + k, colours=("#9a9184", "#8f8880"), cuts=2, lumps=0.16,
             sink=0.14, moss=0.5, damp=0.8, ry=b.rand(0, 6.28), frequency=2 if lod == 0 else 1)
    soil(b, -0.8, 0.8, -0.5, 0.5, top=0.075, rows=4, colour="#4a3528")
    if lod < 2:  # a crescent of white pebbles laid in the soil
        for k in range(9 if lod == 0 else 5):
            ang = 2.0 + 2.3 * k / (8 if lod == 0 else 4)
            b.blob((0.12 + math.cos(ang) * 0.3, 0.075, 0.0 + math.sin(ang) * 0.3), 0.03, tone("paint", "#e6e2d6"), (1.0, 0.5, 1.0))
    # the signpost (its board, with the name on it, is the page's)
    b.beam((0.95, -0.04, 0.62), (0.95, 0.36, 0.62), 0.03, 0.03, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0)

    def stem(x, z):
        green = tone("paint", "#4f7433")
        b.beam((x, 0.04, z), (x, 0.42, z), 0.014, 0.014, green, strip="paint", chamfer=0, caps=False)
        for j in range(3 if lod < 2 else 0):
            frond(b, (x, 0.1 + 0.07 * j, z), j * 2.1 + x * 5, 0.1, tone("paint", "#4f7a3a") * b.jit(0.1), lift=0.35, width=0.34, fold=0.08)

    for k, (x, z) in enumerate(MOONFLOWERS):
        b.at("1-3" if k < 2 else "3+")
        stem(x, z)
    b.at("3+")
    if lod < 2:  # low leaves round the flytrap's place
        for k in range(5):
            frond(b, (-0.1, 0.06, -0.1), k * 1.26, 0.13, tone("paint", "#5a8a32") * b.jit(0.1), lift=0.2, width=0.3, fold=0.04)


# shapes that move on the page, in plain vertex colour (no sheet): a moonflower, a bellflower stalk, the flytrap's jaw and stalk
def build_moonflower(b):
    """A trumpet that opens upward from the origin: five lobes, pale green in the throat. The page scales it as it opens."""
    lod = b.lod
    b.at("0+")
    lobes = 5
    around = lobes * (4 if lod == 0 else 2)
    white, throat = tone("paint", "#f4f6ff"), tone("paint", "#cfe3b8")
    v = b.vmap("paint", 0, 0.5)
    profile = [(0.012, 0.0), (0.02, 0.04), (0.045, 0.08), (0.082, 0.1)] if lod < 2 else [(0.012, 0.0), (0.03, 0.06), (0.082, 0.1)]
    last = len(profile) - 1
    grid = []
    for i, (radius, y) in enumerate(profile):
        ring = []
        for k in range(around + 1):
            ang = 2 * math.pi * k / around
            wave = math.cos(lobes * ang)
            swell = 1.0 + 0.24 * wave * (i / last) ** 2   # the lobes come to soft points at the rim
            ring.append(np.array([math.cos(ang) * radius * swell, y + (0.014 * wave if i == last else 0.0), math.sin(ang) * radius * swell]))
        grid.append(ring)
    shade = [throat * 0.8, throat, white * 0.96, white][-len(profile):]
    for i in range(last):
        for k in range(around):
            a, c, d, e = grid[i][k], grid[i][k + 1], grid[i + 1][k + 1], grid[i + 1][k]
            b.both([c, a, e, d], [(0.3, v), (0.32, v), (0.34, v), (0.32, v)], np.array([shade[i], shade[i], shade[i + 1], shade[i + 1]]), back=0.92)


def build_bell(b):
    """A bellflower stalk from the origin: an arching stem and four bells hanging from it. The page sways it."""
    lod = b.lod
    b.at("0+")
    green = tone("paint", "#3f6a2c")
    b.beam((0, 0, 0), (0.0, 0.3, 0), 0.012, 0.012, green, strip="paint", chamfer=0, caps=False)
    b.beam((0.0, 0.3, 0), (0.05, 0.42, 0), 0.01, 0.01, green, strip="paint", chamfer=0, caps=False)
    bell = tone("paint", "#8a7ad8")
    segs = 6 if lod == 0 else 5 if lod == 1 else 4
    for k in range(4):
        x, y = 0.03 + k * 0.012, 0.38 - k * 0.07
        if lod < 2:
            b.beam((0.0 if k else 0.03, y + 0.045 if k else y + 0.03, 0), (x, y + 0.004, 0), 0.005, 0.005, green, strip="paint", chamfer=0, caps=False)
        u_off = b.rand()
        for (r0, y0), (r1, y1) in zip([(0.004, 0.0), (0.02, -0.014), (0.026, -0.04)], [(0.02, -0.014), (0.026, -0.04), (0.034, -0.05)]):
            b.ring(x, 0, r1, r0, y + y1, y + y0, "paint", 0, bell * (1.0 if y0 > -0.03 else 1.15), segs=segs, u_off=u_off)
        if lod == 0:
            b.blob((x, y - 0.045, 0), 0.008, tone("paint", "#f2e6a0"))


def build_jaw(b):
    """One lobe of the flytrap: a quarter of an egg that stands on its hinge (the x axis through the origin), its rim in
    the plane z = 0 and its belly bowed to +z; green outside, red within, pale teeth along the rim. The page shuts two
    of them on each other."""
    lod = b.lod
    b.at("0+")
    around = 8 if lod == 0 else 6 if lod == 1 else 4
    rings = 3 if lod == 0 else 2
    green, red, tooth = tone("paint", "#7aa83a"), tone("paint", "#c8383a"), tone("paint", "#e8f0c0")
    v = b.vmap("paint", 0, 0.5)
    wide, tall, deep = 0.072, 0.105, 0.046
    uvs = [(0.3, v), (0.32, v), (0.34, v), (0.32, v)]

    def point(i, j):
        ang, phi = math.pi * i / around, (math.pi / 2) * j / rings
        return np.array([-wide * math.cos(ang) * math.cos(phi), tall * math.sin(ang) * math.cos(phi), deep * math.sin(phi)])

    def outward(p):
        n = np.array([p[0] / wide ** 2, p[1] / tall ** 2, p[2] / deep ** 2 + 1e-6])
        return n / np.linalg.norm(n)

    grid = [[point(i, j) for i in range(around + 1)] for j in range(rings + 1)]
    for j in range(rings):
        for i in range(around):
            quad = [grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]]
            if j == rings - 1:
                quad = quad[:3]  # the last row closes on the belly's one point
            facing = np.cross(quad[1] - quad[0], quad[-1] - quad[0])
            outer = quad if np.dot(facing, outward(sum(quad) / len(quad))) > 0 else quad[::-1]
            shade = 1.0 - 0.25 * j / rings
            b.poly(outer, uvs[: len(outer)], green * shade, [outward(p) for p in outer])
            b.poly(outer[::-1], uvs[: len(outer)], red * (0.75 + 0.25 * shade), [-outward(p) for p in outer[::-1]])
    for i in range(1, around, 1 if lod < 2 else 2):  # the teeth lean in over the gap
        base = grid[0][i]
        out = base / max(np.linalg.norm(base), 1e-6)
        tip = base + out * 0.034 + np.array([0.0, 0.0, -0.014])
        side = np.array([out[1], -out[0], 0.0]) * 0.007
        b.both([base - side, base + side, tip], uvs[:3], tooth, back=0.9)


def build_trap_stalk(b):
    lod = b.lod
    b.at("0+")
    green = tone("paint", "#5a8a32")
    tube(b, [(0, 0, 0), (0.012, 0.16, 0.0), (0.0, 0.33, 0.0)], [0.017, 0.014, 0.012], "paint", green, segs=6 if lod == 0 else 4, caps=False)
    if lod < 2:
        for k in range(4):
            frond(b, (0, 0.02, 0), k * 1.57 + 0.4, 0.12, green * b.jit(0.1), lift=0.3, width=0.28, fold=0.05)
        b.blob((0, 0.33, 0), 0.022, green * 0.9)


# ------------------------------------------------------------------------------------------------ the wood store
# Pieces on their own ground: the chopping block; the pile, which becomes a lean-to; the barrow, the kindling and a lamp.
WOOD_BANDS = ["0+", "1+", "2+", "3+"]
WOOD_PIECES = ["block", "pile", "barrow", "kindling", "woodlamp"]
LOG_ENDS = ["#c9a877", "#c5a071", "#b9925f"]


def log(b, a, c, radius, bark=None, segs=None):
    """A cut log from a to c: bark round it, pale ends with a darker heart."""
    lod = b.lod
    segs = segs or (7 if lod == 0 else 5 if lod == 1 else 4)
    bark = tone("timber", b.rng.choice(["#6a4a30", "#7c5636", "#5d4029"]), 1.25) * b.jit(0.08) if bark is None else bark
    a, c = np.asarray(a, dtype=float), np.asarray(c, dtype=float)
    tube(b, [a, c], radius, "timber", bark, segs=segs, caps=False)
    if lod == 2:
        return
    axis = (c - a) / np.linalg.norm(c - a)
    helper = np.array([0.0, 1.0, 0.0]) if abs(axis[1]) < 0.9 else np.array([1.0, 0.0, 0.0])
    side = np.cross(helper, axis)
    side /= np.linalg.norm(side)
    up = np.cross(axis, side)
    spin = b.rand(0, 6.28)
    end_wood = tone("plank", b.rng.choice(LOG_ENDS)) * b.jit(0.06) * 1.22     # A1: the cut ends a clear step lighter than the bark, so a stack reads from its ends
    for end, sign in ((a, -1.0), (c, 1.0)):
        ring = [end + (side * math.cos(spin + 2 * math.pi * k / segs) + up * math.sin(spin + 2 * math.pi * k / segs)) * radius * 0.94 for k in range(segs)]
        if sign < 0:
            ring = ring[::-1]
        heart = end + axis * sign * 0.004
        for k in range(segs):  # a fan, so that the heart of the log can be a shade darker than its rim
            p, q = ring[k], ring[(k + 1) % segs]
            b.poly([heart, p, q], [(0.5, b.vmap("plank", 1, 0.5)), (0.52, b.vmap("plank", 1, 0.2)), (0.54, b.vmap("plank", 1, 0.2))], np.array([end_wood * 0.72, end_wood, end_wood]),
                   [axis * sign] * 3)


def mono_roof(b, x0, x1, y_high, z_high, z_low, y_low, rows, seed):
    """A single slope of shingles, high at z_high and low at z_low, on a deck of boards, with the page's moss."""
    lod = b.lod
    run = z_low - z_high
    noise = random.Random(seed)
    spots = [(noise.uniform(x0, x1), noise.uniform(0.1, 0.9), noise.uniform(0.2, 0.4)) for _ in range(5)]

    def moss(x, z):
        t = abs(z) / abs(run)
        k = max(max(0.0, 1.0 - math.hypot(x - sx, (t - st) * abs(run)) / sr) for sx, st, sr in spots)
        return min(1.0, k * 1.5 + 0.4 * max(0.0, (t - 0.8) * 5))

    y_at = lambda z: y_high + (y_low - y_high) * (abs(z) - 0.0) / abs(run)
    b.push(0.0, 0.0, z_high)
    segs = max(1, int(round((x1 - x0) / (0.22 if lod == 0 else 0.5 if lod == 1 else 9))))
    SMALL["roof_rows"](b, 1 if run > 0 else -1, (x0, x1), 0.0, abs(run), rows if lod < 2 else max(1, rows // 2), y_at, thick=0.028, segs=segs, moss=moss if lod < 2 else None)
    under = tone("plank", "#3e2a1b", 1.1)
    sd = 1 if run > 0 else -1
    pts = [(x0, y_low - 0.016, sd * abs(run)), (x1, y_low - 0.016, sd * abs(run)), (x1, y_high - 0.02, 0.0), (x0, y_high - 0.02, 0.0)]
    b.quad(pts[::-1] if sd > 0 else pts, "plank", under, 1, ulen=x1 - x0)
    b.pop()


def build_wood(b):
    lod = b.lod
    # ---- always: the chopping block, a round of an old trunk, scarred on top
    b.at("0+", WOOD_PIECES.index("block"))
    block_segs = 12 if lod == 0 else 8 if lod == 1 else 6
    bark = tone("timber", "#6f4c30", 1.2)
    b.lathe(0, 0, [(0.3, -0.03), (0.27, 0.06), (0.245, 0.32)], "timber", bark, segs=block_segs)
    b.disc(0, 0.32, 0, 0.245, "plank", tone("plank", "#c5a071"), segs=block_segs, sub=1)
    if lod < 2:
        for k in range(3):  # roots at the foot
            ang = 2.1 * k + 0.5
            b.blob((math.cos(ang) * 0.27, 0.02, math.sin(ang) * 0.27), 0.07, bark * 0.5, (1.3, 0.6, 1.0))
    # ---- tier 1: the axe in the block, a split log, chips, and the first pile between two stakes
    b.at("1+", WOOD_PIECES.index("block"))
    b.push(0.03, 0.32, -0.04, rz=-0.5, ry=0.5)
    b.beam((0, 0.02, 0), (0, 0.46, 0), 0.032, 0.026, warm_wood(b, "#a0704c"), up=(0, 0, 1), chamfer=0.006 if lod == 0 else 0)
    steel = tone("paint", "#aeb4b8")
    b.box((0.05, 0.07, 0), (0.13, 0.11, 0.026), steel, strip="paint", chamfer=0)
    if lod < 2:
        b.box((0.125, 0.07, 0), (0.03, 0.14, 0.012), steel * 1.15, strip="paint", chamfer=0)
    b.pop()
    if lod < 2:
        log(b, (-0.13, 0.36, 0.09), (-0.13, 0.56, 0.09), 0.075)
        for k in range(8 if lod == 0 else 4):
            ang, reach = b.rand(0, 6.28), b.rand(0.32, 0.55)
            b.box((math.cos(ang) * reach, 0.012, math.sin(ang) * reach), (0.07, 0.014, 0.03), tone("plank", "#c9a877") * b.jit(0.1), strip="plank", ry=b.rand(0, 3.1), chamfer=0)
    b.at("1+", WOOD_PIECES.index("pile"))
    for row in range(4):
        for i in range(6 - row):
            x, y = -0.55 + i * 0.2 + row * 0.1, 0.09 + row * 0.172
            log(b, (x, y, -0.31), (x, y, 0.31), 0.092 if lod < 2 else 0.1)
    for sx in (-0.68, 0.57):
        b.beam((sx, -0.05, 0.0), (sx + (0.02 if sx > 0 else -0.02), 0.62, 0.0), 0.05, 0.05, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0)

    # ---- tier 2: the lean-to: four posts, a shingled slope, a second rack of split logs under it.
    # The page stacks the logs Tomori chops in a pile of its own from x = 1.16 on: the lean-to ends before it (right post 1.02,
    # eaves 1.14), so that pile stands in the open beside the store and is never under the roof or through a post.
    b.at("2+", WOOD_PIECES.index("pile"))
    rx = 0.35
    left, right = rx - 1.0, 1.02
    for sx in (left, right):
        for sz, top in ((-0.44, 1.5), (0.44, 1.12)):
            b.beam((sx, -0.06, sz), (sx, top, sz), 0.085, 0.085, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0.012 if lod == 0 else 0)
        b.beam((sx, 1.5, -0.5), (sx, 1.1, 0.52), 0.06, 0.08, dark_wood(b, 1.15), chamfer=0)
        if lod < 2:
            b.beam((sx, 0.55, -0.44), (sx, 0.55, 0.44), 0.04, 0.06, dark_wood(b, 1.2), chamfer=0, caps=False)
    for sz, y in ((-0.44, 1.5), (0.44, 1.12)):
        b.beam((left - 0.06, y, sz), (right + 0.06, y, sz), 0.07, 0.07, dark_wood(b, 1.15), chamfer=0.01 if lod == 0 else 0)
    # A1: the front eave stands back by about one log's end (it reached 0.66), so the ends of the front rows show from above
    mono_roof(b, left - 0.14, right + 0.12, 1.62, -0.6, 0.52, 1.19, 5, 77)
    for sd in (-1, 1):  # a second rack between the first pile and the right posts, and more on top of the first
        for row in range(3):
            for i in range(2):
                x, y = 0.665 + i * 0.172 + (0.03 if row == 1 else 0.0), 0.085 + row * 0.165
                if lod == 2 and (i + row) % 2:
                    continue
                log(b, (x, y, sd * 0.23 - 0.25), (x, y, sd * 0.23 + 0.25), 0.083 if lod < 2 else 0.1)
    for i in range(5):
        x = -0.4 + i * 0.2
        log(b, (x, 0.78, -0.3), (x, 0.78, 0.3), 0.088 if lod < 2 else 0.1)

    # ---- tier 3: a barrow of logs, a kindling basket, the charmed axe on its peg, a lamp on a post, moss on the roof
    b.at("3+", WOOD_PIECES.index("barrow"))
    tray = warm_wood(b, "#8a6440")
    b.box((0, 0.42, 0), (0.9, 0.05, 0.5), tray, strip="plank", chamfer=0.008)
    for sd in (-1, 1):
        b.box((0, 0.5, sd * 0.25), (0.92, 0.16, 0.035), warm_wood(b, "#7f5c3c"), strip="plank", chamfer=0.006)
        b.beam((-0.4, 0.4, sd * 0.2), (-0.95, 0.52, sd * 0.24), 0.04, 0.045, dark_wood(b, 1.25), chamfer=0)
        b.beam((-0.3, 0.38, sd * 0.2), (-0.3, 0.0, sd * 0.22), 0.045, 0.045, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0)
    b.box((0.45, 0.5, 0), (0.035, 0.16, 0.5), warm_wood(b, "#7f5c3c"), strip="plank", chamfer=0.006)
    b.push(0.42, 0.2, 0.0, rx=math.pi / 2)
    wheel_segs = 10 if lod == 0 else 7 if lod == 1 else 5
    b.lathe(0, 0, [(0.2, -0.03), (0.2, 0.03)], "timber", dark_wood(b, 1.25), segs=wheel_segs)
    b.disc(0, 0.03, 0, 0.2, "plank", warm_wood(b, "#8d6743"), segs=wheel_segs)
    b.disc(0, -0.03, 0, 0.2, "plank", warm_wood(b, "#8d6743"), segs=wheel_segs, up=False)
    b.pop()
    for i in range(6 if lod < 2 else 3):
        x = -0.3 + i * (0.115 if lod < 2 else 0.23)
        log(b, (x, 0.53 + b.rand(0, 0.07), -0.24), (x, 0.53 + b.rand(0, 0.07), 0.24), 0.075 if lod < 2 else 0.11)
    b.at("3+", WOOD_PIECES.index("kindling"))
    basket_segs = 10 if lod == 0 else 6 if lod == 1 else 4
    wicker = tone("canvas", "#a07a48")
    b.lathe(0, 0, [(0.13, 0.0), (0.17, 0.2), (0.18, 0.25)], "canvas", wicker, segs=basket_segs)
    b.disc(0, 0.18, 0, 0.165, "paint", tone("paint", "#4a3322"), segs=basket_segs)
    for i in range(7 if lod == 0 else 4 if lod == 1 else 0):
        b.beam((b.rand(-0.08, 0.08), 0.12, b.rand(-0.08, 0.08)), (b.rand(-0.12, 0.12), 0.5, b.rand(-0.12, 0.12)), 0.02, 0.02, tone("plank", "#c9a877") * b.jit(0.1), strip="plank", chamfer=0)
    b.at("3+", WOOD_PIECES.index("woodlamp"))
    b.beam((0, -0.05, 0), (0, 1.05, 0), 0.06, 0.06, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0.01 if lod == 0 else 0)
    b.beam((0, 0.98, 0), (0.2, 1.02, 0), 0.035, 0.035, dark_wood(b, 1.2), chamfer=0)
    lantern(b, (0.17, 0.78, 0.0), size=0.05, hang=(0.17, 1.0, 0.0))
    b.at("3+", WOOD_PIECES.index("pile"))
    if lod < 2:  # the axe that chops by itself hangs on the near post, its edge a sliver of light
        b.beam((rx - 1.0, 0.95, 0.5), (rx - 1.0, 0.95, 0.57), 0.02, 0.02, dark_wood(b, 1.3), chamfer=0, caps=False)
        b.beam((rx - 0.98, 0.98, 0.56), (rx - 0.94, 0.56, 0.56), 0.03, 0.025, warm_wood(b, "#8d6743"), up=(0, 0, 1), chamfer=0)
        b.box((rx - 1.03, 0.62, 0.56), (0.12, 0.11, 0.022), tone("paint", "#aeb4b8"), strip="paint", chamfer=0)
        b.quad([(rx - 1.1, 0.565, 0.572), (rx - 1.085, 0.565, 0.572), (rx - 1.085, 0.675, 0.572), (rx - 1.1, 0.675, 0.572)], "glass", 1.0, ulen=0.02, v0=0.4, v1=0.6)


# ------------------------------------------------------------------------------------------------ the porch and the yard
PORCH_BANDS = ["0+", "1+", "2+"]
PORCH_FLOOR = 0.3


def clay_pot(b, x, y, z, radius=0.07, height=0.12, colour="#b8643a"):
    segs = 8 if b.lod == 0 else 6 if b.lod == 1 else 4
    b.lathe(x, z, [(radius * 0.72, y), (radius, y + height * 0.85), (radius * 1.08, y + height * 0.9), (radius * 1.08, y + height)], "paint", tone("paint", colour), segs=segs)
    b.disc(x, y + height * 0.9, z, radius, "paint", tone("paint", "#4a3322"), segs=segs)


def build_porch(b):
    """In the frame of the house, on its porch floor: muddy boots; then potted herbs and a basket of cuttings; then the teapot."""
    lod = b.lod
    floor = PORCH_FLOOR
    b.at("0+")
    for dx, turn in ((0.0, 0.3), (0.11, -0.2)):
        b.push(1.0 + dx, floor, 2.06, ry=turn)
        boot = tone("paint", "#3a2a20")
        b.box((0, 0.065, -0.02), (0.07, 0.13, 0.08), boot, strip="paint", chamfer=0.015)
        b.box((0, 0.025, 0.03), (0.075, 0.05, 0.16), boot * 0.8, strip="paint", chamfer=0.015)
        if lod < 2:
            b.box((0, 0.135, -0.02), (0.08, 0.02, 0.09), boot * 1.5, strip="paint", chamfer=0)
        b.pop()
    b.at("1+")
    # None of the pots stands behind a post or the balusters any more (the posts are at x = +-0.62 and +-1.48, z = 2.69):
    # the big one sits on the end of the top step, out in the sun; the sage by the open bay, a pot's width clear of its post;
    # the lavender, taller than the rail's foot, in the middle of the left bay.
    step_top = 0.205
    for x, z, colour, kind in ((0.47, 2.95, "#5d8a3c", 0), (-0.47, 2.6, "#7a9a4a", 1), (-1.05, 2.52, "#4f7433", 2)):
        if kind == 0:  # a round bush of thyme in the big pot
            clay_pot(b, x, step_top, z, radius=0.105, height=0.17)
            for k in range(6 if lod == 0 else 3):
                b.blob((x + 1.5 * b.rand(-0.04, 0.04), step_top + 0.215 + 1.5 * b.rand(0, 0.04), z + 1.5 * b.rand(-0.04, 0.04)), 0.062 if lod == 0 else 0.085, tone("paint", colour))
            continue
        clay_pot(b, x, floor, z)
        if kind == 1:  # sage: broad pale leaves
            for k in range(7 if lod == 0 else 4 if lod == 1 else 2):
                frond(b, (x, floor + 0.11, z), k * 0.9, 0.13, tone("paint", colour) * b.jit(0.1), lift=0.8, width=0.3, fold=0.05)
        else:  # lavender: thin stems with purple heads
            for k in range(6 if lod == 0 else 3):
                tip = (x + b.rand(-0.06, 0.06), floor + 0.3 + b.rand(-0.04, 0.03), z + b.rand(-0.06, 0.06))
                b.beam((x, floor + 0.11, z), tip, 0.006, 0.006, tone("paint", colour), strip="paint", chamfer=0, caps=False)
                b.blob(tip, 0.016, tone("paint", "#8a6ab0"), (1.0, 2.0, 1.0))
    segs = 10 if lod == 0 else 6 if lod == 1 else 4
    b.lathe(0.92, 2.42, [(0.08, floor), (0.1, floor + 0.08), (0.105, floor + 0.09)], "canvas", tone("canvas", "#a8834f"), segs=segs)
    b.disc(0.92, floor + 0.06, 2.42, 0.095, "paint", tone("paint", "#5a3e2a"), segs=segs)
    if lod < 2:
        for k in range(6 if lod == 0 else 3):
            tip = (0.92 + b.rand(-0.07, 0.07), floor + 0.2, 2.42 + b.rand(-0.07, 0.07))
            b.beam((0.92 + b.rand(-0.03, 0.03), floor + 0.07, 2.42 + b.rand(-0.03, 0.03)), tip, 0.007, 0.007, tone("paint", b.rng.choice(["#6f7d45", "#8a7a9a", "#5d7a52"])), strip="paint", chamfer=0, caps=False)
            leaf(b, tip, b.rand(0, 6.28), 0.05, paint(b.rng.choice(LEAVES)), droop=0.4)
    b.at("2+")
    tx, ty, tz = -0.7, floor + 0.3, 2.13
    glaze = tone("paint", "#3d6a8f")
    b.lathe(tx, tz, [(0.05, ty), (0.07, ty + 0.03), (0.075, ty + 0.06), (0.06, ty + 0.09), (0.03, ty + 0.1), (0.0, ty + 0.105)], "paint", glaze, segs=segs)
    if lod < 2:
        tube(b, [(tx + 0.065, ty + 0.045, tz), (tx + 0.1, ty + 0.06, tz), (tx + 0.125, ty + 0.095, tz)], [0.014, 0.01, 0.007], "paint", glaze, segs=5, caps=False)
        tube(b, [(tx - 0.06, ty + 0.08, tz), (tx - 0.105, ty + 0.07, tz), (tx - 0.1, ty + 0.03, tz), (tx - 0.065, ty + 0.025, tz)], 0.007, "paint", glaze * 0.85, segs=4, caps=False)
        b.blob((tx, ty + 0.115, tz), 0.012, glaze * 0.8)
        b.lathe(tx + 0.17, tz + 0.08, [(0.02, ty), (0.03, ty + 0.035), (0.03, ty + 0.04)], "paint", tone("paint", "#e8e0cc"), segs=6)


YARD_BANDS = ["0+", "1+"]
YARD_PIECES = ["bench", "stump", "ringlog", "laundry", "basket"]
LAUNDRY = (0.8, 1.0, -0.299)   # from the first post to the second: dx, dz, and how much lower its ground lies
LINE_SAG = 0.16                # how far the line hangs at its middle (the page hangs its washing and perches its sparrows by the same number)


def build_yard(b):
    lod = b.lod
    # ---- the sunset bench: a seat of two thick planks on log feet, a back on two posts
    b.at("0+", YARD_PIECES.index("bench"))
    for k, z in enumerate((-0.09, 0.1)):
        b.box((0, 0.36, z), (1.36, 0.05, 0.175), warm_wood(b, b.rng.choice(["#8d6743", "#96704a"])), strip="plank", chamfer=0.01 if lod == 0 else 0, sub=k)
    for sx in (-0.5, 0.5):  # a trestle at either end: two splayed legs under a bearer, and the post of the back
        for sz in (-1, 1):
            b.beam((sx, 0.33, sz * 0.1), (sx, -0.04, sz * 0.2), 0.07, 0.06, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0.008 if lod == 0 else 0)
        b.beam((sx, 0.315, -0.2), (sx, 0.315, 0.2), 0.07, 0.045, dark_wood(b, 1.15), chamfer=0)
        b.beam((sx, 0.3, -0.2), (sx, 0.82, -0.27), 0.06, 0.05, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0)
    if lod < 2:
        b.beam((-0.5, 0.14, 0.0), (0.5, 0.14, 0.0), 0.04, 0.05, dark_wood(b, 1.15), chamfer=0, caps=False)
    b.beam((-0.66, 0.7, -0.25), (0.66, 0.7, -0.25), 0.035, 0.17, warm_wood(b, "#8d6743"), strip="plank", up=(0, 1, 0.12), chamfer=0.008 if lod == 0 else 0, sub=2)
    if lod < 2:  # a folded blanket left on the seat
        b.box((0.42, 0.405, 0.0), (0.3, 0.045, 0.24), tone("canvas", "#b23a2e"), strip="canvas", chamfer=0.012)
        b.box((0.42, 0.432, 0.0), (0.31, 0.012, 0.08), tone("canvas", "#e8dcc0"), strip="canvas", chamfer=0)
    # ---- the reading stump: a broad old stump with roots, rings on its top and moss at its foot
    b.at("0+", YARD_PIECES.index("stump"))
    stump_segs = 12 if lod == 0 else 8 if lod == 1 else 6
    bark = tone("timber", "#6a4a30", 1.2)
    b.lathe(0, 0, [(0.36, -0.04), (0.3, 0.08), (0.26, 0.34)], "timber", bark, segs=stump_segs)
    b.disc(0, 0.34, 0, 0.26, "plank", tone("plank", "#9c7c58"), segs=stump_segs, sub=2)
    if lod < 2:
        b.disc(0, 0.342, 0, 0.12, "plank", tone("plank", "#86694a"), segs=stump_segs, sub=0)
        for k in range(4):
            ang = 1.57 * k + 0.3
            tube(b, [(math.cos(ang) * 0.24, 0.1, math.sin(ang) * 0.24), (math.cos(ang) * 0.38, 0.03, math.sin(ang) * 0.38), (math.cos(ang) * 0.52, -0.04, math.sin(ang) * 0.52)],
                 [0.075, 0.06, 0.03], "timber", bark * 0.9, segs=5, caps=False, moss=0.6)
        for k in range(3):
            b.blob((math.cos(k * 2.3) * 0.3, 0.04, math.sin(k * 2.3) * 0.3), 0.08, tone("paint", MOSS), (1.2, 0.45, 1.0))
    # ---- the fallen log by the fairy ring (along x), mossed along its back
    b.at("0+", YARD_PIECES.index("ringlog"))
    steps = 6 if lod == 0 else 3 if lod == 1 else 1
    pts = [(-0.82 + 1.64 * k / steps, 0.02 * math.sin(k * 1.3), 0.03 * math.sin(k * 2.1)) for k in range(steps + 1)]
    tube(b, pts, [0.175 - 0.045 * k / steps for k in range(steps + 1)], "timber", tone("timber", "#5a4232", 1.25), segs=9 if lod == 0 else 6 if lod == 1 else 4, caps=lod < 2,
         moss=0.85, cap_tint=tone("timber", "#b9925f"))
    if lod < 2:
        tube(b, [(0.2, 0.1, 0.0), (0.3, 0.26, 0.08), (0.36, 0.36, 0.2)], [0.05, 0.035, 0.02], "timber", tone("timber", "#5a4232", 1.2), segs=5, caps=False)
        for k in range(3):
            b.blob((-0.5 + 0.45 * k, 0.15, 0.03), 0.07, tone("paint", MOSS), (1.4, 0.4, 1.0))
    # ---- tier 1: the laundry line between two posts, pegs on it; the basket stands where Tomori sets it
    b.at("1+", YARD_PIECES.index("laundry"))
    dx, dz, drop = LAUNDRY
    top = 1.4
    for (x, z, foot) in ((0.0, 0.0, 0.0), (dx, dz, drop)):
        b.beam((x, foot - 0.08, z), (x, top + 0.02, z), 0.06, 0.06, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0.01 if lod == 0 else 0)
        if lod < 2:
            b.beam((x - dz * 0.09, top - 0.06, z + dx * 0.09), (x + dz * 0.09, top - 0.06, z - dx * 0.09), 0.035, 0.035, dark_wood(b, 1.25), chamfer=0)
    line = rope(b, (0.0, 1.32, 0.0), (dx, 1.32, dz), sag=LINE_SAG, radius=0.007, tint=tone("paint", "#d7ccb4"), segs=8 if lod == 0 else 4 if lod == 1 else 2)
    if lod == 0:
        for t in (0.15, 0.3, 0.43, 0.57, 0.7, 0.84):
            x, z = dx * t, dz * t
            y = 1.32 - LINE_SAG * math.sin(math.pi * t)
            b.box((x, y - 0.01, z), (0.012, 0.045, 0.012), tone("plank", "#c9a877"), strip="plank", chamfer=0)
    if lod < 2:  # two small things left on the line
        along = np.array([dx, 0.0, dz]) / math.hypot(dx, dz)
        for t, width, drop_len, colour in ((0.36, 0.1, 0.2, "#e8e2cf"), (0.5, 0.09, 0.17, "#c9543c")):
            y = 1.32 - LINE_SAG * math.sin(math.pi * t)
            at = np.array([dx * t, y, dz * t])
            a, c = at - along * width / 2, at + along * width / 2
            low = np.array([0.0, -drop_len, 0.0])
            b.both([a + low, c + low, c, a], [(0.2, b.vmap("canvas", 0, 0.1)), (0.24, b.vmap("canvas", 0, 0.1)), (0.24, b.vmap("canvas", 0, 0.9)), (0.2, b.vmap("canvas", 0, 0.9))], tone("canvas", colour))
    b.at("1+", YARD_PIECES.index("basket"))
    basket_segs = 10 if lod == 0 else 6 if lod == 1 else 4
    b.lathe(0, 0, [(0.15, 0.0), (0.2, 0.17), (0.21, 0.2)], "canvas", tone("canvas", "#b89664"), segs=basket_segs)
    b.disc(0, 0.15, 0, 0.19, "canvas", tone("canvas", "#e8e2cf"), segs=basket_segs)
    if lod < 2:
        b.blob((0.04, 0.18, 0.02), 0.11, tone("paint", "#e8e2cf"), (1.2, 0.5, 1.0))
        b.blob((-0.07, 0.19, -0.04), 0.07, tone("paint", "#c9543c"), (1.2, 0.5, 1.0))
        for sd in (-1, 1):
            tube(b, [(sd * 0.2, 0.19, -0.05), (sd * 0.25, 0.25, 0.0), (sd * 0.2, 0.19, 0.05)], 0.012, "canvas", tone("canvas", "#8a6a40"), segs=4, caps=False)


# ------------------------------------------------------------------------------------------------ the meadow
MEADOW_BANDS = ["2+", "3+"]
MEADOW_PIECES = ["branch", "tea"]
BRANCH = [(0.12, 2.4, -0.05), (1.35, 2.7, -0.25)]   # from the old maple's trunk out over the swing


def build_meadow(b):
    lod = b.lod
    b.at("2+", MEADOW_PIECES.index("branch"))
    (x0, y0, z0), (x1, y1, z1) = BRANCH
    steps = 8 if lod == 0 else 4 if lod == 1 else 2
    pts = [(x0 + (x1 - x0) * k / steps, y0 + 0.45 * (k / steps) - 0.15 * (k / steps) ** 2, z0 + (z1 - z0) * k / steps) for k in range(steps + 1)]
    tube(b, pts, [0.13 - 0.09 * k / steps for k in range(steps + 1)], "timber", tone("timber", "#4a3322", 1.2), segs=7 if lod == 0 else 5 if lod == 1 else 4, caps=False, moss=0.4)
    # ---- tier 3: the tea table: a round top on a turned foot, a chair, the pot, a cup and Tomori's book
    b.at("3+", MEADOW_PIECES.index("tea"))
    segs = 14 if lod == 0 else 9 if lod == 1 else 6
    top = warm_wood(b, "#9a7048")
    b.lathe(0, 0, [(0.33, 0.6), (0.33, 0.64)], "plank", top * 0.85, segs=segs)
    b.disc(0, 0.64, 0, 0.33, "plank", top, segs=segs, sub=1)
    b.disc(0, 0.6, 0, 0.33, "plank", top * 0.6, segs=segs, up=False)
    b.lathe(0, 0, [(0.05, 0.02), (0.045, 0.3), (0.07, 0.56), (0.12, 0.6)] if lod < 2 else [(0.05, 0.0), (0.06, 0.6)], "timber", dark_wood(b, 1.25), segs=8 if lod == 0 else 5)
    for k in range(3):
        ang = 2.094 * k
        b.beam((math.cos(ang) * 0.04, 0.05, math.sin(ang) * 0.04), (math.cos(ang) * 0.3, 0.0, math.sin(ang) * 0.3), 0.05, 0.05, dark_wood(b, 1.2), chamfer=0)
    cx, cz = 0.55, 0.2
    b.box((cx, 0.38, cz), (0.32, 0.04, 0.3), warm_wood(b, "#8a6440"), strip="plank", chamfer=0.008)
    for a, c in ((-0.13, -0.12), (0.13, -0.12), (-0.13, 0.12), (0.13, 0.12)):
        tall = 0.82 if a > 0 else 0.38
        b.beam((cx + a, 0.0, cz + c), (cx + a + (0.03 if a > 0 else 0.0), tall, cz + c), 0.035, 0.035, dark_wood(b, 1.2), up=(1, 0, 0), chamfer=0)
    for y in (0.56, 0.72):
        b.box((cx + 0.155, y, cz), (0.02, 0.08, 0.28), warm_wood(b, "#8a6440"), strip="plank", chamfer=0.005)
    china = tone("paint", "#e8e0cc")
    pot_segs = 10 if lod == 0 else 6 if lod == 1 else 4
    b.lathe(-0.08, 0, [(0.06, 0.64), (0.085, 0.675), (0.08, 0.715), (0.04, 0.735), (0.0, 0.74)], "paint", china, segs=pot_segs)
    if lod < 2:
        tube(b, [(-0.005, 0.69, 0.0), (0.04, 0.705, 0.0), (0.06, 0.74, 0.0)], [0.014, 0.01, 0.007], "paint", china, segs=5, caps=False)
        b.blob((-0.08, 0.75, 0), 0.014, tone("paint", "#b23a2e"))
        b.lathe(0.13, 0.08, [(0.025, 0.64), (0.034, 0.68), (0.034, 0.685)], "paint", china, segs=6)
        b.disc(0.13, 0.672, 0.08, 0.03, "paint", tone("paint", "#8a5a2a"), segs=6)
    b.box((0.05, 0.652, -0.15), (0.14, 0.024, 0.1), tone("canvas", "#6e2a2a"), strip="canvas", ry=0.4, chamfer=0.004)
    if lod < 2:
        b.box((0.05, 0.652, -0.15), (0.13, 0.016, 0.105), tone("paint", "#efe6d2"), strip="paint", ry=0.4, chamfer=0)


SWING_BANDS = ["2+"]
SWING_DROP = 2.149   # from the bough to the seat


def build_swing(b):
    """In the frame the page swings: the bough at the origin, two ropes down to a plank seat."""
    lod = b.lod
    b.at("2+")
    hemp = tone("paint", "#c8b48a")
    for sx in (-0.2, 0.2):
        tube(b, [(sx, 0.02, 0), (sx, -SWING_DROP, 0)], 0.011, "paint", hemp, segs=4 if lod < 2 else 3, caps=False)
        if lod < 2:
            b.ring(sx, 0, 0.022, 0.022, -SWING_DROP + 0.02, -SWING_DROP + 0.07, "paint", 0, hemp * 0.8, segs=5)
    b.box((0, -SWING_DROP, 0), (0.52, 0.04, 0.2), warm_wood(b, "#8a6440"), strip="plank", chamfer=0.01 if lod == 0 else 0, sub=1)


# ------------------------------------------------------------------------------------------------ registry, export
# name: (builder, bands, piece names, parent on the page, seed, ground level for the baked occlusion)
PROPS = {
    "wheel": (build_wheel, WHEEL_BANDS, None, "wheel", 201, None),
    "works": (build_works, WORKS_BANDS, None, "house", 202, -0.02),
    "stream": (build_stream, STREAM_BANDS, STREAM_PIECES, "island", 203, 0.0),
    "garden": (build_garden, GARDEN_BANDS, None, "garden", 204, 0.0),
    "crops": (build_crops, CROP_BANDS, None, "garden", 205, 0.0),
    "moon": (build_moon, MOON_BANDS, None, "moon", 206, 0.0),
    "circle": (build_circle, CIRCLE_BANDS, CIRCLE_PIECES, "rock", 207, 0.0),
    "deck": (build_deck, DECK_BANDS, None, "island", 213, None),
    "wood": (build_wood, WOOD_BANDS, WOOD_PIECES, "island", 208, 0.0),
    "porch": (build_porch, PORCH_BANDS, None, "house", 209, PORCH_FLOOR),
    "yard": (build_yard, YARD_BANDS, YARD_PIECES, "island", 210, 0.0),
    "meadow": (build_meadow, MEADOW_BANDS, MEADOW_PIECES, "island", 211, {1: 0.0}),
    "swing": (build_swing, SWING_BANDS, None, "swing", 212, None),
    "boulder0": (boulder(11, (1.0, 1.0, 1.0), face=0.6), SHAPE_BANDS, None, "rock", 221, None),
    "boulder1": (boulder(23, (1.12, 0.92, 0.9), cuts=6, face=2.5), SHAPE_BANDS, None, "rock", 222, None),
    "boulder2": (boulder(37, (0.9, 1.08, 1.1), cuts=4, lumps=0.28, face=4.3), SHAPE_BANDS, None, "rock", 223, None),
    "boulder3": (boulder(52, (1.05, 0.86, 1.05), cuts=7, lumps=0.18, face=5.4), SHAPE_BANDS, None, "rock", 224, None),
    "pebble": (build_pebble, SHAPE_BANDS, None, "rock", 225, None),
    "mushroom": (build_mushroom, SHAPE_BANDS, None, "shape", 226, 0.0),
    "lamp": (build_lamp, LAMP_BANDS, None, "shape", 227, 0.0),
    "moonflower": (build_moonflower, SHAPE_BANDS, None, "plain", 228, None),
    "bell": (build_bell, SHAPE_BANDS, None, "plain", 229, None),
    "jaw": (build_jaw, SHAPE_BANDS, None, "plain", 230, None),
    "trapstalk": (build_trap_stalk, SHAPE_BANDS, None, "plain", 231, None),
}
SAME_ROW = {"works": "wheel", "crops": "garden", "deck": "circle"}  # props that are previewed where another stands

# the preview scene: a prop stands at x = its row; pieces are laid out near each other
ROW = {}
for _name in PROPS:
    if _name not in SAME_ROW:
        ROW[_name] = 7.0 * len(ROW)
for _name, _host in SAME_ROW.items():
    ROW[_name] = ROW[_host]
PIECE_AT = {"wheel2": (0.0, 0.0, -0.4, 0.0), "centre": (0.0, 0.0, 0.0, 0.0),
            "block": (-0.5, 0.0, 1.3, 0.0), "pile": (0.0, 0.0, 0.0, 0.0), "barrow": (1.5, 0.0, -0.92, 0.0), "kindling": (-0.7, 0.0, -1.05, 0.0), "woodlamp": (1.3, 0.0, -0.72, 0.0),
            "bench": (0.0, 0.0, 0.0, 0.0), "stump": (2.0, 0.0, 0.3, 0.0), "ringlog": (-2.2, 0.0, 0.4, 0.3), "laundry": (0.0, 0.0, -2.2, 0.0), "basket": (1.6, 0.0, -1.6, 0.0),
            "branch": (-1.5, 0.0, 0.0, 0.0), "tea": (1.0, 0.0, 0.0, 0.0)}
for _k in range(6):
    PIECE_AT[f"lantern{_k}"] = (-1.6 + 0.6 * _k, 0.0, 0.9, 0.0)
for _k in range(5):
    PIECE_AT[f"lily{_k}"] = (-1.4 + 0.5 * _k, 0.0, 1.8, 0.0)
for _k in range(STONE_COUNT):  # the stones in their ring, faces to the middle; the fallen ones a step further out
    _a = 2 * math.pi * _k / STONE_COUNT
    PIECE_AT[f"up{_k}"] = (math.cos(_a) * 1.65, 0.0, math.sin(_a) * 1.65, -_a + math.pi / 2)
    PIECE_AT[f"fall{_k}"] = (math.cos(_a) * 2.25, 0.0, math.sin(_a) * 2.25, -_a)
LIFT = {"wheel": (0.0, 1.2, 0.0), "deck": (0.0, 1.3, -3.6), "swing": (0.0, 2.6, 0.0), "boulder0": (0, 0.4, 0), "boulder1": (0, 0.4, 0), "boulder2": (0, 0.4, 0), "boulder3": (0, 0.4, 0), "pebble": (0, 1.0, 0)}


def pack(meshes, out_dir):
    """props.bin + props.json, in small.py's layout: Int16 positions (1/2048), Int8 normals, Uint16 uv (1/32768),
    Uint8 colour (1/170), Uint8 piece, Uint32 index."""
    blob = bytearray()
    header = {"meshes": {}, "posScale": 2048, "uvScale": 32768, "colScale": 170, "paintBase": STRIP_BASE["paint"][0]}

    def push(array):
        while len(blob) % 4:
            blob.append(0)
        offset = len(blob)
        blob.extend(array.tobytes())
        return offset

    for name, (arrays, bands, piece_names, parent) in meshes.items():
        assert np.abs(arrays["P"]).max() < 15.9, name
        assert arrays["UV"].min() >= 0 and arrays["UV"].max() < 1.999, (name, arrays["UV"].min(), arrays["UV"].max())
        # natural rock keeps a vertex to every corner: the page lays its uv flat on each face by the way that face looks (faceUV),
        # which needs corners no other face shares. Everything else is welded; a "plain" mesh is drawn without uv, so its uv does not keep vertices apart.
        if parent == "rock":
            packed = {"p": np.clip(np.round(arrays["P"] * 2048), -32767, 32767).astype("<i2"), "n": np.clip(np.round(arrays["N"] * 127), -127, 127).astype("i1"),
                      "uv": np.clip(np.round(arrays["UV"] * 32768), 0, 65535).astype("<u2"), "c": np.clip(np.round(arrays["C"] * 170), 0, 255).astype("u1"), "k": arrays["K"].astype("u1")}
            index = arrays["I"].astype("<u4")
        else:
            packed, index = weld(arrays, with_uv=parent != "plain")
        header["meshes"][name] = {
            "bands": bands, "pieces": piece_names, "parent": parent, "meta": arrays.get("meta"), "verts": int(len(packed["p"])), "tris": int(len(index)),
            "ranges": arrays["ranges"],
            "p": push(packed["p"]), "n": push(packed["n"]), "uv": push(packed["uv"]), "c": push(packed["c"]), "k": push(packed["k"]), "i": push(index),
        }
    with open(os.path.join(out_dir, "props.bin"), "wb") as handle:
        handle.write(blob)
    with open(os.path.join(out_dir, "props.json"), "w", encoding="utf-8") as handle:
        json.dump(header, handle)
    return header


def main(out_dir, occlusion=True, only=None, trim_dir=None):
    trim_dir = trim_dir or os.path.join(os.path.dirname(out_dir), "house")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(trim_dir, "trim_layout.json"), encoding="utf-8") as handle:
        layout = json.load(handle)
    scene = bpy.data.scenes.get("Props") or bpy.data.scenes.new("Props")
    material = SMALL["HOUSE"]["preview_material"](trim_dir)
    material.use_backface_culling = True
    SMALL["PREVIEW_ROW"].update(ROW)
    SMALL["PREVIEW_AT"].update(PIECE_AT)
    SMALL["PREVIEW_LIFT"].update(LIFT)
    meshes, report = {}, {}
    for name, (builder, bands, piece_names, parent, seed, ground) in PROPS.items():
        if only and name not in only:
            continue
        for obj in [o for o in bpy.data.objects if o.name.startswith(f"Props.{name}.")]:
            data = obj.data
            bpy.data.objects.remove(obj, do_unlink=True)
            if data.users == 0:
                bpy.data.meshes.remove(data)
        levels = []
        for lod in (0, 1, 2):
            b = Small(lod, layout, bands, seed)
            builder(b)
            assert not b.stack, name
            finish(b, ground, occlusion)
            collection = bpy.data.collections.get(f"PropsL{lod}") or bpy.data.collections.new(f"PropsL{lod}")
            if collection.name not in [c.name for c in scene.collection.children]:
                scene.collection.children.link(collection)
            obj = to_object(name, lod, b, bands, piece_names, material, collection)
            obj.name = f"Props.{name}.L{lod}"
            obj.data.name = obj.name
            levels.append(b)
        arrays = assemble(levels, bands)
        arrays["meta"] = getattr(levels[0], "meta", None)
        meshes[name] = (arrays, bands, piece_names, parent)
        report[name] = {"verts": int(len(arrays["P"])), "tris": [int(sum(c for _, c in row) // 3) for row in arrays["ranges"]],
                        "tiers": {band: [row[k][1] // 3 for row in arrays["ranges"]] for k, band in enumerate(bands)}}
    if not only:
        pack(meshes, out_dir)
    return report


def preview(names, tier, lod, camera_from, target, lens=50, size=(1100, 760), sun=(0.95, 0.0, -0.7), ground=0.0, water=None):
    """Stage props of the scene "Props" at a tier and level under a sun and return the camera that looks at them
    (Blender coordinates: x, y, z up; a prop stands at x = its row). Look through it with viewport(camera=...)."""
    scene = bpy.data.scenes["Props"]
    for obj in list(scene.objects):
        if obj.name.startswith("Preview"):
            data = obj.data
            bpy.data.objects.remove(obj, do_unlink=True)
            if isinstance(data, bpy.types.Mesh) and data.users == 0:
                bpy.data.meshes.remove(data)
    for collection in scene.collection.children:
        collection.hide_render = True
        collection.hide_viewport = True
    for part in names:
        source = bpy.data.objects[f"Props.{part}.L{lod}"]
        mesh = source.data.copy()
        bm = bmesh.new()
        bm.from_mesh(mesh)
        layer_from = bm.faces.layers.int["tier_from"]
        layer_to = bm.faces.layers.int["tier_to"]
        shown = tier[part] if isinstance(tier, dict) else tier
        doomed = [f for f in bm.faces if not (f[layer_from] <= shown < f[layer_to])]
        bmesh.ops.delete(bm, geom=doomed, context="FACES")
        bm.to_mesh(mesh)
        bm.free()
        scene.collection.objects.link(bpy.data.objects.new(f"Preview.{part}", mesh))
    planes = []
    if ground is not None:
        planes.append(("PreviewGround", ground, (0.16, 0.2, 0.06, 1), 0.95))
    if water is not None:
        planes.append(("PreviewWater", water, (0.05, 0.2, 0.26, 1), 0.25))
    for plane_name, level, colour, roughness in planes:
        mesh = bpy.data.meshes.new(plane_name)
        mesh.from_pydata([(-20, -20, level), (400, -20, level), (400, 20, level), (-20, 20, level)], [], [(0, 1, 2, 3)])
        material = bpy.data.materials.get(plane_name) or bpy.data.materials.new(plane_name)
        material.use_nodes = True
        material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = colour
        material.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = roughness
        mesh.materials.append(material)
        scene.collection.objects.link(bpy.data.objects.new(plane_name, mesh))
    light_data = bpy.data.lights.new("PreviewSun", "SUN")
    light_data.energy = 2.6
    light_data.color = (1.0, 0.93, 0.82)
    light_data.angle = 0.05
    light = bpy.data.objects.new("PreviewSun", light_data)
    light.rotation_euler = sun
    scene.collection.objects.link(light)
    camera_data = bpy.data.cameras.new("PreviewCamera")
    camera_data.lens = lens
    camera = bpy.data.objects.new("PreviewCamera", camera_data)
    camera.location = camera_from
    camera.rotation_euler = (Vector(target) - Vector(camera_from)).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(camera)
    scene.camera = camera
    world = bpy.data.worlds.get("PreviewWorld") or bpy.data.worlds.new("PreviewWorld")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.58, 0.62, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.7
    scene.world = world
    scene.view_settings.view_transform = "Standard"
    scene.render.resolution_x, scene.render.resolution_y = size
    return camera
