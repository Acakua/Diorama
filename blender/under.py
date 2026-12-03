"""The underside of the island for Dao Coi Nuoc: an upside-down cliff of soil and bedded rock on its own trim sheet
(under_sheet.py).

Run inside Blender (after under_sheet.py):
    import runpy
    runpy.run_path(r"...\\blender\\under.py")["main"](r"...\\blender\\out\\under")

Axes and units are the page's (x, y up, z; the rim is the circle of radius 13 at y = 0). From the turf down: topsoil
and subsoil with stones, roots and rootlets; then eight beds, warm stone standing proud and slate set back, each bed a
ring of faceted blocks whose undersides overhang the bed below; six fissures split the beds and show a seam of pale
violet crystal on the core behind them; shards of rock hang under the ledges, and the lowest ones close like a claw
around the heart stone. Roots grip the wall and then hang free; vines hang from the rim.

One mesh holds three levels of detail (the last one also casts the shadow). Vertex colour is a tint times the baked
occlusion. Bands: "0+" everything, "3+" the blossoms on the vines (the last tier of the zone "deep").
The page puts its own crystals at the anchors written to under.json (clusters in the fissures, the heart stone).
"""
import json
import math
import os
import random

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

R = 13.0
TILE = 10.24  # world units per U tile of the sheet (100 px per unit)
BANDS = ["0+", "3+"]
TINT_MAX = 1.5
TAU = 2 * math.pi

# depth below the rim -> radius of the body, before the lobes
PROFILE = [(0.0, 13.0), (1.25, 12.9), (2.4, 12.78), (3.6, 12.55), (5.0, 12.05), (6.3, 11.15), (7.7, 9.65), (9.0, 7.7), (10.3, 5.5), (11.5, 3.5), (12.4, 2.3)]
# bed boundaries (depth): topsoil, subsoil, then eight beds of rock
DEPTHS = [0.0, 0.62, 1.25, 2.3, 3.45, 4.95, 6.15, 7.6, 8.9, 10.25, 11.5]
KINDS = ["soil", "soil", "warm", "slate", "warm", "slate", "warm", "slate", "warm", "slate"]
STEP = {"warm": 0.2, "slate": -0.2}
STRIP_HEIGHT = {"soil": 1.76, "slate": 2.4, "warm": 2.4, "facet": 1.44, "bark": 0.64, "leaf": 0.48, "glow": 1.12}
CORE_BACK = 0.8
FISSURES = [(18, 0.30, 3, 7), (102, -0.22, 2, 5), (158, 0.18, 4, 9), (216, -0.30, 4, 8), (272, 0.24, 3, 6), (331, -0.20, 5, 9)]  # azimuth, fault, first and last bed it opens in
SPOUTS = [(1.38, 1.55), (0.72, 2.45)]  # azimuth and depth of the two thin falls of the page: a lip of rock under each


def lin(hex_colour):
    value = hex_colour.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(value[i:i + 2], 16) / 255.0
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return np.array(out)


