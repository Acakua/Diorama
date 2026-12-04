"""The island's pines, built in Blender: three variants, each at three levels of detail.

    blender_script:  runpy.run_path(r"...\\blender\\pines.py")["main"](r"...\\blender\\out\\pines")
    then:            python blender/pack_pines.py

A pine is a bent trunk with four or five tiers of drooping boughs, shorter on one side (+X, which the page turns towards
the island's rim), with gaps where the trunk shows, and a leader that leans. Model height is HEIGHT; the page scales it.

Level 0: every bough is a short fan that divides into two or three narrow sprays of needles (a ridge, two hanging flanks,
a point; a dark keel and underside), in two layers per tier; the leader is a slim bud with two whorls of upswept shoots.
Level 1: each tier is two skirts, as the two layers of boughs: their rims follow the tips of some of the same boughs;
a small skirt for the crown and a slim spire for the leader. Its triangle count is held at MIDDLE_BUDGET (the low quality level).
Two tiers of it are open on one side (A1): where the full level leaves boughs out, both skirts of the tier stop for about a
quarter of the way round, on two different sides of the tree, so that from below it does not read as a stack of pointed roofs.
Level 2: every other tip, no middle ring, a stout cone for the top.
Vertex colour: needle or bark colour times occlusion ray-cast against the tree itself (inner tiers dark, upper rims light).
UV: u = how much the point sways in the wind, v = how much snow it holds (the upper faces of the boughs).

Objects land in the collection "Pines" (replaced on every run); pines.json in the out folder holds the arrays in the
page's axes (y up).
"""
import json
import math
import os
import random

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HEIGHT = 6.0
COLLECTION = "Pines"
SCENE = "Scene"     # the preview scene with the pines' lights and cameras; the scene in view when there is none of that name