def smooth(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


class Wave:
    """A periodic wobble around the island: a sum of sines, about -1..1."""

    def __init__(self, rng, harmonics):
        self.terms = [(k, rng.uniform(0, TAU), 1.0 / (1 + 0.45 * i)) for i, k in enumerate(harmonics)]
        self.total = sum(a for _, _, a in self.terms)

    def __call__(self, theta, shift=0.0):
        return sum(a * math.sin(k * theta + phase + shift * k * 0.2) for k, phase, a in self.terms) / self.total


class Shape:
    """Where the body is: radius by azimuth and depth, the bed boundaries, the fissures."""

    def __init__(self, rng):
        self.lobes = Wave(rng, [2, 3, 5, 8])
        self.fine = Wave(rng, [11, 17, 23])
        self.bed_waves = [Wave(rng, [2, 3, 5, 8, 13]) for _ in DEPTHS]
        self.soil_hem = Wave(rng, [5, 9, 14, 22])
        self.dip_towards = math.radians(200)
        self.fissures = []
        for degrees, fault, first, last in FISSURES:
            self.fissures.append({
                "theta": math.radians(degrees), "fault": fault, "first": first, "last": last,
                "zig": [0.0], "width": rng.uniform(0.85, 1.2),
            })
            zig = self.fissures[-1]["zig"]
            for _ in DEPTHS[1:]:
                zig.append(max(-1.3, min(1.3, zig[-1] + rng.uniform(-0.55, 0.55))))

    def centre(self, depth):
        k = max(0.0, depth / 12.0) ** 1.7
        return 1.15 * k, -0.8 * k

    def base(self, depth):
        if depth <= PROFILE[0][0]:
            return PROFILE[0][1]
        for (d0, r0), (d1, r1) in zip(PROFILE, PROFILE[1:]):
            if depth <= d1:
                t = (depth - d0) / (d1 - d0)
                return r0 + (r1 - r0) * t
        (d0, r0), (d1, r1) = PROFILE[-2], PROFILE[-1]
        return max(0.2, r1 + (r1 - r0) / (d1 - d0) * (depth - d1))

    def body(self, theta, depth):
        amp = 0.012 + 0.085 * smooth(depth / 11.0)
        return self.base(depth) * (1 + amp * self.lobes(theta, depth) + 0.012 * smooth(depth / 3.0) * self.fine(theta))

    def fault(self, theta):
        theta %= TAU
        return sum(f["fault"] for f in self.fissures if f["theta"] <= theta)

    def boundary(self, k, theta):
        if k == 0:
            return 0.0
        wave = self.bed_waves[k](theta)
        if k == 1:
            return DEPTHS[1] + 0.07 * wave
        if k == 2:
            return DEPTHS[2] + 0.2 * self.soil_hem(theta) + 0.1 * wave
        if k == len(DEPTHS) - 1:
            return DEPTHS[k] + 0.2 * wave
        # the beds dip a few degrees across the island, swell and pinch, and slip at the fissures
        dip = 0.05 * self.base(DEPTHS[k]) * math.sin(theta - self.dip_towards) * smooth((k - 2) / 2.0)
        return DEPTHS[k] + 0.3 * wave + dip + self.fault(theta)

    def point(self, theta, radius, depth):
        cx, cz = self.centre(depth)
        return np.array([cx + radius * math.cos(theta), -depth, cz + radius * math.sin(theta)])

    def out(self, theta):
        return np.array([math.cos(theta), 0.0, math.sin(theta)])


def design(seed=41):
    """Everything random is decided here, once, so the three levels of detail are the same island."""
    rng = random.Random(seed)
    S = Shape(rng)
    plan = {"shape": S, "beds": [], "shards": [], "roots": [], "rootlets": [], "vines": [], "moss": [], "stones": [], "seams": [], "crystals": []}

    # ---- the beds of rock: rings of blocks, split by the fissures
    for k in range(2, len(KINDS)):
        kind = KINDS[k]
        d_mid = (DEPTHS[k] + DEPTHS[k + 1]) / 2
        r_mid = S.base(d_mid)
        cuts = []
        for f in S.fissures:
            centre = (f["theta"] + f["zig"][k] / r_mid) % TAU
            is_open = f["first"] <= k <= f["last"] and (k == f["first"] or rng.random() < 0.8)
            width = 0.0
            if is_open:
                grow = smooth((k - f["first"] + 0.6) / 4.0)
                width = (0.3 + 0.5 * grow) * f["width"] * rng.uniform(0.7, 1.3)
            cuts.append((centre, width / r_mid / 2, is_open, f))
        cuts.sort(key=lambda c: c[0])
        blocks = []
        for i, (centre, half, is_open, f) in enumerate(cuts):
            nxt = cuts[(i + 1) % len(cuts)]
            start = centre + half
            end = nxt[0] - nxt[1] + (TAU if i == len(cuts) - 1 else 0.0)
            arc = (end - start) * r_mid
            count = max(1, round(arc / rng.uniform(1.7, 2.7)))
            weights = [rng.uniform(0.55, 1.45) for _ in range(count)]
            total = sum(weights)
            a = start
            skew_a = 0.0
            for j, w in enumerate(weights):
                b = a + (end - start) * w / total
                skew_b = 0.0 if j == count - 1 else rng.uniform(-0.24, 0.24) / r_mid
                offset = STEP[kind] + rng.uniform(-0.2, 0.24)
                proud = False
                if k <= 6 and rng.random() < 0.09:
                    offset += rng.uniform(0.3, 0.45) if k == 2 else rng.uniform(0.45, 0.85)
                    proud = True
                # a warm block now and then reaches over the slate below, or up into the bed above
                drop = rng.uniform(0.3, 0.75) if kind == "warm" and k < len(KINDS) - 1 and rng.random() < 0.18 else 0.0
                rise = rng.uniform(0.2, 0.5) if kind == "warm" and rng.random() < 0.14 else 0.0
                if drop or rise:
                    offset += 0.1
                blocks.append({
                    "a": a, "b": b, "off": offset, "proud": proud, "kind": kind, "bed": k, "skew_a": skew_a, "skew_b": skew_b, "drop": drop, "rise": rise,
                    "open_a": is_open and j == 0, "open_b": nxt[2] and j == count - 1,
                    "jit": [rng.uniform(-0.05, 0.05) for _ in range(4)], "u": rng.random(), "v": rng.random(),
                    "tone": rng.uniform(0.76, 1.12), "kink": rng.uniform(-0.08, 0.12), "seed": rng.randrange(1 << 30), "lean": rng.uniform(-0.12, 0.17),
                })
                a = b
                skew_a = skew_b
            if is_open:
                plan["seams"].append({"theta": centre, "half": half, "bed": k, "seed": rng.randrange(1 << 30)})
                if rng.random() < 0.72:
                    plan["crystals"].append({
                        "theta": centre + rng.uniform(-0.4, 0.4) * half, "bed": k, "along": rng.uniform(0.25, 0.75),
                        "size": rng.uniform(0.9, 1.4) * (0.85 + 0.45 * smooth((k - 2) / 7.0)), "count": rng.randint(4, 7), "seed": rng.randrange(1 << 30),
                        "kind": 0, "where": "seam",
                    })
        plan["beds"].append({"k": k, "kind": kind, "blocks": blocks})
    # a lip of rock under each of the page's two thin falls
    for azimuth, depth in SPOUTS:
        k = max(i for i in range(2, len(KINDS)) if DEPTHS[i] <= depth)
        bed = next(b for b in plan["beds"] if b["k"] == k)
        block = min(bed["blocks"], key=lambda q: abs(((q["a"] + q["b"]) / 2 - azimuth + math.pi) % TAU - math.pi))
        block["off"] = max(block["off"], 0.62)
        block["proud"] = True

    # ---- shards hanging under the ledges, and the claw at the bottom
    for bed in plan["beds"]:
        for block in bed["blocks"]:
            chance = 0.75 if block["proud"] else (0.34 if block["kind"] == "warm" else 0.16)
            if rng.random() < chance:
                for _ in range(rng.randint(1, 3 if block["proud"] else 2)):
                    plan["shards"].append({
                        "theta": block["a"] + (block["b"] - block["a"]) * rng.uniform(0.15, 0.85), "bed": bed["k"], "inset": rng.uniform(0.12, 0.5),
                        "length": rng.uniform(0.5, 1.45) * (1.3 if block["proud"] else 1.0), "width": rng.uniform(0.2, 0.42),
                        "lean": (rng.uniform(-0.2, 0.2), rng.uniform(-0.2, 0.2)), "sides": rng.choice([4, 5, 5]), "turn": rng.uniform(0, TAU),
                        "kink": rng.uniform(0.35, 0.65), "bend": (rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3)), "tone": rng.uniform(0.8, 1.08),
                        "kind": block["kind"], "off": block["off"], "big": False,
                    })
    for i in range(7):
        plan["shards"].append({
            "theta": i / 7 * TAU + rng.uniform(-0.25, 0.25), "bed": None, "radius": rng.uniform(1.3, 2.1), "top": rng.uniform(11.0, 11.5),
            "length": rng.uniform(2.6, 3.7) if i % 2 else rng.uniform(1.6, 2.5), "width": rng.uniform(0.7, 1.12),
            "lean": (0.0, 0.0), "sides": 5, "turn": rng.uniform(0, TAU), "kink": rng.uniform(0.4, 0.6), "bend": (rng.uniform(-0.2, 0.2), rng.uniform(-0.2, 0.2)),
            "tone": rng.uniform(0.82, 1.0), "kind": "slate" if i % 3 else "warm", "off": 0.0, "big": True, "curl": rng.uniform(0.25, 0.6),
        })
    for i in range(8):  # masses of rock hanging under the middle beds: one long shard and two or three beside it
        theta = i / 8 * TAU + rng.uniform(-0.3, 0.3)
        bed = rng.choice([4, 5, 6, 7])
        inset = rng.uniform(0.45, 0.8)
        for j in range(rng.randint(3, 4)):
            main = j == 0
            plan["shards"].append({
                "theta": theta + (0.0 if main else rng.uniform(-0.09, 0.09)), "bed": bed, "inset": inset + (0.0 if main else rng.uniform(-0.3, 0.3)),
                "length": rng.uniform(1.9, 3.1) if main else rng.uniform(0.8, 1.6), "width": rng.uniform(0.6, 0.95) if main else rng.uniform(0.3, 0.5),
                "lean": (rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15)), "sides": 5, "turn": rng.uniform(0, TAU), "kink": rng.uniform(0.35, 0.6),
                "bend": (rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3)), "tone": rng.uniform(0.82, 1.05), "kind": KINDS[bed], "off": 0.0, "big": False, "mass": True,
            })
    for _ in range(26):  # loose shards on the lower half, where the beds are small
        plan["shards"].append({
            "theta": rng.uniform(0, TAU), "bed": rng.choice([6, 7, 8, 9]), "inset": rng.uniform(0.15, 0.6),
            "length": rng.uniform(0.6, 1.7), "width": rng.uniform(0.18, 0.38), "lean": (rng.uniform(-0.25, 0.25), rng.uniform(-0.25, 0.25)),
            "sides": rng.choice([4, 5]), "turn": rng.uniform(0, TAU), "kink": rng.uniform(0.35, 0.65), "bend": (rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3)),
            "tone": rng.uniform(0.8, 1.05), "kind": rng.choice(["warm", "slate"]), "off": 0.0, "big": False,
        })

    # ---- roots: out of the soil, down the wall, then free
    for i in range(13):
        theta = i / 13 * TAU + rng.uniform(-0.16, 0.16)
        grip = rng.uniform(1.8, 5.2)
        free = rng.uniform(1.2, 3.8)
        plan["roots"].append({
            "theta": theta, "grip": grip, "free": free, "radius": rng.uniform(0.13, 0.24), "wander": [rng.uniform(-1, 1) for _ in range(24)],
            "sway": [rng.uniform(-1, 1) for _ in range(24)], "tone": rng.uniform(0.8, 1.12),
            "twigs": [{"at": rng.uniform(0.3, 0.85), "length": rng.uniform(0.6, 1.6), "side": rng.choice([-1, 1]), "drop": rng.uniform(0.4, 1.0), "jit": [rng.uniform(-1, 1) for _ in range(8)]} for _ in range(rng.randint(2, 4))],
        })
    for _ in range(44):
        plan["rootlets"].append({"theta": rng.uniform(0, TAU), "depth": rng.uniform(0.45, 1.25), "length": rng.uniform(0.25, 0.95), "jit": [rng.uniform(-1, 1) for _ in range(8)], "tone": rng.uniform(0.9, 1.3)})
    # ---- vines from the rim, with leaves and (last tier) blossoms
    for i in range(18):
        plan["vines"].append({
            "theta": i / 18 * TAU + rng.uniform(-0.14, 0.14), "length": rng.uniform(1.3, 3.6), "jit": [rng.uniform(-1, 1) for _ in range(16)],
            "leaves": [(rng.uniform(0, TAU), rng.uniform(0.75, 1.25), rng.uniform(-0.5, 0.5), rng.uniform(0.82, 1.2)) for _ in range(30)],
            "blossoms": [(rng.uniform(0.15, 1.0), rng.uniform(0, TAU), rng.uniform(0.8, 1.2)) for _ in range(5)],
        })
    # ---- moss on what faces up near the top, stones in the soil
    for bed in plan["beds"]:
        if bed["k"] > 5:
            continue
        for block in bed["blocks"]:
            if block["off"] > 0.12 and rng.random() < (0.9 if block["proud"] else 0.4):
                for _ in range(rng.randint(1, 3)):
                    plan["moss"].append({"theta": block["a"] + (block["b"] - block["a"]) * rng.uniform(0.15, 0.85), "bed": bed["k"], "off": block["off"], "size": rng.uniform(0.16, 0.34), "in": rng.uniform(0.02, 0.25), "tone": rng.uniform(0.8, 1.2)})
    for _ in range(20):
        plan["stones"].append({"theta": rng.uniform(0, TAU), "depth": rng.uniform(0.3, 1.2), "size": rng.uniform(0.1, 0.26), "squash": (rng.uniform(0.8, 1.2), rng.uniform(0.6, 0.9), rng.uniform(0.8, 1.2)), "kind": rng.choice(["warm", "warm", "slate"]), "tone": rng.uniform(0.75, 1.0), "seed": rng.randrange(1 << 30)})
    # ---- a few crystal clusters under ledges, away from the fissures (they wake at the second tier)
    for _ in range(5):
        plan["crystals"].append({"theta": rng.uniform(0, TAU), "bed": rng.randint(3, 8), "inset": rng.uniform(0.2, 0.45), "size": rng.uniform(0.6, 0.95), "count": rng.randint(3, 5), "seed": rng.randrange(1 << 30), "kind": 1, "where": "ledge"})
    return plan


# ------------------------------------------------------------------------------------------------------- the builder
class Under:
    def __init__(self, lod, layout):
        self.lod = lod
        self.layout = layout["strips"]
        self.parts = {band: {"p": [], "n": [], "uv": [], "c": [], "ao": [], "tri": []} for band in BANDS}
        self.band = BANDS[0]
        self.ao = 1.0

    def vmap(self, strip, t):
        s0, s1, _ = self.layout[strip]
        inset = 2.5 / 1024
        return s0 + inset + min(1.0, max(0.0, t)) * (s1 - s0 - 2 * inset)

    def grid(self, points, uvs, tint, hint=None, wrap=False, flat=False):
        """A patch of rows x cols points; normals are smoothed inside the patch (flat: one normal per patch).
        hint: a direction the patch should face, or a point it should face away from ("from", point)."""
        points = np.asarray(points, dtype=float)
        rows, cols = points.shape[:2]
        uvs = np.asarray(uvs, dtype=float).copy()
        uvs[:, :, 0] -= math.floor(uvs[:, :, 0].min())
        tint = np.asarray(tint, dtype=float)
        if tint.ndim < 3:
            tint = np.ones((rows, cols, 3)) * tint
        a = points[:-1, :-1]
        b = points[:-1, 1:]
        c = points[1:, 1:]
        d = points[1:, :-1]
        face = np.cross(b - a, d - a) + np.cross(d - c, b - c)
        normals = np.zeros((rows, cols, 3))
        normals[:-1, :-1] += face
        normals[:-1, 1:] += face
        normals[1:, 1:] += face
        normals[1:, :-1] += face
        if wrap:
            both = normals[:, 0] + normals[:, -1]
            normals[:, 0] = both
            normals[:, -1] = both
        if flat:
            normals[:] = face.sum(axis=(0, 1))
        lengths = np.linalg.norm(normals, axis=2, keepdims=True)
        normals = normals / np.maximum(lengths, 1e-12)
        flip = False
        if hint is not None:
            if isinstance(hint, tuple) and hint[0] == "from":
                centres = (a + b + c + d) / 4 - np.asarray(hint[1], dtype=float)
                flip = float((face * centres).sum()) < 0
            else:
                flip = float(face.sum(axis=(0, 1)) @ np.asarray(hint, dtype=float)) < 0
        if flip:
            normals = -normals
        store = self.parts[self.band]
        base = len(store["p"])
        for i in range(rows):
            for j in range(cols):
                store["p"].append(points[i, j])
                store["n"].append(normals[i, j])
                store["uv"].append(uvs[i, j])
                store["c"].append(tint[i, j])
                store["ao"].append(self.ao)
        for i in range(rows - 1):
            for j in range(cols - 1):
                p0 = base + i * cols + j
                p1, p2, p3 = p0 + 1, p0 + cols + 1, p0 + cols
                for t0, t1, t2 in ((p0, p1, p2), (p0, p2, p3)):
                    q0, q1, q2 = (points[(t - base) // cols, (t - base) % cols] for t in (t0, t1, t2))
                    if np.linalg.norm(np.cross(q1 - q0, q2 - q0)) < 1e-10:
                        continue
                    store["tri"].append((t0, t2, t1) if flip else (t0, t1, t2))

    def quad(self, pts, strip, tint, hint, u0=0.0, ulen=None, v0=0.0, v1=1.0):
        """pts: two along the bottom, then two along the top (bottom-left, bottom-right, top-right, top-left)."""
        p = [np.asarray(q, dtype=float) for q in pts]
        if ulen is None:
            ulen = (np.linalg.norm(p[1] - p[0]) + np.linalg.norm(p[2] - p[3])) / 2
        u1 = u0 + ulen / TILE
        a, b = self.vmap(strip, v0), self.vmap(strip, v1)
        self.grid([[p[0], p[1]], [p[3], p[2]]], [[(u0, a), (u1, a)], [(u0, b), (u1, b)]], tint, hint, flat=True)


BASE = {}  # mean linear colour of each strip, measured from the sheet in main()


def tone(strip, hex_colour, gain=1.0):
    return np.minimum(lin(hex_colour) / BASE[strip] * gain, TINT_MAX)


def depth_shade(depth):
    """The underside darkens and cools a little towards the bottom."""
    k = smooth(depth / 12.5)
    return np.array([1.0 - 0.44 * k, 1.0 - 0.41 * k, 1.0 - 0.32 * k])


def tube(b, pts, radii, sides, strip, tint, u0=0.0, cap=True, squash=1.0):
    """A tapering tube along pts; the strip's grain runs along it. tint: one colour, or one per point."""
    pts = [np.asarray(p, dtype=float) for p in pts]
    count = len(pts)
    tangents = []
    for i in range(count):
        t = pts[min(i + 1, count - 1)] - pts[max(i - 1, 0)]
        tangents.append(t / max(np.linalg.norm(t), 1e-9))
    helper = np.array([0.0, 1.0, 0.0]) if abs(tangents[0][1]) < 0.9 else np.array([1.0, 0.0, 0.0])
    side = np.cross(tangents[0], helper)
    side /= np.linalg.norm(side)
    rings, uvs, tints = [], [], []
    run = 0.0
    tint = np.asarray(tint, dtype=float)
    for i in range(count):
        if i:
            run += np.linalg.norm(pts[i] - pts[i - 1])
        side = side - tangents[i] * (side @ tangents[i])
        side /= max(np.linalg.norm(side), 1e-9)
        other = np.cross(tangents[i], side)
        ring, ring_uv = [], []
        for j in range(sides + 1):
            a = j / sides * TAU
            ring.append(pts[i] + (side * math.cos(a) + other * math.sin(a) * squash) * radii[i])
            ring_uv.append((u0 + run / TILE * 2.0, b.vmap(strip, j / sides)))
        rings.append(ring)
        uvs.append(ring_uv)
        colour = tint[i] if tint.ndim == 2 else tint
        tints.append([colour] * (sides + 1))
    store = b.parts[b.band]
    first_triangle = len(store["tri"])
    b.grid(rings, uvs, tints, hint=None, wrap=True)
    # the patch faces outwards when the rings turn the right way; check once and flip it if not
    first = len(store["p"]) - count * (sides + 1)
    probe = np.asarray(store["n"][first]) @ (np.asarray(store["p"][first]) - pts[0])
    if probe < 0:
        for i in range(first, len(store["n"])):
            store["n"][i] = -np.asarray(store["n"][i])
        store["tri"][first_triangle:] = [(t[0], t[2], t[1]) for t in store["tri"][first_triangle:]]


def blob(b, centre, radius, squash, strip, tint, rings=3, segs=6, seed=0, lump=0.18, hint_up=None):
    """A lumpy ball (stones in the soil, moss cushions)."""
    rng = random.Random(seed)
    centre = np.asarray(centre, dtype=float)
    points, uvs = [], []
    u0 = rng.random()
    for i in range(rings + 1):
        lat = -math.pi / 2 + math.pi * i / rings
        row, row_uv = [], []
        wobble = [1 + rng.uniform(-lump, lump) for _ in range(segs)]
        for j in range(segs + 1):
            lon = j / segs * TAU
            k = wobble[j % segs] if 0 < i < rings else 1.0
            p = np.array([math.cos(lat) * math.cos(lon) * squash[0], math.sin(lat) * squash[1], math.cos(lat) * math.sin(lon) * squash[2]]) * radius * k
            row.append(centre + p)
            row_uv.append((u0 + j / segs * radius * 4 / TILE, b.vmap(strip, 0.1 + 0.8 * i / rings)))
        points.append(row)
        uvs.append(row_uv)
    b.grid(points, uvs, tint, hint=("from", centre), wrap=True)


def soil_skin(S, theta, depth):
    """Radius of the soil's skin."""
    t = depth / max(S.boundary(2, theta), 0.3)
    bulge = 0.05 * math.sin(min(t, 1.0) * math.pi) + 0.04 * S.fine(theta + depth)
    return S.body(theta, depth) + 0.06 + bulge - 0.1 * smooth(t - 0.55)


def surface_radius(plan, theta, depth):
    """Radius of the outer face at an azimuth and depth (the blocks as flat facets)."""
    S = plan["shape"]
    if depth < S.boundary(2, theta):
        return soil_skin(S, theta, depth)
    for bed in plan["beds"]:
        k = bed["k"]
        if depth <= S.boundary(k + 1, theta) or k == len(KINDS) - 1:
            d_mid = (DEPTHS[k] + DEPTHS[k + 1]) / 2
            for block in bed["blocks"]:
                if (theta - block["a"]) % TAU <= block["b"] - block["a"]:
                    ra = S.body(block["a"], d_mid) + block["off"]
                    rb = S.body(block["b"], d_mid) + block["off"]
                    t = ((theta - block["a"]) % TAU) / max(block["b"] - block["a"], 1e-6)
                    return (ra + (rb - ra) * t) * S.body(theta, depth) / S.body(theta, d_mid) - 0.03
            return S.body(theta, depth) - 0.4
    return S.body(theta, depth)


def build(plan, lod, layout):
    b = Under(lod, layout)
    S = plan["shape"]
    warm = tone("warm", "#8f8578", 0.84)
    slate = tone("slate", "#3d4250", 1.12)
    tints = {"warm": warm, "slate": slate}
    facet = {"warm": tone("facet", "#77706a", 0.8), "slate": tone("facet", "#363a46", 0.95)}
    soil_top = tone("soil", "#4d3221", 1.0)
    soil_low = tone("soil", "#6b4a33", 1.0)
    core_tint = tone("facet", "#262229", 1.0)
    bark = tone("bark", "#54392a", 1.0)

    def surface(theta, depth):
        return surface_radius(plan, theta, depth)

    def soil_radius(theta, depth):
        return soil_skin(S, theta, depth)

    # ---- the soil: topsoil over paler subsoil with a ragged hem; each band takes the whole height of the strip,
    #      so the dark humus line of the strip also marks where the subsoil begins
    segs = (96, 48, 24)[lod]
    bands = (
        ([0.0, 0.18, 0.45, 0.75, 1.0], [0.0, 0.25, 0.55, 0.85, 1.0]),
        ([0.0, 0.5, 1.0], [0.0, 0.6, 1.0]),
        ([0.0, 1.0], [0.0, 1.0]),
    )[lod]
    b.ao = 0.9
    for band_index, fractions in enumerate(bands):
        points, uvs, colours = [], [], []
        for t in fractions:
            row, row_uv, row_c = [], [], []
            for j in range(segs + 1):
                theta = j / segs * TAU
                split_depth = S.boundary(1, theta)
                hem = S.boundary(2, theta) + 0.12
                top, bottom = (0.0, split_depth) if band_index == 0 else (split_depth, hem)
                depth = top + (bottom - top) * t
                if depth <= 0.0:
                    row.append(np.array([(R + 0.035) * math.cos(theta), 0.0, (R + 0.035) * math.sin(theta)]))
                else:
                    radius = soil_radius(theta, depth) - (0.3 if band_index == 1 and t == 1.0 else 0.0)
                    row.append(S.point(theta, radius, depth))
                row_uv.append((j / segs * 14 + band_index * 0.37, b.vmap("soil", 1.0 - t)))
                patchy = 0.9 + 0.16 * S.fine(theta * 1.7 + depth * 3)
                row_c.append((soil_top if band_index == 0 else soil_low) * patchy)
            points.append(row)
            uvs.append(row_uv)
            colours.append(row_c)
        start = len(b.parts[b.band]["p"])
        b.grid(points, uvs, colours, hint=None, wrap=True)
        ensure_outward(b, start)

    # ---- the core behind the beds: dark rock, seen only through the fissures and gaps
    cols = (64, 32, 16)[lod]
    levels = ([1.0, 1.7, 2.6, 3.6, 4.7, 5.8, 6.9, 8.0, 9.0, 10.0, 10.9, 11.6, 12.1], [1.0, 2.4, 3.9, 5.5, 7.1, 8.7, 10.2, 11.4, 12.1], [1.0, 3.2, 5.6, 8.0, 10.2, 12.1])[lod]
    points, uvs = [], []
    for depth in levels:
        row, row_uv = [], []
        for j in range(cols + 1):
            theta = j / cols * TAU
            row.append(S.point(theta, max(0.25, S.body(theta, depth) - CORE_BACK), depth))
            row_uv.append((j / cols * 6, b.vmap("facet", 0.5 + 0.4 * math.sin(depth * 1.3))))
        points.append(row)
        uvs.append(row_uv)
    start = len(b.parts[b.band]["p"])
    b.ao = 1.0
    b.grid(points, uvs, core_tint, hint=None, wrap=True)
    ensure_outward(b, start)
    cx, cz = S.centre(12.1)
    cap_points = [[S.point(j / cols * TAU, max(0.25, S.body(j / cols * TAU, 12.1) - CORE_BACK), 12.1) for j in range(cols + 1)], [np.array([cx, -12.25, cz])] * (cols + 1)]
    cap_uv = [[(j / cols, b.vmap("glow", 0.3)) for j in range(cols + 1)], [(j / cols, b.vmap("glow", 0.6)) for j in range(cols + 1)]]
    b.grid(cap_points, cap_uv, np.array([1.0, 1.0, 1.0]), hint=(0.0, -1.0, 0.0))

    # ---- the beds: every block has a face, an underside, a top, and two cheeks
    for bed in plan["beds"]:
        k = bed["k"]
        d_mid = (DEPTHS[k] + DEPTHS[k + 1]) / 2
        for block in bed["blocks"]:
            emit_block(b, S, block, k, d_mid, tints, facet, lod)

    # ---- the seam of crystal at the back of each open fissure
    for seam in plan["seams"]:
        k = seam["bed"]
        rng = random.Random(seam["seed"])
        u0 = rng.random()
        rows = (4, 2, 1)[lod]
        points, uvs = [], []
        margin = 0.06
        for i in range(rows + 1):
            t = i / rows
            row, row_uv = [], []
            for side in (-1, 1):
                theta = seam["theta"] + side * (seam["half"] + margin / S.base(DEPTHS[k]))
                top, bottom = S.boundary(k, theta) - 0.05, S.boundary(k + 1, theta) + 0.05
                depth = top + (bottom - top) * t
                row.append(S.point(theta, S.body(theta, depth) - CORE_BACK + 0.05, depth))
                row_uv.append((u0 + (side + 1) * (seam["half"] * S.base(DEPTHS[k]) + margin) / TILE, b.vmap("glow", 0.96 - 0.92 * t)))
            points.append(row)
            uvs.append(row_uv)
        b.ao = 0.55
        b.grid(points, uvs, np.array([0.62, 0.62, 0.62]), hint=S.out(seam["theta"]))

    # ---- shards
    b.ao = 1.0
    for index, shard in enumerate(plan["shards"]):
        keep = shard["big"] or shard.get("mass")
        if lod == 2 and not keep and index % 3:
            continue
        if lod == 1 and not keep and index % 4 == 3:
            continue
        emit_shard(b, S, shard, plan, facet, lod, surface)

    # ---- stones in the soil, moss on the ledges
    if lod < 2:
        b.ao = 0.8
        for index, stone in enumerate(plan["stones"]):
            if lod == 1 and index % 2:
                continue
            theta, depth = stone["theta"], stone["depth"]
            centre = S.point(theta, soil_radius(theta, depth) - stone["size"] * 0.25, depth)
            blob(b, centre, stone["size"], stone["squash"], "facet", facet[stone["kind"]] * stone["tone"] * 0.8, rings=4 if lod == 0 else 2, segs=7 if lod == 0 else 5, seed=stone["seed"], lump=0.1)
        moss_tint = tone("leaf", "#55612f", 0.6)
        for index, moss in enumerate(plan["moss"]):
            if lod == 1 and index % 2:
                continue
            k = moss["bed"]
            theta = moss["theta"]
            depth = S.boundary(k, theta) + 0.02
            radius = surface(theta, depth + 0.3) - moss["in"]
            blob(b, S.point(theta, radius, depth), moss["size"], (1.3, 0.3, 1.05), "leaf", moss_tint * moss["tone"], rings=4 if lod == 0 else 2, segs=7 if lod == 0 else 5, seed=index, lump=0.1)

    # ---- roots
    sides = (6, 4, 3)[lod]
    for index, root in enumerate(plan["roots"]):
        b.ao = 0.85
        pts, radii = [], []
        steps = 12
        theta = root["theta"]
        for i in range(steps + 1):
            t = i / steps
            depth = 0.18 + (root["grip"] - 0.18) * t
            theta += root["wander"][i] * 0.035 / max(0.4, 1 - 0.05 * depth)
            radius = surface(theta, depth) + root["radius"] * (0.35 + 0.4 * t)
            pts.append(S.point(theta, radius, depth))
            radii.append(root["radius"] * (1.0 - 0.5 * t))
        # smooth the path over the ledges, then let go of the wall
        for _ in range(2):
            pts = [pts[0]] + [(pts[i - 1] + pts[i] * 2 + pts[i + 1]) / 4 for i in range(1, len(pts) - 1)] + [pts[-1]]
        heading = pts[-1] - pts[-2]
        heading = heading / np.linalg.norm(heading)
        heading = heading * 0.4 + np.array([0.0, -1.0, 0.0]) * 0.6 + S.out(theta) * 0.22
        free_steps = 9
        point = pts[-1]
        for i in range(1, free_steps + 1):
            t = i / free_steps
            heading = heading + np.array([root["sway"][i] * 0.16, -0.1, root["sway"][i + 9] * 0.16])
            heading = heading / np.linalg.norm(heading)
            point = point + heading * root["free"] / free_steps
            pts.append(point)
            radii.append(root["radius"] * 0.5 * (1 - t) ** 1.2 + 0.012)
        if lod == 2:
            pts, radii = pts[::3] + [pts[-1]], radii[::3] + [radii[-1]]
        elif lod == 1:
            pts, radii = pts[::2] + [pts[-1]], radii[::2] + [radii[-1]]
        shade = np.array([bark * root["tone"] * depth_shade(-p[1]) for p in pts])
        tube(b, pts, radii, sides, "bark", shade, u0=index * 0.37)
        if lod == 2:
            continue
        for twig in root["twigs"][: (4 if lod == 0 else 2)]:
            at = int(twig["at"] * (len(pts) - 2))
            origin = pts[at]
            width = radii[at] * 0.55
            out = S.out(root["theta"])
            tangent = np.cross(out, np.array([0.0, 1.0, 0.0]))
            heading = tangent * twig["side"] * 0.8 + np.array([0.0, -twig["drop"], 0.0]) + out * 0.15
            twig_pts, twig_radii = [origin], [width]
            point = origin
            twig_steps = 5 if lod == 0 else 3
            for i in range(1, twig_steps + 1):
                heading = heading + np.array([twig["jit"][i] * 0.2, -0.22, twig["jit"][i + 2] * 0.2])
                heading = heading / np.linalg.norm(heading)
                point = point + heading * twig["length"] / twig_steps
                twig_pts.append(point)
                twig_radii.append(width * (1 - i / twig_steps) ** 1.1 + 0.008)
            tube(b, twig_pts, twig_radii, 4 if lod == 0 else 3, "bark", bark * root["tone"] * depth_shade(-origin[1]), u0=index * 0.21)
    # ---- rootlets under the soil
    if lod < 2:
        b.ao = 0.6
        for index, rootlet in enumerate(plan["rootlets"]):
            if lod == 1 and index % 3:
                continue
            theta, depth = rootlet["theta"], rootlet["depth"]
            point = S.point(theta, soil_radius(theta, depth) - 0.03, depth)
            heading = S.out(theta) * 0.5 + np.array([0.0, -0.8, 0.0])
            pts, radii = [point], [0.022]
            for i in range(1, 5):
                heading = heading + np.array([rootlet["jit"][i] * 0.3, -0.35, rootlet["jit"][i + 3] * 0.3])
                heading = heading / np.linalg.norm(heading)
                point = point + heading * rootlet["length"] / 4
                pts.append(point)
                radii.append(0.022 * (1 - i / 4) + 0.006)
            tube(b, pts, radii, 3, "bark", bark * rootlet["tone"] * 1.15, u0=index * 0.13)

    # ---- vines with leaves; blossoms at the last tier
    leaf_tint = tone("leaf", "#4f6b2c", 0.8)
    stem_tint = tone("leaf", "#4a5a2a", 0.8)
    for index, vine in enumerate(plan["vines"]):
        if lod == 2 or (lod == 1 and index % 2):
            continue
        b.band = "0+"
        b.ao = 0.5
        theta = vine["theta"]
        steps = 10 if lod == 0 else 5
        pts, radii = [], []
        for i in range(steps + 1):
            t = i / steps
            depth = 0.02 + vine["length"] * t
            hug = surface(theta, min(depth, 1.3)) + 0.05
            drift = 0.06 * vine["jit"][i % 16] * t
            radius = hug + 0.1 * t + (0.12 * (depth - 1.3) if depth > 1.3 else 0.0) * 0.3
            pts.append(S.point(theta + drift / 12.0, radius, depth))
            radii.append(0.024 * (1 - 0.6 * t))
        tube(b, pts, radii, 3, "leaf", stem_tint, u0=index * 0.31)
        leaf_count = len(vine["leaves"]) if lod == 0 else 12
        for n in range(leaf_count):
            turn, size, tilt, shade = vine["leaves"][n]
            t = (n + 0.6) / leaf_count
            at = t * (len(pts) - 1)
            i = min(int(at), len(pts) - 2)
            origin = pts[i] + (pts[i + 1] - pts[i]) * (at - i)
            out = S.out(theta)
            tangent = np.cross(out, np.array([0.0, 1.0, 0.0]))
            direction = out * (0.55 + 0.3 * math.cos(turn)) + tangent * math.sin(turn) * 0.9 + np.array([0.0, -0.75 + tilt * 0.4, 0.0])
            direction = direction / np.linalg.norm(direction)
            length = (0.15 if lod == 0 else 0.23) * size
            across = np.cross(direction, out)
            across = across / max(np.linalg.norm(across), 1e-9) * length * 0.3
            tip = origin + direction * length
            mid = origin + direction * length * 0.36 + out * 0.02
            u = n * 0.173
            b.grid([[origin, mid - across], [mid + across, tip]], [[(u, b.vmap("leaf", 0.1)), (u + 0.02, b.vmap("leaf", 0.5))], [(u + 0.02, b.vmap("leaf", 0.5)), (u + 0.04, b.vmap("leaf", 0.9))]],
                   leaf_tint * shade, hint=out + np.array([0.0, -0.4, 0.0]))
        b.band = "3+"
        b.ao = 0.0
        for where, turn, size in vine["blossoms"][: (5 if lod == 0 else 3)]:
            at = where * (len(pts) - 1)
            i = min(int(at), len(pts) - 2)
            origin = pts[i] + (pts[i + 1] - pts[i]) * (at - i) + S.out(theta) * 0.05
            emit_blossom(b, origin, S.out(theta), 0.075 * size * (1.0 if lod == 0 else 1.35), turn)
    b.band = "0+"
    return b


def ensure_outward(b, first):
    """Flip a patch that was built facing the axis (the soil skin and the core are rings around it)."""
    store = b.parts[b.band]
    p = np.asarray(store["p"][first + 1])
    n = np.asarray(store["n"][first + 1])
    radial = np.array([p[0], 0.0, p[2]])
    if n @ radial >= 0:
        return
    for i in range(first, len(store["n"])):
        store["n"][i] = -np.asarray(store["n"][i])
    for i, t in enumerate(store["tri"]):
        if t[0] >= first:
            store["tri"][i] = (t[0], t[2], t[1])


def emit_block(b, S, block, k, d_mid, tints, facet, lod):
    kind = block["kind"]
    a, c = block["a"], block["b"]
    jit = block["jit"]
    shade = depth_shade(d_mid)
    reach_in = block["off"] + CORE_BACK + 0.12

    def angle(side, bottom):
        """The joints lean: a block's edge is at one azimuth at the top and another at the bottom."""
        return (c if side else a) + (-1 if bottom else 1) * block["skew_b" if side else "skew_a"]

    def corner(side, bottom, inward=0.0):
        theta = angle(side, bottom)
        depth = S.boundary(k + (1 if bottom else 0), theta) + jit[(2 if bottom else 0) + side] + (block["drop"] if bottom else -block["rise"])
        radius = (S.body(theta, d_mid) + block["off"]) * S.body(theta, depth) / S.body(theta, d_mid) - inward
        if inward < 0.2:  # the face leans: its foot stands out or in from its head
            radius += -block["lean"] if bottom else block["lean"]
        return S.point(theta, radius, depth)

    arc = (c - a) * S.base(d_mid)
    height = DEPTHS[k + 1] - DEPTHS[k] + block["drop"] + block["rise"]
    v_span = min(0.96, height / STRIP_HEIGHT[kind])
    v0 = block["v"] * (1.0 - v_span)
    u0 = a / TAU * 8 + block["u"] * 0.2
    tint = tints[kind] * block["tone"] * shade
    out = S.out((a + c) / 2)
    soil_wash = np.array([0.74, 0.64, 0.54])

    def stain(s):
        """Soil washes down the face of the first bed under it."""
        if k != 2:
            return np.ones(3)
        return soil_wash + (1 - soil_wash) * smooth(s * 1.25)

    b.ao = 1.0
    if lod == 0:
        bevel = 0.1
        edge_t = min(0.14, 0.24 / max(arc, 0.4))
        ts = [0.0, edge_t, 0.5, 1.0 - edge_t, 1.0]
        ss = [0.0, 0.12, 0.88, 1.0]
        points, uvs = [], []
        for si, s in enumerate(ss):
            row, row_uv = [], []
            for ti, t in enumerate(ts):
                theta = a + (c - a) * t
                top = corner(0, False) * (1 - t) + corner(1, False) * t
                bottom = corner(0, True) * (1 - t) + corner(1, True) * t
                p = top * (1 - s) + bottom * s
                if si in (0, len(ss) - 1) or ti in (0, len(ts) - 1):
                    p = p - S.out(theta) * bevel
                if ti == 2:
                    p = p + S.out(theta) * block["kink"]
                row.append(p)
                row_uv.append((u0 + t * arc / TILE, b.vmap(kind, v0 + v_span * (1 - s))))
            points.append(row)
            uvs.append(row_uv)
        b.grid(points, uvs, [[tint * stain(s)] * len(ts) for s in ss], hint=out)
        face_in = bevel
    else:
        a_uv, c_uv = u0, u0 + arc / TILE
        low, high = b.vmap(kind, v0), b.vmap(kind, v0 + v_span)
        b.grid([[corner(0, True), corner(1, True)], [corner(0, False), corner(1, False)]], [[(a_uv, low), (c_uv, low)], [(a_uv, high), (c_uv, high)]], [[tint * stain(1.0)] * 2, [tint * stain(0.0)] * 2], hint=out)
        face_in = 0.0
    side_tint = facet[kind] * block["tone"] * shade
    mossy = tone("facet", "#4b4a2a", 0.8)
    fu = block["u"] * 0.7
    # underside and top
    for bottom in (True, False):
        if lod == 2 and not bottom and not block["proud"]:
            continue
        ledge_tint = side_tint * 0.86 if bottom else (mossy * block["tone"] if k == 2 else side_tint * 1.05)
        b.quad([corner(0, bottom, reach_in), corner(1, bottom, reach_in), corner(1, bottom, face_in), corner(0, bottom, face_in)], "facet",
               ledge_tint, (0.0, -1.0, 0.0) if bottom else (0.0, 1.0, 0.0), u0=fu, v0=0.05, v1=min(0.95, 0.05 + reach_in / STRIP_HEIGHT["facet"]))
    # cheeks (at the far level only those beside an open fissure)
    for side, is_open, sign in ((0, block["open_a"], -1), (1, block["open_b"], 1)):
        if lod == 2 and not is_open:
            continue
        theta = c if side else a
        tangent = np.array([-math.sin(theta), 0.0, math.cos(theta)]) * sign
        top_out, bottom_out = corner(side, False, face_in), corner(side, True, face_in)
        top_in, bottom_in = corner(side, False, reach_in), corner(side, True, reach_in)
        if is_open:
            b.ao = 0.7
            outer, inner = b.vmap("glow", 0.02), b.vmap("glow", 0.4)
            deep_in, mouth = np.array([0.6, 0.6, 0.6]), np.array([0.07, 0.07, 0.07])
            b.grid([[bottom_in, bottom_out], [top_in, top_out]], [[(fu, inner), (fu, outer)], [(fu + height / TILE, inner), (fu + height / TILE, outer)]], [[deep_in, mouth], [deep_in, mouth]], hint=tangent, flat=True)
            b.ao = 1.0
        else:
            b.quad([bottom_in, bottom_out, top_out, top_in], "facet", side_tint * 0.92, tangent, u0=fu + 0.3, v0=0.05, v1=min(0.95, 0.05 + height / STRIP_HEIGHT["facet"]))


def emit_shard(b, S, shard, plan, facet, lod, surface):
    theta = shard["theta"]
    if shard["big"]:
        cx, cz = S.centre(shard["top"])
        top = np.array([cx + shard["radius"] * math.cos(theta), -shard["top"], cz + shard["radius"] * math.sin(theta)])
        inward = -S.out(theta)
        axis = np.array([0.0, -1.0, 0.0]) + inward * 0.12
        curl = inward * min(shard["curl"], (shard["radius"] - 0.3) / shard["length"])
    else:
        k = shard["bed"]
        depth = S.boundary(k + 1, theta) - 0.06
        radius = surface(theta, depth - 0.1) - shard["inset"]
        top = S.point(theta, radius, depth)
        axis = np.array([shard["lean"][0], -1.0, shard["lean"][1]])
        curl = np.zeros(3)
    axis = axis / np.linalg.norm(axis)
    helper = np.array([1.0, 0.0, 0.0])
    side = np.cross(axis, helper)
    side /= np.linalg.norm(side)
    other = np.cross(axis, side)
    sides = shard["sides"] if lod == 0 else (4 if lod == 1 else 3)
    length, width = shard["length"], shard["width"]
    middle = top + axis * length * shard["kink"] + (side * shard["bend"][0] + other * shard["bend"][1]) * width + curl * length * 0.25
    tip = top + axis * length + (side * shard["bend"][0] + other * shard["bend"][1]) * width * 1.8 + curl * length
    levels = [(top - axis * 0.25, width * 1.08), (top + axis * 0.02, width), (middle, width * 0.62), (tip, 0.012)] if lod < 2 else [(top - axis * 0.2, width), (middle, width * 0.62), (tip, 0.012)]
    rng = random.Random(int(shard["turn"] * 1e6))
    u0 = rng.random()
    tint = facet[shard["kind"]] * shard["tone"] * 1.12 * depth_shade(-top[1])
    wobble = [1 + rng.uniform(-0.22, 0.22) for _ in range(sides)]
    points, uvs = [], []
    for i, (centre, radius) in enumerate(levels):
        row, row_uv = [], []
        for j in range(sides + 1):
            angle = shard["turn"] + j / sides * TAU
            row.append(centre + (side * math.cos(angle) + other * math.sin(angle)) * radius * wobble[j % sides])
            row_uv.append((u0 + j / sides * width * 5 / TILE, b.vmap("facet", 0.92 - 0.84 * i / (len(levels) - 1))))
        points.append(row)
        uvs.append(row_uv)
    # hard edges between the faces of a shard: one strip per side
    for j in range(sides):
        strip_points = [[row[j], row[j + 1]] for row in points]
        strip_uvs = [[row[j], row[j + 1]] for row in uvs]
        centre_line = (levels[0][0] + levels[-1][0]) / 2
        b.grid(strip_points, strip_uvs, tint * (0.9 + 0.2 * ((j * 7) % 3) / 2), hint=("from", centre_line))


def emit_blossom(b, origin, out, size, turn):
    """A five-petalled star, pale on the glowing strip."""
    tangent = np.cross(out, np.array([0.0, 1.0, 0.0]))
    up = np.cross(tangent, out)
    tint = np.array([1.45, 1.4, 1.35])
    for i in range(5):
        a0 = turn + i / 5 * TAU
        a1 = a0 + TAU / 10
        a2 = a0 + TAU / 5
        tip = origin + (tangent * math.cos(a1) + up * math.sin(a1)) * size + out * size * 0.25
        left = origin + (tangent * math.cos(a0) + up * math.sin(a0)) * size * 0.45 + out * size * 0.1
        right = origin + (tangent * math.cos(a2) + up * math.sin(a2)) * size * 0.45 + out * size * 0.1
        u = 0.07 * i
        b.grid([[origin, right], [left, tip]], [[(u, b.vmap("glow", 0.42)), (u + 0.01, b.vmap("glow", 0.5))], [(u + 0.01, b.vmap("glow", 0.5)), (u + 0.02, b.vmap("glow", 0.58))]], tint, hint=out)


# ------------------------------------------------------------------------------------------------------------ finish
def finish(b, occlusion=True):
    stores = b.parts
    for store in stores.values():
        store["P"] = np.array(store["p"], dtype=np.float64).reshape(-1, 3)
        store["N"] = np.array(store["n"], dtype=np.float64).reshape(-1, 3)
        store["C"] = np.array(store["c"], dtype=np.float64).reshape(-1, 3)
        store["UV"] = np.array(store["uv"], dtype=np.float64).reshape(-1, 2)
        store["T"] = np.array(store["tri"], dtype=np.int64).reshape(-1, 3)
        lengths = np.linalg.norm(store["N"], axis=1)
        store["N"] = store["N"] / np.maximum(lengths, 1e-9)[:, None]
    if not occlusion:
        return
    base_store = stores["0+"]
    bvh = BVHTree.FromPolygons([Vector(p) for p in base_store["P"]], [tuple(int(i) for i in t) for t in base_store["T"]])
    rng = np.random.default_rng(5)
    rays = []
    while len(rays) < 18:
        v = rng.normal(size=3)
        v /= np.linalg.norm(v)
        if v[2] > 0.12:
            rays.append(v)
    rays = np.array(rays)
    weight_total = rays[:, 2].sum()
    reach = 1.7
    for store in stores.values():
        P, N, C = store["P"], store["N"], store["C"]
        for i in range(len(P)):
            if store["ao"][i] <= 0:
                continue
            n = N[i]
            helper = np.array([0.0, 1.0, 0.0]) if abs(n[1]) < 0.9 else np.array([1.0, 0.0, 0.0])
            t1 = np.cross(n, helper)
            t1 /= np.linalg.norm(t1)
            t2 = np.cross(n, t1)
            origin = Vector(P[i] + n * 0.03)
            blocked = 0.0
            for ray in rays:
                d = t1 * ray[0] + t2 * ray[1] + n * ray[2]
                hit = bvh.ray_cast(origin, Vector(d), reach)
                if hit[0] is not None:
                    blocked += ray[2] * (1.0 - hit[3] / reach) ** 0.6
            C[i] *= 1.0 - 0.72 * store["ao"][i] * blocked / weight_total


def assemble(levels):
    positions, normals, uvs, colours, indices, ranges = [], [], [], [], [], []
    base = start = 0
    for b in levels:
        row = []
        for band in BANDS:
            store = b.parts[band]
            if len(store["P"]):
                positions.append(store["P"])
                normals.append(store["N"])
                uvs.append(store["UV"])
                colours.append(store["C"])
                indices.append(store["T"] + base)
            row.append([start * 3, len(store["T"]) * 3])
            start += len(store["T"])
            base += len(store["P"])
        ranges.append(row)
    return {"P": np.concatenate(positions), "N": np.concatenate(normals), "UV": np.concatenate(uvs), "C": np.concatenate(colours), "I": np.concatenate(indices), "ranges": ranges}


def anchors(plan):
    """Where the page grows its crystals: clusters (point, outward direction, size, count, kind, seed) and the heart."""
    S = plan["shape"]
    clusters = []
    for crystal in plan["crystals"]:
        theta = crystal["theta"]
        if crystal["where"] == "seam":
            k = crystal["bed"]
            depth = S.boundary(k, theta) + (S.boundary(k + 1, theta) - S.boundary(k, theta)) * crystal["along"]
            radius = S.body(theta, depth) - CORE_BACK + 0.22
            slope = np.array([math.cos(theta), -0.55, math.sin(theta)])
        else:
            depth = S.boundary(crystal["bed"] + 1, theta) + 0.03
            radius = surface_radius(plan, theta, depth - 0.25) - crystal["inset"]
            slope = np.array([math.cos(theta) * 0.3, -1.0, math.sin(theta) * 0.3])
        p = S.point(theta, radius, depth)
        slope /= np.linalg.norm(slope)
        clusters.append({"p": [round(float(v), 3) for v in p], "n": [round(float(v), 3) for v in slope], "s": round(crystal["size"], 3), "count": crystal["count"], "kind": crystal["kind"], "seed": crystal["seed"] % 100000})
    cx, cz = S.centre(12.2)
    return {"clusters": clusters, "heart": [round(cx, 3), -12.05, round(cz, 3)]}


def pack(arrays, extra, out_dir):
    """under.bin + under.json: Int16 positions (1/2048), Int8 normals, Uint16 uv (1/4096), Uint8 colour (1/170), Uint32 index."""
    blob = bytearray()

    def push(array):
        while len(blob) % 4:
            blob.append(0)
        offset = len(blob)
        blob.extend(array.tobytes())
        return offset

    assert np.abs(arrays["P"]).max() < 15.9, np.abs(arrays["P"]).max()
    assert arrays["UV"].min() >= 0 and arrays["UV"].max() < 15.9, (arrays["UV"].min(), arrays["UV"].max())
    header = {
        "posScale": 2048, "uvScale": 4096, "colScale": 170, "bands": BANDS, "verts": int(len(arrays["P"])), "tris": int(len(arrays["I"])), "ranges": arrays["ranges"],
        "p": push(np.clip(np.round(arrays["P"] * 2048), -32767, 32767).astype("<i2")),
        "n": push(np.clip(np.round(arrays["N"] * 127), -127, 127).astype("i1")),
        "uv": push(np.clip(np.round(arrays["UV"] * 4096), 0, 65535).astype("<u2")),
        "c": push(np.clip(np.round(arrays["C"] * 170), 0, 255).astype("u1")),
        "i": push(arrays["I"].astype("<u4")),
    }
    header.update(extra)
    with open(os.path.join(out_dir, "under.bin"), "wb") as handle:
        handle.write(blob)
    with open(os.path.join(out_dir, "under.json"), "w", encoding="utf-8") as handle:
        json.dump(header, handle)
    return header


# ------------------------------------------------------------------------------------------------ previews in Blender
def preview_material(out_dir):
    mat = bpy.data.materials.get("UnderTrim") or bpy.data.materials.new("UnderTrim")
    mat.use_nodes = True
    mat.use_backface_culling = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.92
    albedo = nodes.new("ShaderNodeTexImage")
    albedo.image = bpy.data.images.load(os.path.join(out_dir, "under_albedo.png"), check_existing=True)
    albedo.image.reload()
    normal_image = nodes.new("ShaderNodeTexImage")
    normal_image.image = bpy.data.images.load(os.path.join(out_dir, "under_normal.png"), check_existing=True)
    normal_image.image.reload()
    normal_image.image.colorspace_settings.name = "Non-Color"
    normal_map = nodes.new("ShaderNodeNormalMap")
    colour = nodes.new("ShaderNodeVertexColor")
    colour.layer_name = "Col"
    mix = nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs["Factor"].default_value = 1.0
    links.new(albedo.outputs["Color"], mix.inputs["A"])
    links.new(colour.outputs["Color"], mix.inputs["B"])
    links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
    links.new(normal_image.outputs["Color"], normal_map.inputs["Color"])
    links.new(normal_map.outputs["Normal"], bsdf.inputs["Normal"])
    links.new(bsdf.outputs[0], out.inputs[0])
    return mat


def to_object(lod, b, material, collection):
    """The level as one Blender object (Blender axes x, -z, y); every face tagged with the first tier it shows at."""
    P, N, UV, C, I, tier = [], [], [], [], [], []
    base = 0
    for band in BANDS:
        store = b.parts[band]
        if not len(store["P"]):
            continue
        P.append(store["P"])
        N.append(store["N"])
        UV.append(store["UV"])
        C.append(store["C"])
        I.append(store["T"] + base)
        tier.extend([int(band[0])] * len(store["T"]))
        base += len(store["P"])
    P, N, UV, C, I = (np.concatenate(a) for a in (P, N, UV, C, I))
    mesh = bpy.data.meshes.new(f"Under.L{lod}")
    mesh.vertices.add(len(P))
    mesh.vertices.foreach_set("co", np.stack([P[:, 0], -P[:, 2], P[:, 1]], axis=1).astype(np.float32).ravel())
    mesh.loops.add(I.size)
    mesh.loops.foreach_set("vertex_index", I.astype(np.int32).ravel())
    mesh.polygons.add(len(I))
    mesh.polygons.foreach_set("loop_start", np.arange(0, I.size, 3, dtype=np.int32))
    mesh.polygons.foreach_set("loop_total", np.full(len(I), 3, dtype=np.int32))
    mesh.update()
    mesh.uv_layers.new(name="UVMap").data.foreach_set("uv", UV[I.ravel()].astype(np.float32).ravel())
    colour = mesh.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    rgba = np.ones((len(P), 4), dtype=np.float32)
    rgba[:, :3] = C
    colour.data.foreach_set("color", rgba.ravel())
    mesh.normals_split_custom_set(np.stack([N[:, 0], -N[:, 2], N[:, 1]], axis=1)[I.ravel()].astype(np.float32).tolist())
    mesh.materials.append(material)
    mesh.attributes.new("tier_from", "INT", "FACE").data.foreach_set("value", tier)
    obj = bpy.data.objects.new(f"Under.L{lod}", mesh)
    collection.objects.link(obj)
    return obj


def measure_strips(out_dir, layout):
    """Mean linear colour of every strip of the sheet, for tone()."""
    image = bpy.data.images.load(os.path.join(out_dir, "under_albedo.png"), check_existing=True)
    image.reload()
    width, height = image.size
    pixels = np.empty(width * height * 4, dtype=np.float32)
    image.pixels.foreach_get(pixels)
    pixels = pixels.reshape(height, width, 4)[:, :, :3]
    linear = np.where(pixels <= 0.04045, pixels / 12.92, ((pixels + 0.055) / 1.055) ** 2.4) if image.colorspace_settings.name == "sRGB" else pixels
    for name, (s0, s1, _) in layout["strips"].items():
        rows = linear[int(s0 * height) + 3:int(s1 * height) - 3]
        BASE[name] = rows.reshape(-1, 3).mean(axis=0).astype(np.float64)
    BASE["glow"] = np.array([1.0, 1.0, 1.0])
    return {k: [round(float(c), 4) for c in v] for k, v in BASE.items()}


def main(out_dir, occlusion=True):
    with open(os.path.join(out_dir, "under_layout.json"), encoding="utf-8") as handle:
        layout = json.load(handle)
    base = measure_strips(out_dir, layout)
    scene = bpy.data.scenes.get("Under") or bpy.data.scenes.new("Under")
    for obj in [o for o in scene.objects if o.name.startswith("Under.")]:
        data = obj.data
        bpy.data.objects.remove(obj, do_unlink=True)
        if data.users == 0:
            bpy.data.meshes.remove(data)
    material = preview_material(out_dir)
    plan = design()
    levels, report = [], {"base": base}
    for lod in (0, 1, 2):
        b = build(plan, lod, layout)
        finish(b, occlusion)
        collection = bpy.data.collections.get(f"UnderL{lod}") or bpy.data.collections.new(f"UnderL{lod}")
        if collection.name not in [c.name for c in scene.collection.children]:
            scene.collection.children.link(collection)
        to_object(lod, b, material, collection)
        levels.append(b)
        report[f"L{lod}"] = {band: len(b.parts[band]["T"]) for band in BANDS}
    arrays = assemble(levels)
    header = pack(arrays, {"anchors": anchors(plan), "tile": TILE}, out_dir)
    report["verts"] = header["verts"]
    report["clusters"] = len(header["anchors"]["clusters"])
    report["blocks"] = sum(len(bed["blocks"]) for bed in plan["beds"])
    return report