def linear(hexa):
    """An sRGB hex colour as linear RGB."""
    out = []
    for k in (1, 3, 5):
        c = int(hexa[k:k + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return Vector(out)


# the art direction's needle colour is #2c4f33: dark within, lighter on the upper rims. The page's noon sun is strong, so the
# paint is kept a step under what should show on screen (COOL also pulls it from yellow-green towards the cool dark of a fir)
COOL = Vector((0.70, 0.76, 0.86))


def needle(hexa):
    colour = linear(hexa)
    return Vector((colour.x * COOL.x, colour.y * COOL.y, colour.z * COOL.z))


NEEDLE_UNDER = needle("#14261c")
NEEDLE_DEEP = needle("#1e3a28")     # where a bough leaves the trunk
NEEDLE_BASE = needle("#2c4f33")
NEEDLE_MID = needle("#31583a")
NEEDLE_RIM = needle("#44703f")      # the lit upper rim
NEEDLE_TIP = needle("#5b8a49")      # a warm touch on the tips of the upper tiers
BARK = linear("#54392a")            # the art direction's bark colour
BARK_FOOT = linear("#3b281d")

# t: height of the tier on the trunk (0..1); r: reach of its boughs; droop: how far the tips hang below the root;
# n: boughs in the lower layer; m: shorter boughs laid over them; skip: lower boughs left out (the trunk shows there)
VARIANTS = {
    "A": {  # tall and slim, six tiers
        "seed": 11, "girth": 1.0, "asym": 0.24, "lean": (-0.10, 0.05), "wobble": (0.07, 0.05, 0.9, 0.4), "tip": (0.22, -0.10),
        "tiers": [
            {"t": 0.185, "r": 1.62, "droop": 0.74, "n": 15, "m": 10, "skip": (6, 7)},
            {"t": 0.335, "r": 1.42, "droop": 0.66, "n": 13, "m": 9, "skip": ()},
            {"t": 0.475, "r": 1.19, "droop": 0.58, "n": 12, "m": 8, "skip": (2, 3)},
            {"t": 0.600, "r": 0.95, "droop": 0.50, "n": 10, "m": 7, "skip": ()},
            {"t": 0.715, "r": 0.72, "droop": 0.40, "n": 8, "m": 6, "skip": (5,)},
            {"t": 0.815, "r": 0.50, "droop": 0.30, "n": 7, "m": 5, "skip": ()},
        ],
        "crown": {"t": 0.895, "r": 0.33, "n": 7},
    },
    "B": {  # broad and heavy, five tiers, a wide gap on one side
        "seed": 23, "girth": 1.12, "asym": 0.28, "lean": (-0.06, -0.09), "wobble": (0.06, 0.08, 0.7, 2.1), "tip": (-0.16, 0.24),
        "tiers": [
            {"t": 0.200, "r": 1.80, "droop": 0.84, "n": 15, "m": 10, "skip": (9,)},
            {"t": 0.380, "r": 1.54, "droop": 0.76, "n": 14, "m": 9, "skip": (1, 2, 3)},
            {"t": 0.545, "r": 1.24, "droop": 0.64, "n": 12, "m": 8, "skip": ()},
            {"t": 0.690, "r": 0.92, "droop": 0.50, "n": 10, "m": 7, "skip": (5, 6)},
            {"t": 0.805, "r": 0.60, "droop": 0.34, "n": 8, "m": 5, "skip": ()},
        ],
        "crown": {"t": 0.890, "r": 0.36, "n": 7},
    },
    "C": {  # young and crooked: uneven spacing, the top leans well over
        "seed": 37, "girth": 0.92, "asym": 0.32, "lean": (-0.16, 0.10), "wobble": (0.10, 0.07, 1.15, 4.0), "tip": (0.36, 0.16),
        "tiers": [
            {"t": 0.210, "r": 1.56, "droop": 0.74, "n": 14, "m": 9, "skip": (8,)},
            {"t": 0.365, "r": 1.42, "droop": 0.70, "n": 13, "m": 9, "skip": ()},
            {"t": 0.540, "r": 1.08, "droop": 0.58, "n": 11, "m": 7, "skip": (0, 1)},
            {"t": 0.690, "r": 0.82, "droop": 0.46, "n": 9, "m": 6, "skip": ()},
            {"t": 0.810, "r": 0.54, "droop": 0.32, "n": 7, "m": 5, "skip": ()},
        ],
        "crown": {"t": 0.893, "r": 0.34, "n": 7},
    },
}


def smooth(a, b, x):
    k = max(0.0, min(1.0, (x - a) / (b - a)))
    return k * k * (3 - 2 * k)


class Tree:
    """Vertices and triangles of one pine at one level, with what the colouring needs to know about each vertex."""

    def __init__(self):
        self.co, self.base, self.role, self.snow, self.sway, self.soft, self.tris = [], [], [], [], [], [], []

    def vert(self, co, base, role, snow=0.0, sway=0.0, soft=None):
        self.co.append(Vector(co))
        self.base.append(Vector(base))
        self.role.append(role)
        self.snow.append(snow)
        self.sway.append(sway)
        self.soft.append(soft)
        return len(self.co) - 1

    def tri(self, a, b, c, towards):
        """A triangle wound so that it faces the direction given."""
        normal = (self.co[b] - self.co[a]).cross(self.co[c] - self.co[a])
        self.tris.append((a, b, c) if normal.dot(towards) >= 0 else (a, c, b))


def axis(spec, t):
    """The trunk's middle at height t (0..1): a lean, a slow wobble, and the leader bending over."""
    lean, (wx, wy, turns, phase), tip = spec["lean"], spec["wobble"], spec["tip"]
    x = lean[0] * t * t + wx * math.sin(t * math.tau * turns + phase) * min(1.0, t * 3)
    y = lean[1] * t * t + wy * math.sin(t * math.tau * turns + phase + 1.7) * min(1.0, t * 3)
    k = max(0.0, (t - 0.78) / 0.22)
    return Vector((x + tip[0] * k * k, y + tip[1] * k * k, HEIGHT * t))


def trunk_radius(spec, t):
    flare = 1 + 0.4 * max(0.0, 1 - t / 0.06) ** 2
    return (0.17 * spec["girth"] * (1 - t) ** 0.85 + 0.016) * flare


def add_trunk(tree, spec, rings, sides, top=0.9):
    """A tapered tube along the axis. Its occlusion comes from the ray cast, so it is darker inside the tiers."""
    rng = random.Random(spec["seed"] * 7 + sides)
    loops = []
    for k in range(rings + 1):
        t = top * (k / rings) ** 1.15
        centre, radius = axis(spec, t), trunk_radius(spec, t)
        tone = (BARK_FOOT.lerp(BARK, smooth(0.0, 0.1, t))) * rng.uniform(0.92, 1.06)
        loop = []
        for j in range(sides):
            angle = math.tau * (j + 0.5 * (k % 2)) / sides
            out = Vector((math.cos(angle), math.sin(angle), 0))
            loop.append(tree.vert(centre + out * radius, tone * rng.uniform(0.94, 1.05), "bark", 0.0, 0.12 * t * t, out))
        loops.append(loop)
    for k in range(rings):
        for j in range(sides):
            a, b, c, d = loops[k][j], loops[k][(j + 1) % sides], loops[k + 1][(j + 1) % sides], loops[k + 1][j]
            out = (tree.co[a] + tree.co[b] - 2 * axis(spec, top * ((k + 0.5) / rings) ** 1.15))
            out.z = 0
            tree.tri(a, b, c, out)
            tree.tri(a, c, d, out)


def tier_boughs(spec, index):
    """The boughs of one tier: (angle, reach, droop, root height on the trunk, lift at the root, half-angle, layer)."""
    tier = spec["tiers"][index]
    rng = random.Random(spec["seed"] * 101 + index)
    phase = rng.uniform(0, math.tau)
    boughs = []
    for i in range(tier["n"]):
        if i in tier["skip"]:
            continue
        angle = phase + math.tau * (i + rng.uniform(-0.2, 0.2)) / tier["n"]
        short = 1 - spec["asym"] * (0.5 + 0.5 * math.cos(angle))        # shortest towards +X
        reach = tier["r"] * short * rng.uniform(0.92, 1.08)
        boughs.append({"angle": angle, "reach": reach, "droop": tier["droop"] * rng.uniform(0.85, 1.15) * (0.75 + 0.25 * short),
                       "t": tier["t"] + rng.uniform(-0.008, 0.008), "lift": rng.uniform(0.10, 0.18), "half": math.pi / tier["n"] * rng.uniform(1.15, 1.4), "layer": 0})
    for i in range(tier["m"]):
        angle = phase + math.tau * (i + 0.5 + rng.uniform(-0.25, 0.25)) / tier["m"]
        short = 1 - spec["asym"] * (0.5 + 0.5 * math.cos(angle))
        boughs.append({"angle": angle, "reach": tier["r"] * 0.70 * short * rng.uniform(0.88, 1.1), "droop": tier["droop"] * 0.40 * rng.uniform(0.8, 1.2),
                       "t": tier["t"] + 0.034 + rng.uniform(-0.006, 0.006), "lift": rng.uniform(0.16, 0.26), "half": math.pi / tier["m"] * rng.uniform(1.2, 1.4), "layer": 1})
    return boughs


def crown_boughs(spec):
    """The small whorl under the leader."""
    crown = spec["crown"]
    rng = random.Random(spec["seed"] * 131)
    phase = rng.uniform(0, math.tau)
    # a last small tier that barely droops, so the leader stands on a little cap
    return [{"angle": phase + math.tau * (i + rng.uniform(-0.15, 0.15)) / crown["n"], "reach": crown["r"] * rng.uniform(0.85, 1.12),
             "droop": crown["r"] * rng.uniform(0.25, 0.45), "t": crown["t"] + rng.uniform(-0.006, 0.006), "lift": rng.uniform(0.25, 0.4),
             "half": math.pi / crown["n"] * 1.3, "layer": 2} for i in range(crown["n"])]


def bough_point(spec, bough, s, side=0.0, drop=0.0):
    """A point of a bough: s along it (0 root, 1 tip), side across it (-1..1), drop below its upper face."""
    root = axis(spec, bough["t"])
    angle = bough["angle"] + side * bough["half"]
    out = Vector((math.cos(angle), math.sin(angle), 0))
    # a bell: the bough leaves the trunk almost level, swells, then hangs steeply at its tip
    reach = trunk_radius(spec, bough["t"]) * 0.5 + bough["reach"] * math.sin(min(1.0, s) * math.pi / 2) ** 0.85 * (1.0 if s <= 1 else s)
    lift = bough["lift"] * bough["reach"]
    height = lift * s - (lift + bough["droop"]) * s ** 2.3 - 0.10 * bough["reach"] * side * side * (0.25 + 0.75 * s)
    return root + out * reach + Vector((0, 0, height - drop))


def tier_tone(spec, t, rng):
    """Lower tiers a little darker and cooler, upper ones lighter and warmer; every bough a touch its own."""
    value = (0.90 + 0.18 * smooth(0.2, 0.85, t)) * rng.uniform(0.86, 1.12)
    warm = rng.uniform(-1, 1) * 0.05 + 0.04 * smooth(0.3, 0.9, t)
    return Vector((value * (1 + warm), value, value * (1 - warm * 1.4)))


def tint(colour, tone):
    return Vector((colour.x * tone.x, colour.y * tone.y, colour.z * tone.z))


def leader_whorls(spec):
    """Two small whorls of young shoots on the leader, swept upwards as on the top of a fir, so the tip is a full bud and not a bare spike."""
    crown = spec["crown"]
    rng = random.Random(spec["seed"] * 151)
    span = 1 - crown["t"]
    shoots = []
    for at, reach, count, rise in ((0.34, 0.60, 6, 0.10), (0.63, 0.38, 5, 0.42)):
        phase = rng.uniform(0, math.tau)
        for i in range(count):
            r = crown["r"] * reach * rng.uniform(0.86, 1.14)
            shoots.append({"angle": phase + math.tau * (i + rng.uniform(-0.18, 0.18)) / count, "reach": r, "droop": -rise * r * rng.uniform(0.7, 1.3),
                           "t": crown["t"] + span * at + rng.uniform(-0.004, 0.004), "lift": rng.uniform(0.75, 1.0), "half": math.pi / count * 1.15, "layer": 3})
    return shoots


# how a bough of each layer divides into narrow sprays: where each spray points across the bough (-1..1) and half the gap between two of them
SPRAYS = {0: ((-0.64, 0.0, 0.64), 0.32), 1: ((-0.45, 0.45), 0.45), 2: ((-0.45, 0.45), 0.45), 3: ((0.0,), 0.62)}
SPLIT = 0.50      # how far along the bough it divides: the inner half stays one fan, so the tier keeps its body


def add_bough(tree, spec, bough, rng):
    """One bough: a short fan from the trunk that divides into two or three narrow sprays of needles (the lower layer
    in three, the shorter boughs laid over it and the crown in two, a young shoot on the leader stays one). A spray is
    a ridge with two flanks that hang below it, tapering to a point; a dark keel and a dark underside close it."""
    tone = tier_tone(spec, bough["t"], rng)
    up = Vector((0, 0, 1))
    out = Vector((math.cos(bough["angle"]), math.sin(bough["angle"]), 0))
    height = bough["t"]
    layer = bough["layer"]
    reach = bough["reach"]
    centres, gap = SPRAYS[layer]
    count = len(centres)
    centres = [c + rng.uniform(-0.05, 0.05) * (count > 1) for c in centres]
    # the longest spray is the middle one of three, or either one of two; the others stop a little short and hang lower
    longest = 1 if count == 3 else rng.randrange(count)
    lengths = [1.0 if j == longest else rng.uniform(0.70, 0.90) for j in range(count)]
    hang = [0.0 if j == longest else rng.uniform(0.05, 0.12) for j in range(count)]
    shades = [1.0 if j == longest else rng.uniform(0.86, 0.96) for j in range(count)]
    split = SPLIT if layer < 3 else 0.30
    sway = lambda s: min(1.0, 0.12 * height * height + s * (0.45 + 0.55 * height))
    tip_colour = NEEDLE_RIM.lerp(NEEDLE_TIP, 0.25 + 0.5 * smooth(0.35, 0.9, height) + (0.2 if layer else 0.0))    # the year's growth: lighter, warmer
    flank_colour = NEEDLE_BASE.lerp(NEEDLE_MID, 0.6)

    def place(j, f, e):
        """Where a point of spray j lies: f along it from the split (0) to its tip (1), e across it (-1, 0 ridge, 1)."""
        s = split + (1 - split) * f * lengths[j]
        width = gap * (1.0 if f == 0 else 0.84 * min(1.0, (1 - f) / 0.36) ** 0.6)     # broad to its shoulder, then a blunt point
        side = centres[j] * (1 + 0.24 * f) + e * width
        drop = (0.105 * abs(e) * (1 - 0.35 * f) + hang[j] * f * f - (0.030 if e == 0 else 0.0) * (1 - f)) * reach
        return s, side, drop

    def top(s, side, drop, colour, snow, shade=1.0):
        angle = bough["angle"] + side * bough["half"]
        soft = (up * 0.8 + Vector((math.cos(angle), math.sin(angle), 0)) * (0.25 + 0.5 * s)).normalized()
        return tree.vert(bough_point(spec, bough, s, side, drop), tint(colour, tone) * shade, "top", snow, sway(s), soft)

    def under(s, side, drop):
        return tree.vert(bough_point(spec, bough, s, side, drop), tint(NEEDLE_UNDER, tone), "under", 0.0, sway(s), (-up * 0.8 + out * 0.4).normalized())

    face = up + out * 0.35
    down = -up + out * 0.25
    root = top(0.03, 0.0, 0.0, NEEDLE_DEEP, 1.0)
    # the row where the bough divides: flank, ridge, flank, ridge, ... flank; neighbouring sprays share the flank between them
    row, row_under = [], []
    for j in range(count):
        s, side, drop = place(j, 0.0, -1)
        row.append(top(s, side, drop, NEEDLE_DEEP, 0.9))
        row_under.append(under(s, side, drop + 0.012 * reach))
        s, side, drop = place(j, 0.0, 0)
        row.append(top(s, side, drop, NEEDLE_BASE, 1.0, shades[j]))
    s, side, drop = place(count - 1, 0.0, 1)
    row.append(top(s, side, drop, NEEDLE_DEEP, 0.9))
    row_under.append(under(s, side, drop + 0.012 * reach))
    for k in range(len(row) - 1):
        tree.tri(root, row[k], row[k + 1], face)
    # the keel under the fan: it gives the tier its dark body near the trunk
    if layer < 3:
        low = [under(0.03, 0.0, 0.16 * reach), under(split, 0.0, 0.24 * reach)]
        across = Vector((-math.sin(bough["angle"]), math.cos(bough["angle"]), 0))
        tree.tri(low[0], low[1], row_under[0], -up - across * 1.2 + out * 0.1)
        tree.tri(low[0], row_under[-1], low[1], -up + across * 1.2 + out * 0.1)
        for k in range(count):
            tree.tri(low[1], row_under[k], row_under[k + 1], down + out * 0.6)
    else:
        tree.tri(root, row_under[-1], row_under[0], down)
    # the sprays
    middle = 0.60
    for j in range(count):
        jitter = rng.uniform(-0.03, 0.03)
        left, ridge, right = row[2 * j], row[2 * j + 1], row[2 * j + 2]
        s, side, drop = place(j, middle + jitter, -1)
        left_1 = top(s, side, drop, flank_colour, 0.22, shades[j])
        left_under = under(s, side, drop + 0.012 * reach)
        s, side, drop = place(j, middle + jitter, 0)
        ridge_1 = top(s, side, drop, NEEDLE_MID.lerp(tip_colour, 0.45), 0.62, shades[j])
        s, side, drop = place(j, middle + jitter, 1)
        right_1 = top(s, side, drop, flank_colour, 0.22, shades[j])
        right_under = under(s, side, drop + 0.012 * reach)
        s, side, drop = place(j, 1.0, 0)
        tip = top(s, side, drop, tip_colour, 0.12, shades[j])
        tip_under = under(s, side, drop + 0.004 * reach)
        for q in ((left, left_1, ridge_1), (left, ridge_1, ridge), (ridge, ridge_1, right_1), (ridge, right_1, right), (left_1, tip, ridge_1), (ridge_1, tip, right_1)):
            tree.tri(*q, face)
        for q in ((row_under[j], row_under[j + 1], right_under), (row_under[j], right_under, left_under), (left_under, right_under, tip_under)):
            tree.tri(*q, down)


def add_leader(tree, spec, sides, rings, stout=0):
    """The needle-covered leader along the bent tip of the axis. stout 0: a slim bud that swells a little above its
    foot (the whorls of young shoots stand on it); 1: the middle level, a slim cone over the crown's small skirt;
    2: the far level has no crown, so the cone starts lower and wider and stands for it."""
    rng = random.Random(spec["seed"] * 17)
    start = spec["crown"]["t"] + (-0.06 if stout == 2 else 0.0)
    tone = tier_tone(spec, 0.95, rng)
    loops = []
    for k in range(rings):
        f = k / rings if stout != 1 else k * 0.3      # a slim spire: nearly a column for its first third, then the point
        t = start + (1 - start) * f
        if stout == 0:
            radius = 0.058 + 0.030 * math.sin(min(1.0, f / 0.3) * math.pi / 2) - 0.085 * max(0.0, f - 0.3) / 0.7
        elif stout == 1:
            radius = 0.085 - 0.012 * k
        else:
            radius = spec["crown"]["r"] * 0.78 * (1 - f) ** 0.8 + 0.010
        colour = tint(NEEDLE_MID.lerp(NEEDLE_RIM, f), tone)
        loops.append([tree.vert(axis(spec, t) + Vector((math.cos(math.tau * j / sides), math.sin(math.tau * j / sides), 0)) * radius, colour, "top", 0.42,
                                0.12 * t * t + 0.5, (Vector((math.cos(math.tau * j / sides), math.sin(math.tau * j / sides), 0.45))).normalized()) for j in range(sides)])
    tip = tree.vert(axis(spec, 1.0), tint(NEEDLE_RIM.lerp(NEEDLE_TIP, 0.5), tone), "top", 0.5, 0.9, Vector((0, 0, 1)))
    for k in range(rings - 1):
        for j in range(sides):
            a, b, c, d = loops[k][j], loops[k][(j + 1) % sides], loops[k + 1][(j + 1) % sides], loops[k + 1][j]
            out = tree.co[a] + tree.co[b] - 2 * axis(spec, start + (1 - start) * (k + 0.5) / rings)
            tree.tri(a, b, c, out)
            tree.tri(a, c, d, out)
    for j in range(sides):
        a, b = loops[-1][j], loops[-1][(j + 1) % sides]
        tree.tri(a, b, tip, tree.co[a] + tree.co[b] - 2 * axis(spec, 0.97))


def within(angle, centre, half):
    """Whether an angle lies in the sector of half-width half about centre."""
    return abs((angle - centre + math.pi) % math.tau - math.pi) < half


def tier_gap(spec, index):
    """The direction of the boughs a tier leaves out (the same phase as tier_boughs draws), or None."""
    tier = spec["tiers"][index]
    if not tier["skip"]:
        return None
    phase = random.Random(spec["seed"] * 101 + index).uniform(0, math.tau)
    return (phase + math.tau * sum(tier["skip"]) / len(tier["skip"]) / tier["n"]) % math.tau


def open_tiers(spec):
    """The two tiers that stand open at the middle level, {tier index: direction}: the lowest tier with boughs left out,
    and of the others the one whose gap looks most nearly the other way."""
    gaps = [(index, tier_gap(spec, index)) for index in range(len(spec["tiers"]))]
    gaps = [(index, angle) for index, angle in gaps if angle is not None]
    if not gaps:
        return {}
    first = gaps[0]
    rest = sorted(gaps[1:], key=lambda g: -abs((g[1] - first[1] + math.pi) % math.tau - math.pi))
    return dict([first] + rest[:1])


def add_skirt(tree, spec, boughs, count, middle, rng, turn=0.0, layers=(0, 2), hang=1.0, snow=(0.08, 0.22), open_at=None):
    """One layer of a tier as a single skirt: an apex on the trunk, (a middle ring,) a rim of tips and notches, a dark
    underside. count: how many of the layer's boughs become the skirt's tips. hang: the tips' droop, scaled.
    snow: how much snow the tips and the notches hold (a skirt without a middle ring is white only as far as these say).
    open_at: (direction, half-width) of a sector the skirt leaves open: no tip stands in it and no face spans it."""
    lower = sorted((dict(b, droop=b["droop"] * hang) for b in boughs if b["layer"] in layers), key=lambda b: b["angle"])
    if not lower:
        return
    count = max(3, min(len(lower), count))
    first = int(turn * len(lower)) % len(lower)
    lobes = [lower[(first + int(i * len(lower) / count)) % len(lower)] for i in range(count)]
    if open_at is not None:
        lobes = [b for b in lobes if not within(b["angle"], *open_at)]
        count = len(lobes)
        if count < 3:
            return
    lobes.sort(key=lambda b: b["angle"])
    t = sum(b["t"] for b in lobes) / len(lobes)
    tone = tier_tone(spec, t, rng)
    up = Vector((0, 0, 1))
    upswept = lobes[0]["layer"] == 2
    over = lobes[0]["layer"] == 1
    span = max(b["reach"] for b in lobes)
    apex = tree.vert(axis(spec, t) + up * (0.0 if upswept else 0.20 * span + 0.10), tint(NEEDLE_DEEP, tone), "top", 1.0, 0.12 * t * t, up)
    below = tree.vert(axis(spec, t) - up * (0.12 if upswept else 0.10 * span), tint(NEEDLE_UNDER, tone), "under", 0.0, 0.12 * t * t, -up)
    tip_colour = NEEDLE_MID.lerp(NEEDLE_RIM, 0.5 + 0.5 * smooth(0.35, 0.9, t))
    tips, notches, mids = [], [], []
    for i, bough in enumerate(lobes):
        nxt = lobes[(i + 1) % count]
        gap = (nxt["angle"] - bough["angle"]) % math.tau
        hole = open_at is not None and (open_at[0] - bough["angle"]) % math.tau < gap     # the stretch from this tip to the next spans the opening
        out = Vector((math.cos(bough["angle"]), math.sin(bough["angle"]), 0))
        sway = min(1.0, 0.12 * t * t + (0.45 + 0.55 * t))
        tips.append(tree.vert(bough_point(spec, bough, 0.97), tint(tip_colour.lerp(NEEDLE_TIP, 0.3 if over else 0.0), tone) * rng.uniform(0.92, 1.06), "top", snow[0], sway,
                              (up * 0.8 + out * 0.7).normalized()))
        if middle:
            mids.append(tree.vert(bough_point(spec, bough, 0.52, 0.0, -0.07 * bough["reach"]), tint(NEEDLE_BASE, tone) * rng.uniform(0.94, 1.06), "top", 1.0, sway * 0.5,
                                  (up + out * 0.4).normalized()))
        if hole:
            notches.append(None)
            continue
        # the notch between two tips: deep where a bough is missing, so the trunk shows as it does at level 0
        wide = gap > math.tau / count * 1.45
        middle_angle = bough["angle"] + gap / 2
        pseudo = dict(bough, angle=middle_angle, reach=min(bough["reach"], nxt["reach"]), droop=(bough["droop"] + nxt["droop"]) / 2)
        depth = (0.42 if middle or count < 5 else 0.56) if wide else (0.84 if middle else 0.76)
        notches.append(tree.vert(bough_point(spec, pseudo, depth, 0.0, 0.03 * span), tint(NEEDLE_BASE * (0.62 if wide else 0.84), tone), "top", snow[1], sway * depth,
                                 (up * 0.7 + Vector((math.cos(middle_angle), math.sin(middle_angle), 0)) * 0.6).normalized()))
    for i in range(count):
        j = (i + 1) % count
        if notches[i] is None:
            continue
        out = Vector((math.cos(lobes[i]["angle"]), math.sin(lobes[i]["angle"]), 0))
        face = up + out * 0.35
        if middle:
            tree.tri(apex, mids[i], mids[j], face)
            tree.tri(mids[i], tips[i], notches[i], face)
            tree.tri(mids[i], notches[i], mids[j], face)
            tree.tri(mids[j], notches[i], tips[j], face)
        else:
            tree.tri(apex, tips[i], notches[i], face)
            tree.tri(apex, notches[i], tips[j], face)
        tree.tri(below, notches[i], tips[i], -up + out * 0.2)
        tree.tri(below, tips[j], notches[i], -up + out * 0.2)


# the middle level's budget: what dao-pines.js held before this pass (the low quality level must not grow)
MIDDLE_BUDGET = {"A": 317, "B": 275, "C": 275}
OPEN_HALF = 46      # degrees either side of the direction a tier stands open at the middle level


def middle_counts(spec, budget):
    """Tips per tier at the middle level, (lower layer, upper layer): the trunk (4 sides, 3 rings = 24), the crown's
    small skirt (4 tips = 16) and the leader (4 sides, 2 rings = 12) are paid first; the rest goes to the tiers, four
    triangles a tip, shared out by the tier's girth; of a tier's tips a little over half go to the long lower boughs."""
    tiers = spec["tiers"]
    tips = (budget - 24 - 16 - 12) // 4
    weights = [tier["n"] - len(tier["skip"]) + tier["m"] for tier in tiers]
    counts = [max(7, int(tips * w / sum(weights))) for w in weights]
    k = 0
    while sum(counts) < tips:
        counts[k % len(counts)] += 1
        k += 1
    while sum(counts) > tips:
        k -= 1
        counts[k % len(counts)] -= 1
    return [(c - c * 4 // 9, c * 4 // 9) for c in counts]


def grow(spec, level, name="A"):
    tree = Tree()
    rng = random.Random(spec["seed"] * 1009 + level)
    tiers = [tier_boughs(spec, i) for i in range(len(spec["tiers"]))]
    crown = crown_boughs(spec)
    if level == 0:
        add_trunk(tree, spec, rings=9, sides=7)
        for boughs in tiers + [crown, leader_whorls(spec)]:
            for bough in boughs:
                add_bough(tree, spec, bough, rng)
        add_leader(tree, spec, sides=6, rings=4)
    elif level == 1:
        # two skirts a tier, as the two layers of boughs at the full level: long hanging tips under shorter, flatter ones
        add_trunk(tree, spec, rings=3, sides=4, top=0.86)
        opened = open_tiers(spec)
        for index, (boughs, (long, short)) in enumerate(zip(tiers, middle_counts(spec, MIDDLE_BUDGET[name]))):
            wide = (opened[index], math.radians(OPEN_HALF)) if index in opened else None
            add_skirt(tree, spec, boughs, long, middle=False, rng=rng, turn=0.37 * index, snow=(0.2, 0.55), open_at=wide)
            add_skirt(tree, spec, boughs, short, middle=False, rng=rng, turn=0.61 * index, layers=(1,), snow=(0.2, 0.55), open_at=wide)
        add_skirt(tree, spec, crown, 4, middle=False, rng=rng, hang=2.2, snow=(0.2, 0.55))
        add_leader(tree, spec, sides=4, rings=2, stout=1)
    else:
        add_trunk(tree, spec, rings=3, sides=3)
        for boughs in tiers:
            lower = sum(1 for b in boughs if b["layer"] == 0)
            add_skirt(tree, spec, boughs, round(lower * 0.36), middle=False, rng=rng)
        add_leader(tree, spec, sides=4, rings=1, stout=2)
    return tree


def shade(tree, seed, lift=0.0):
    """Colour = base x occlusion (rays against the tree itself and the ground); normals = the face's own, softened."""
    bvh = BVHTree.FromPolygons([tuple(c) for c in tree.co], [list(t) for t in tree.tris])
    normals = [Vector((0, 0, 0)) for _ in tree.co]
    for a, b, c in tree.tris:
        n = (tree.co[b] - tree.co[a]).cross(tree.co[c] - tree.co[a])
        for i in (a, b, c):
            normals[i] += n
    rays = []
    for k in range(96):
        u, w = (k + 0.5) / 96, k * math.pi * (3 - math.sqrt(5))
        s = math.sqrt(u)
        rays.append(Vector((s * math.cos(w), s * math.sin(w), math.sqrt(1 - u))))
    rng = random.Random(seed)
    colours, out_normals = [], []
    for i, co in enumerate(tree.co):
        own = normals[i].normalized() if normals[i].length > 1e-9 else Vector((0, 0, 1))
        soft = tree.soft[i] or own
        role = tree.role[i]
        normal = (own * (0.3 if role == "top" else 0.75) + soft * (0.7 if role == "top" else 0.25)).normalized()
        frame = normal.to_track_quat("Z", "Y").to_matrix()
        start = co + normal * 0.02
        seen = 0.0
        for ray in rays:
            direction = frame @ ray
            hit = bvh.ray_cast(start, direction, 2.6)
            if hit[0] is None:
                seen += 0.25 if direction.z < -0.1 and start.z / max(1e-6, -direction.z) < 2.6 else 1.0   # the ground
            else:
                seen += min(1.0, hit[3] / 2.6) ** 1.5 * 0.4
        open_sky = seen / len(rays)
        if role == "bark":
            gain = 0.45 + 0.55 * smooth(0.15, 0.8, open_sky)
        elif role == "under":
            gain = 0.60 + 0.30 * smooth(0.2, 0.9, open_sky)
        else:
            gain = 0.36 + lift + 0.64 * smooth(0.16, 0.82, open_sky)
            tree.snow[i] *= smooth(0.12, 0.62, normal.z)        # snow lies where the bough faces up
        colour = tree.base[i] * gain * rng.uniform(0.97, 1.03)
        colours.append((min(1.0, colour.x), min(1.0, colour.y), min(1.0, colour.z)))
        out_normals.append(normal)
    return colours, out_normals


def to_object(name, tree, colours, normals, location, collection, material):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([tuple(c) for c in tree.co], [], [list(t) for t in tree.tris])
    mesh.update()
    layer = mesh.color_attributes.new("Color", "FLOAT_COLOR", "POINT")
    for i, colour in enumerate(colours):
        layer.data[i].color = (*colour, 1.0)
    mesh.color_attributes.active_color = layer
    mesh.color_attributes.render_color_index = 0
    uv = mesh.uv_layers.new(name="SwaySnow")
    for loop in mesh.loops:
        uv.data[loop.index].uv = (tree.sway[loop.vertex_index], tree.snow[loop.vertex_index])
    for polygon in mesh.polygons:
        polygon.use_smooth = True
    mesh.normals_split_custom_set_from_vertices([tuple(n) for n in normals])
    mesh.materials.append(material)
    obj = bpy.data.objects.new(name, mesh)
    obj.location = location
    collection.objects.link(obj)
    return obj


def colour_material():
    material = bpy.data.materials.get("PineVertexColour") or bpy.data.materials.new("PineVertexColour")
    material.use_nodes = True
    nodes, links = material.node_tree.nodes, material.node_tree.links
    nodes.clear()
    output, shader, colour = nodes.new("ShaderNodeOutputMaterial"), nodes.new("ShaderNodeBsdfPrincipled"), nodes.new("ShaderNodeVertexColor")
    colour.layer_name = "Color"
    shader.inputs["Roughness"].default_value = 0.9
    links.new(colour.outputs["Color"], shader.inputs["Base Color"])
    links.new(shader.outputs["BSDF"], output.inputs["Surface"])
    return material


def page_arrays(tree, colours, normals):
    """The page's axes: (x, y, z) here is (x, z, -y) there, a rotation, so the winding stays."""
    positions, norms, cols, uvs, indices = [], [], [], [], []
    for i, co in enumerate(tree.co):
        positions.extend((round(co.x, 4), round(co.z, 4), round(-co.y, 4)))
        n = normals[i]
        norms.extend((round(n.x, 3), round(n.z, 3), round(-n.y, 3)))
        cols.extend(round(c, 5) for c in colours[i])
        uvs.extend((round(tree.sway[i], 3), round(tree.snow[i], 3)))
    for a, b, c in tree.tris:
        indices.extend((a, b, c))
    return {"p": positions, "n": norms, "c": cols, "uv": uvs, "i": indices, "verts": len(tree.co), "tris": len(tree.tris)}


def main(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    old = bpy.data.collections.get(COLLECTION)
    if old:
        for obj in list(old.objects):
            mesh = obj.data
            bpy.data.objects.remove(obj, do_unlink=True)
            if mesh and mesh.users == 0:
                bpy.data.meshes.remove(mesh)
        bpy.data.collections.remove(old)
    collection = bpy.data.collections.new(COLLECTION)
    (bpy.data.scenes.get(SCENE) or bpy.context.scene).collection.children.link(collection)
    material = colour_material()
    payload = {"height": HEIGHT, "short": [1, 0, 0], "variants": {}}
    report = {}
    for column, (name, spec) in enumerate(VARIANTS.items()):
        levels = []
        for level in range(3):
            tree = grow(spec, level, name)
            # the sprays of the full level shade one another more than the old broad boughs did: a little is given back
            colours, normals = shade(tree, spec["seed"] * 3 + level, lift=0.05 if level == 0 else 0.0)
            to_object(f"Pine{name}_L{level}", tree, colours, normals, ((column - 1) * 4.2, level * 5.0, 0), collection, material)
            levels.append(page_arrays(tree, colours, normals))
        payload["variants"][name] = levels
        report[name] = [level["tris"] for level in levels]
    with open(os.path.join(out_dir, "pines.json"), "w", encoding="utf-8") as handle:
        json.dump(payload, handle)
    return report
