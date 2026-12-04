"""The small structures of Dao Coi Nuoc on the architecture trim sheet of the house (trim_sheet.py):
the bridge, the dock with its boathouse, the hen coop, the windmill and its sails, the camp, and the ward pillars.

Run inside Blender (after trim_sheet.py):
    import runpy
    runpy.run_path(r"...\\blender\\small.py")["main"](r"...\\blender\\out\\small")

Every structure is one mesh that holds three levels of detail; the last level is also what casts its shadow.
Inside a level the parts are stored by the tiers they show at, in an order that makes every tier one run of indices.
A structure is built in the frame of the page object it hangs on, or as "pieces" in frames of their own that the page
moves to named anchors (the dock, the rod rack, the stool, the tent ...), because only the page knows the ground there.
Geometry is written by hand with the Builder of house.py; vertex colour carries a tint and the baked occlusion.
"""
import json
import math
import os
import random
import runpy

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
HOUSE = runpy.run_path(os.path.join(HERE, "house.py"))
Builder, roof_rows, lin, paint, flower, leaf = (HOUSE[k] for k in ("Builder", "roof_rows", "lin", "paint", "flower", "leaf"))
UNITS = HOUSE["UNITS"]
MOSS_TINT, DAMP_TINT, FLOWERS, LEAVES = (HOUSE[k] for k in ("MOSS_TINT", "DAMP_TINT", "FLOWERS", "LEAVES"))

# mean linear colour of each strip of the sheet (measured from trim_albedo.png), so a part can be given a colour by name
STRIP_BASE = {
    "shingle": (0.0922, 0.0440, 0.0211), "slate": (0.0452, 0.0519, 0.0709), "course": (0.2160, 0.1884, 0.1538),
    "rubble": (0.1903, 0.1646, 0.1348), "plaster": (0.7240, 0.6389, 0.4819), "timber": (0.0624, 0.0273, 0.0131),
    "plank": (0.2917, 0.1285, 0.0589), "canvas": (0.7551, 0.7189, 0.6329), "paint": (0.7636, 0.7636, 0.7636),
    "iron": (0.0251, 0.0210, 0.0191), "glass": (0.0145, 0.0306, 0.0438),
}
TINT_MAX = 1.5  # the page stores colour as bytes at 1/170


def tone(strip, hex_colour, gain=1.0):
    """The tint that brings a strip to a colour (as far as a tint of at most 1.5 can)."""
    return np.minimum(lin(hex_colour) / np.array(STRIP_BASE[strip]) * gain, TINT_MAX)


def new_store():
    return {"p": [], "n": [], "uv": [], "c": [], "sag": [], "ao": [], "tri": [], "piece": []}


class Small(Builder):
    """The house Builder with bands of its own, a transform stack, and a piece number on every vertex."""

    def __init__(self, lod, layout, bands, seed):
        super().__init__(lod, layout)
        self.rng = random.Random(seed)
        self.bands = list(bands)
        self.parts = {band: new_store() for band in self.bands}
        self.part = self.bands[0]
        self.piece = 0
        self.matrix = np.eye(4)
        self.stack = []

    def at(self, band, piece=None):
        self.part = band
        if piece is not None:
            self.piece = piece

    def push(self, x=0.0, y=0.0, z=0.0, ry=0.0, rx=0.0, rz=0.0, s=1.0):
        """Move the frame: translate, then turn about y, x and z (as the page's M(x, y, z, rx, ry, rz) does), then scale.
        A part built in a frame scaled by s, from sizes divided by s, comes out the same size with its texture s times finer."""
        cy, sy, cx, sx, cz, sz = math.cos(ry), math.sin(ry), math.cos(rx), math.sin(rx), math.cos(rz), math.sin(rz)
        rot_y = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
        rot_x = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
        rot_z = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
        local = np.eye(4)
        local[:3, :3] = rot_y @ rot_x @ rot_z * s
        local[:3, 3] = (x, y, z)
        self.stack.append(self.matrix)
        self.matrix = self.matrix @ local

    def pop(self):
        self.matrix = self.stack.pop()

    def poly(self, pts, uvs, tint, normals=None):
        store = self.parts[self.part]
        before = len(store["p"])
        rot, move = self.matrix[:3, :3], self.matrix[:3, 3]
        pts = [rot @ np.asarray(p, dtype=float) + move for p in pts]
        if normals is not None:
            normals = [rot @ np.asarray(n, dtype=float) for n in normals]
        super().poly(pts, uvs, tint, normals)
        store["piece"].extend([self.piece] * (len(store["p"]) - before))

    def mark(self):
        return {band: len(store["p"]) for band, store in self.parts.items()}

    def warp(self, mark, fn):
        """Move every vertex added since mark by fn(local point) -> local point, in the current frame."""
        inverse = np.linalg.inv(self.matrix)
        for band, store in self.parts.items():
            for i in range(mark[band], len(store["p"])):
                local = inverse[:3, :3] @ store["p"][i] + inverse[:3, 3]
                store["p"][i] = self.matrix[:3, :3] @ np.asarray(fn(local), dtype=float) + self.matrix[:3, 3]

    def own(self, seed):
        """A random stream of its own for a detail added later, so that what was built before it keeps its numbers.
        The stream does not depend on the level of detail: draw what shapes the detail before any branch on b.lod."""
        return _OwnStream(self, seed)

    def both(self, pts, uvs, tint, back=0.72):
        """A thin sheet seen from both sides."""
        self.poly(pts, uvs, tint)
        self.poly(pts[::-1], uvs[::-1], np.asarray(tint, dtype=float) * back)


class _OwnStream:
    def __init__(self, b, seed):
        self.b, self.seed = b, seed

    def __enter__(self):
        self.saved = self.b.rng
        self.b.rng = random.Random(self.seed)
        return self.b

    def __exit__(self, *exc):
        self.b.rng = self.saved


# ------------------------------------------------------------------------------------------------ shared shapes
def tube(b, pts, radii, strip="timber", tint=1.0, segs=8, sub=0, caps=True, moss=0.0, cap_tint=None):
    """A round bar through pts (smooth); the grain runs along it and the strip is wrapped once round, mirrored.
    moss greens the upward side."""
    pts = [np.asarray(p, dtype=float) for p in pts]
    radii = [radii] * len(pts) if np.isscalar(radii) else list(radii)
    tint = np.asarray(tint, dtype=float) * np.ones(3)
    rings, lengths, travelled = [], [], 0.0
    helper = None
    for i, p in enumerate(pts):
        a, c = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        axis = c - a
        axis /= max(np.linalg.norm(axis), 1e-9)
        if helper is None:
            helper = np.array([0.0, 1.0, 0.0]) if abs(axis[1]) < 0.9 else np.array([1.0, 0.0, 0.0])
        side = np.cross(helper, axis)
        side /= max(np.linalg.norm(side), 1e-9)
        up = np.cross(axis, side)
        helper = up
        if i:
            travelled += np.linalg.norm(p - pts[i - 1])
        lengths.append(travelled)
        ring = []
        for j in range(segs + 1):
            ang = 2 * math.pi * j / segs
            n = side * math.cos(ang) + up * math.sin(ang)
            ring.append((p + n * radii[i], n))
        rings.append(ring)
    u0 = b.rand()

    def colour(n):
        world_n = b.matrix[:3, :3] @ n
        k = moss * max(0.0, min(1.0, (world_n[1] - 0.25) / 0.6))
        return tint * (1 + (MOSS_TINT - 1) * k)

    for i in range(len(pts) - 1):
        ua, ub = u0 + lengths[i] / UNITS, u0 + lengths[i + 1] / UNITS
        for j in range(segs):
            va = b.vmap(strip, sub, 1 - abs(2 * j / segs - 1))
            vb = b.vmap(strip, sub, 1 - abs(2 * (j + 1) / segs - 1))
            (p0, n0), (p1, n1) = rings[i][j], rings[i][j + 1]
            (p3, n3), (p2, n2) = rings[i + 1][j], rings[i + 1][j + 1]
            b.poly([p0, p1, p2, p3], [(ua, va), (ua, vb), (ub, vb), (ub, va)], np.array([colour(n0), colour(n1), colour(n2), colour(n3)]), [n0, n1, n2, n3])
    if caps and b.lod < 2:
        cap = tint * 1.25 if cap_tint is None else np.asarray(cap_tint, dtype=float) * np.ones(3)
        for end, flip in ((0, True), (len(pts) - 1, False)):
            if radii[end] < 0.004:
                continue
            ring = [p for p, _ in rings[end][:-1]]
            if flip:
                ring = ring[::-1]
            v = b.vmap(strip, sub, 0.5)
            b.poly(ring, [(u0 + 0.02 * k, v) for k in range(len(ring))], np.minimum(cap, TINT_MAX))


def rope(b, a, c, sag=0.06, radius=0.009, tint=None, segs=None, strip="paint"):
    """A slack rope from a to c."""
    a, c = np.asarray(a, dtype=float), np.asarray(c, dtype=float)
    count = segs or (6 if b.lod == 0 else 3 if b.lod == 1 else 1)
    pts = [a + (c - a) * k / count - np.array([0.0, sag * math.sin(math.pi * k / count), 0.0]) for k in range(count + 1)]
    tube(b, pts, radius, strip, tone("paint", "#8f7a55") if tint is None else tint, segs=4 if b.lod < 2 else 3, caps=False)
    return pts


def gable_roof(b, x0, x1, ridge_y, run, rise, rows, sag=0.0, moss_seed=1, thick=0.028, boards=True, soffit=True, kick=0.0, scale=1.0, far_segs=1):
    """A shingled roof with its ridge along x from x0 to x1: both slopes, a dark underside, barge boards and a ridge roll.
    The ridge sags by `sag` in the middle; `kick` lifts the eaves; `scale` below 1 makes the shingles that much smaller.
    far_segs cuts the far level along the ridge, so that a roof with a deep sag keeps it from far away (and in its shadow)."""
    if scale != 1.0:
        b.push(s=scale)
        gable_roof(b, x0 / scale, x1 / scale, ridge_y / scale, run / scale, rise / scale, rows, sag / scale, moss_seed, thick / scale, boards, soffit, kick / scale, far_segs=far_segs)
        b.pop()
        return
    lod = b.lod
    start = b.mark()
    noise = random.Random(moss_seed)
    spots = [(noise.uniform(x0, x1), noise.uniform(-run, run), noise.uniform(0.18, 0.4)) for _ in range(max(2, int((x1 - x0) * 2.2)))]

    def moss(x, z):
        k = 0.0
        for sx, sz, sr in spots:
            k = max(k, 1.0 - math.hypot(x - sx, z - sz) / sr)
        return max(0.0, min(1.0, k * 1.6)) * 0.85 + 0.35 * max(0.0, (abs(z) / run - 0.75) * 4)  # and along the damp eaves

    def y_at(z):
        t = abs(z) / run
        return ridge_y - rise * t + kick * max(0.0, t - 0.6) ** 2 / 0.16

    segs = max(1, int(round((x1 - x0) / (0.22 if lod == 0 else 0.5 if lod == 1 else 9)))) if lod < 2 else far_segs
    for sd in (1, -1):
        roof_rows(b, sd, (x0, x1), 0.0, run, rows if lod < 2 else max(1, rows // 2), y_at, thick=thick, segs=segs, moss=(lambda x, z: min(1.0, moss(x, z))) if lod < 2 else None)
        if soffit:  # boards under the shingles, cut where the shingles are cut so that they sag with them
            under = tone("plank", "#3e2a1b", 1.1)
            for k in range(segs):
                xa, xb = x0 + (x1 - x0) * k / segs, x0 + (x1 - x0) * (k + 1) / segs
                pts = [(xa, y_at(run) - 0.016, sd * run), (xb, y_at(run) - 0.016, sd * run), (xb, ridge_y - 0.022, 0.0), (xa, ridge_y - 0.022, 0.0)]
                if sd > 0:
                    pts = pts[::-1]
                b.quad(pts, "plank", under, 1, ulen=xb - xa, u0=xa / UNITS + 0.5)
    dark_wood = tone("timber", "#432c1d")
    if boards and lod < 2:
        for x in (x0 - 0.012, x1 + 0.012):
            for sd in (1, -1):
                b.beam((x, ridge_y + 0.012, 0.0), (x, y_at(run + 0.02) + 0.012, sd * (run + 0.02)), 0.03, 0.075, dark_wood * b.jit(0.06), up=(1, 0, 0), chamfer=0.008)
    if lod < 2:  # the ridge roll: a split log, in enough lengths to follow a deep sag
        lengths = 2 if sag < 0.06 else 8 if lod == 0 else 4
        roll = [(x0 - 0.03 + (x1 - x0 + 0.06) * k / lengths, ridge_y + 0.028, 0.0) for k in range(lengths + 1)]
        tube(b, roll, 0.034, "timber", tone("timber", "#5a3a2a", 1.15), segs=6, moss=0.5)
    else:
        for k in range(far_segs):
            b.beam((x0 + (x1 - x0) * k / far_segs, ridge_y + 0.02, 0.0), (x0 + (x1 - x0) * (k + 1) / far_segs, ridge_y + 0.02, 0.0), 0.05, 0.04, dark_wood, chamfer=0, caps=k in (0, far_segs - 1))
    if sag:
        mid, half = (x0 + x1) / 2, (x1 - x0) / 2

        def drop(p):
            w = 1.0 - min(1.0, abs(p[0] - mid) / half) ** 2
            return (p[0], p[1] - sag * w * (1.0 - 0.45 * abs(p[2]) / run), p[2])
        b.warp(start, drop)


def stone_block(b, centre, size, tint=1.0, ry=0.0, strip="course", sub=None, chamfer=0.02):
    """A dressed stone: a chamfered box on the stone strip."""
    b.box(centre, size, np.asarray(tint, dtype=float) * b.jit(0.07), strip=strip, ry=ry, chamfer=chamfer, sub=b.rng.randrange(3) if sub is None else sub)


def pebble(b, centre, radius, hex_colour="#8f8880", squash=(1.0, 0.7, 1.0)):
    b.blob(centre, radius, paint(hex_colour) * b.jit(0.12), squash)


def lantern(b, at, size=0.055, hang=None, roof="iron"):
    """A little cage lantern whose panes glow with the page's lamps: the glass strip is the only part the emissive reaches."""
    x, y, z = at
    s, h = size, size * 2.4
    lod = b.lod
    if hang is not None and lod < 2:
        b.beam((x, y + h + 0.02, z), hang, 0.012, 0.012, 1.0, strip="iron", chamfer=0, caps=False)
    for k in range(4):
        ang = math.pi / 2 * k
        ca, sa = math.cos(ang), math.sin(ang)
        a = (x + ca * s - sa * s, y, z + sa * s + ca * s)
        c = (x + ca * s + sa * s, y, z + sa * s - ca * s)
        b.quad([a, c, (c[0], y + h, c[2]), (a[0], y + h, a[2])], "glass", 1.0, u0=0.37 + 0.05 * k, ulen=0.06, v0=0.3, v1=0.7)
        if lod == 0:
            b.beam((a[0], y - 0.004, a[2]), (a[0], y + h + 0.004, a[2]), 0.012, 0.012, 1.0, strip="iron", chamfer=0, caps=False)
    b.box((x, y - 0.008, z), (2 * s + 0.03, 0.016, 2 * s + 0.03), 1.0, strip="iron", chamfer=0)
    if lod < 2:
        b.lathe(x, z, [(s * 1.75, y + h), (s * 0.5, y + h + s * 0.9), (0.0, y + h + s * 1.05)], roof, 1.0, segs=4)
    else:
        b.box((x, y + h + 0.01, z), (2 * s + 0.03, 0.02, 2 * s + 0.03), 1.0, strip="iron", chamfer=0)


def soft_leaf(b, base, out, length, colour, droop=0.5, fold=0.3):
    """A heart-shaped leaf: it leaves the stem going out and a little up, then falls by its own weight, folded along its
    midrib (two halves, two normals) and paler towards the tip; both sides are drawn. At the middle level it is one flat heart."""
    base = np.asarray(base, dtype=float)
    flat = np.array([out[0], 0.0, out[2]], dtype=float)
    flat /= max(np.linalg.norm(flat), 1e-9)
    side = np.array([-flat[2], 0.0, flat[0]])
    up = np.array([0.0, 1.0, 0.0])

    def rib(t):
        return base + flat * length * t * (1 - 0.3 * droop * t) + up * length * (0.2 * t - 0.75 * droop * t * t)

    colour = np.asarray(colour, dtype=float) * b.jit(0.1)
    v = b.vmap("paint", 0, 0.5)
    uvs = [(0.3, v), (0.31, v), (0.32, v), (0.31, v)]
    heel, tip = rib(0.1), rib(1.0)
    if b.lod == 0:
        lift = up * length * fold * 0.4
        halves = []
        for sd in (1, -1):  # a round lobe behind the stalk, the widest part a third of the way out, a blunt shoulder, a short point
            lobe = rib(0.02) + side * sd * length * 0.3 + lift * 0.7
            belly = rib(0.36) + side * sd * length * 0.44 + lift
            shoulder = rib(0.74) + side * sd * length * 0.3 + lift * 0.55
            halves.append(([heel, lobe, belly, shoulder, tip], [0.78, 0.9, 1.0, 1.06, 1.14]))
    else:
        halves = [([heel, rib(0.3) + side * length * 0.42, tip, rib(0.3) - side * length * 0.42], [0.84, 1.0, 1.12, 1.0])]
    for pts, shade in halves:
        if np.cross(pts[1] - pts[0], pts[-1] - pts[0])[1] < 0:
            pts, shade = pts[::-1], shade[::-1]
        tints = np.array([colour * s for s in shade])
        uvs = [(0.3 + 0.01 * k, v) for k in range(len(pts))]
        b.poly(pts, uvs, tints)
        b.poly(pts[::-1], uvs, tints[::-1] * 0.7)


def vine(b, foot, top, turns=1.2, radius=0.07, blossoms=("#d98aa6", "#f0e6d0"), count=None, trail=0.0, trail_to=None):
    """A climber winding up a post: a thin stem that wanders as it goes and thins towards its tip, heart-shaped leaves hanging
    outwards from it (small and pale where it is still growing, now and then a large old one), a few blossoms, and with
    `trail` a loose end that has let go of the post and hangs free towards trail_to (x, z)."""
    lod = b.lod
    if lod == 2:
        return
    foot, top = np.asarray(foot, dtype=float), np.asarray(top, dtype=float)
    count = count or (16 if lod == 0 else 8)
    start, wander_a, wander_r = b.rand(0, 6.28), b.rand(0, 6.28), b.rand(0, 6.28)

    def angle(t):
        return start + turns * 2 * math.pi * t + 0.35 * math.sin(5.0 * t + wander_a)

    def at(t, r):
        a = angle(t)
        return foot + (top - foot) * t + np.array([math.cos(a), 0.0, math.sin(a)]) * r * (1 + 0.12 * math.sin(9.0 * t + wander_r))

    steps = 14 if lod == 0 else 6
    stem = paint("#476a2e") * 0.8
    tube(b, [at(k / steps, radius * 0.76) for k in range(steps + 1)], [0.009 - 0.004 * k / steps for k in range(steps + 1)], "paint", stem, segs=4 if lod == 0 else 3, caps=False)
    for i in range(count):
        t = (i + 0.5 + b.rand(-0.3, 0.3)) / count
        a = angle(t) + b.rand(-0.8, 0.8)
        young = max(0.0, (t - 0.78) / 0.22)
        size = b.rand(0.075, 0.115) * (1 - 0.5 * young) * (1.3 if i % 5 == 2 else 1.0)
        colour = paint(b.rng.choice(LEAVES)) * (1 + 0.35 * young)
        soft_leaf(b, at(t, radius * 0.82), (math.cos(a), 0.0, math.sin(a)), size, colour, droop=b.rand(0.5, 1.1))
        if i % 4 == 1:
            flower(b, tuple(at(t, radius * 1.08) + np.array([0.0, 0.02, 0.0])), b.rand(0.028, 0.038), paint(b.rng.choice(blossoms)))
    if trail > 0:
        head = at(1.0, radius * 0.76)
        if trail_to is None:
            trail_to = (math.cos(angle(1.0)), math.sin(angle(1.0)))
        away = np.array([trail_to[0], 0.0, trail_to[1]], dtype=float)
        away /= max(np.linalg.norm(away), 1e-9)
        side = np.array([-away[2], 0.0, away[0]])

        def loose(s):  # out in an arc, then straight down, swinging a little
            return head + away * trail * 0.34 * math.sin(min(1.0, s * 1.5) * math.pi / 2) + side * trail * 0.06 * math.sin(s * 5.0 + wander_a) \
                + np.array([0.0, trail * (0.1 * math.sin(math.pi * min(1.0, s * 2.2)) - 0.95 * s ** 1.6), 0.0])

        steps = 7 if lod == 0 else 3
        tube(b, [loose(k / steps) for k in range(steps + 1)], [0.005 - 0.003 * k / steps for k in range(steps + 1)], "paint", stem, segs=3, caps=False)
        hung = 5 if lod == 0 else 3
        for i in range(hung):
            s = (i + 0.7) / hung
            a = b.rand(0, 6.28)
            size = b.rand(0.07, 0.1) * (1 - 0.45 * s)
            soft_leaf(b, loose(s), (math.cos(a), 0.0, math.sin(a)), size, paint(b.rng.choice(LEAVES)) * (1 + 0.3 * s), droop=b.rand(1.0, 1.4))
        if lod == 0:
            flower(b, tuple(loose(1.0)), 0.03, paint(blossoms[0]))


def sack(b, at, radius=0.1, height=0.25, hex_colour="#d9cba6", label=None, lying=False, tip=None):
    """A sack of grain or flour sewn from one length of cloth: a slumped pillow, flatter than it is wide and squarer than it
    is round, heaviest low down, with a seam down one narrow side; the mouth is gathered in pleats under a cord and the spare
    cloth stands above it in a short, lopsided ruff. `label` is the way the stamped face looks; `lying` lays the sack on its
    back with the mouth towards `label`; `tip` = (heading, angle) tips the whole sack that far towards (sin heading, cos heading),
    for one that rests against something, and `label` is then an angle in the tipped frame."""
    x, y, z = at
    lod = b.lod
    tint = tone("canvas", hex_colour) * b.jit(0.05)
    lean_x, lean_z, turn = b.rand(-0.1, 0.1), b.rand(-0.1, 0.1), b.rand(0, 1.57)
    with b.own(int(abs(x * 977 + z * 131 + y * 61) * 1000) + 5):
        slouch, ruff_turn = b.rand(-0.25, 0.25), b.rand(0, 6.28)
    facing = turn if label is None else label
    if lying:
        b.push(x, y + radius * 0.5, z, ry=math.pi / 2 - facing, rx=math.pi / 2 - 0.1)
        x = y = z = 0.0
        facing, lean_x, lean_z = -math.pi / 2, 0.0, 0.0
    elif tip is not None:  # the foot on the side it tips to digs in, so the sack is lifted by about what that foot drops
        b.push(x, y + radius * 0.55 * math.sin(tip[1]), z, ry=tip[0], rx=tip[1])
        x = y = z = 0.0
        lean_x, lean_z = 0.0, 0.0
    ex = np.array([math.sin(facing), 0.0, -math.cos(facing)])   # along the width
    ez = np.array([math.cos(facing), 0.0, math.sin(facing)])    # out of the stamped face
    wide, deep, body = radius * 1.14, radius * 0.84, height * 0.8
    neck = radius * 0.3
    # (height, half width, half depth, squareness, depth of the pleats)
    rings = [(0.0, wide * 0.8, deep * 0.8, 3.2, 0.0), (0.08, wide, deep, 3.4, 0.0), (0.26, wide * 1.07, deep * 1.08, 3.0, 0.0), (0.52, wide * 0.98, deep, 2.8, 0.0),
             (0.74, wide * 0.9, deep * 0.94, 2.5, 0.04), (0.88, wide * 0.56, deep * 0.66, 2.1, 0.13), (1.0, neck, neck, 2.0, 0.05)]
    if lying:  # no weight low down, and the back it lies on is flat
        rings[1], rings[2] = (0.08, wide * 0.96, deep * 0.96, 3.2, 0.0), (0.26, wide * 1.03, deep * 1.03, 3.0, 0.0)
    if lod == 1:
        rings = [rings[k] for k in (0, 1, 2, 4, 5, 6)]
    elif lod == 2:
        rings = [rings[k] for k in (0, 2, 4, 6)]
    segs = 12 if lod == 0 else 8 if lod == 1 else 4
    pleats = segs // 2
    centre = np.array([x, y, z], dtype=float)
    lean = np.array([lean_x, 0.0, lean_z])

    def point(j, i):
        h, a, c, power, pleat = rings[j]
        ang = 2 * math.pi * (i + (0.5 if lod == 2 else 0.0)) / segs
        ca, sa = math.cos(ang), math.sin(ang)
        k = (abs(ca) ** power + abs(sa) ** power) ** (-1.0 / power) * (1 + pleat * math.cos(pleats * ang))
        slump = slouch * 0.12 * radius * math.sin(math.pi * h)                  # the load has settled to one side
        back = 0.55 if lying and sa < 0 else 1.0
        return centre + ex * (a * k * ca + slump) + ez * c * k * sa * back + np.array([0.0, body * h, 0.0]) + lean * body * h

    grid = [[point(j, i) for i in range(segs)] for j in range(len(rings))]
    arc = [0.0]
    for j in range(1, len(rings)):
        arc.append(arc[-1] + np.linalg.norm(grid[j][0] - grid[j - 1][0]))
    s_lo, s_hi, s_n = b.layout["canvas"]
    strip_height = (s_hi - s_lo) / max(1, int(s_n)) * UNITS
    girth = 2 * math.pi * (wide + deep) / 2

    def normal(j, i):
        across = grid[j][(i + 1) % segs] - grid[j][(i - 1) % segs]
        along = grid[min(j + 1, len(rings) - 1)][i] - grid[max(j - 1, 0)][i]
        n = np.cross(along, across)
        n /= max(np.linalg.norm(n), 1e-9)
        return n if np.dot(n, grid[j][i] - (centre + np.array([0.0, body * rings[j][0], 0.0]))) > 0 else -n

    def shade(j, i):
        h, _, _, _, pleat = rings[j]
        crease = 1.0 - 2.2 * pleat * max(0.0, -math.cos(pleats * 2 * math.pi * i / segs))  # dark in the pleats under the cord
        return tint * crease * (0.86 + 0.14 * min(1.0, h / 0.3))                             # and grubby where it stands

    def v_at(j):
        t = arc[j] / strip_height
        return b.vmap("canvas", 0, 1 - abs((t % 2) - 1))

    u0 = b.rand()
    for j in range(len(rings) - 1):
        for i in range(segs):
            n = i + 1
            corners = [(j, i), (j, n), (j + 1, n), (j + 1, i)]
            pts = [grid[a][c % segs] for a, c in corners]
            uvs = [(u0 + girth * c / segs / UNITS, v_at(a)) for a, c in corners]
            b.poly(pts[::-1], uvs[::-1], np.array([shade(a, c % segs) for a, c in corners][::-1]), [normal(a, c % segs) for a, c in corners][::-1])
    if lying:  # the sewn end it shows
        end = [grid[0][i] for i in range(segs)]
        b.poly(end, [(u0 + 0.02 * i, v_at(0)) for i in range(segs)], tint * 0.8)
    top = centre + np.array([0.0, body, 0.0]) + lean * body
    if lod < 2:
        cord = tone("paint", "#6b5a3a")
        b.lathe(top[0], top[2], [(neck * 0.92, top[1] - 0.012), (neck * 1.08, top[1]), (neck * 0.92, top[1] + 0.012)], "paint", cord, segs=6)
        # the ruff: the mouth of the sack, opening out above the cord and flopping over to one side
        folds = 8 if lod == 0 else 5
        v = b.vmap("canvas", 0, 0.5)
        flop = np.array([math.cos(ruff_turn), 0.0, math.sin(ruff_turn)])
        rim = []
        for k in range(folds):
            ang = 2 * math.pi * k / folds
            out = np.array([math.cos(ang), 0.0, math.sin(ang)])
            reach = radius * (0.62 if k % 2 == 0 else 0.4) * (1 + 0.35 * float(np.dot(out, flop)))
            rise = height * (0.15 if k % 2 == 0 else 0.2) * (1 - 0.6 * max(0.0, float(np.dot(out, flop))))
            rim.append((top + out * neck * 0.9 + np.array([0.0, 0.008, 0.0]), top + out * reach + np.array([0.0, rise, 0.0])))
        for k in range(folds):
            (a0, a1), (c0, c1) = rim[k], rim[(k + 1) % folds]
            b.both([a0, a1, c1, c0], [(0.3, v), (0.3, b.vmap("canvas", 0, 0.8)), (0.33, b.vmap("canvas", 0, 0.8)), (0.33, v)], np.array([tint * 0.74, tint, tint, tint * 0.74]), back=0.8)
        if lod == 0:  # the seam down one narrow side
            seam = tint * 0.66
            for j in range(1, len(rings) - 3):
                a, c = grid[j][0], grid[j + 1][0]
                na, nc = normal(j, 0), normal(j + 1, 0)
                half = np.cross(na, c - a)
                half = half / max(np.linalg.norm(half), 1e-9) * 0.007
                b.poly([a + na * 0.004 - half, a + na * 0.004 + half, c + nc * 0.004 + half, c + nc * 0.004 - half], [(0.3, v), (0.31, v), (0.31, v), (0.3, v)], seam, [na, na, nc, nc])
        if label is not None:  # the miller's stamp: a rust diamond in a ring of the same paint
            rows_ = [j for j in range(len(rings)) if 0.2 < rings[j][0] < 0.6]
            mid_h = 0.4
            face = centre + ez * deep * 1.06 + np.array([0.0, body * mid_h, 0.0]) + lean * body * mid_h + ez * 0.006
            tilt = np.array([0.0, 1.0, 0.0]) + ez * (-0.1 if not lying else 0.0)
            tilt /= np.linalg.norm(tilt)
            rust = paint("#b8734a")
            w, h = wide * 0.4, body * 0.16
            vp = b.vmap("paint", 0, 0.5)
            diamond = [face - ex * w, face - tilt * h, face + ex * w, face + tilt * h]
            if np.dot(np.cross(diamond[1] - diamond[0], diamond[3] - diamond[0]), ez) < 0:
                diamond = diamond[::-1]
            b.poly(diamond, [(0.3, vp), (0.31, vp), (0.32, vp), (0.31, vp)], rust, [ez] * 4)
            if lod == 0:
                for sd in (1, -1):
                    bar = face + tilt * sd * h * 1.6
                    strip = [bar - ex * w * 0.9 - tilt * 0.006, bar + ex * w * 0.9 - tilt * 0.006, bar + ex * w * 0.9 + tilt * 0.006, bar - ex * w * 0.9 + tilt * 0.006]
                    if np.dot(np.cross(strip[1] - strip[0], strip[3] - strip[0]), ez) < 0:
                        strip = strip[::-1]
                    b.poly(strip, [(0.3, vp), (0.31, vp), (0.32, vp), (0.31, vp)], rust * 0.9, [ez] * 4)
    else:
        b.disc(top[0], top[1], top[2], neck * 0.9, "canvas", tint * 0.8, segs=4)
    if lying or tip is not None:
        b.pop()


# ------------------------------------------------------------------------------------------------ the bridge
# frame: x along the span (the banks at -1.05 and 1.05), y = 0 at the page's BRY, z across; the walking line is deck_y(x)
BRIDGE_BANDS = ["0-1", "1-2", "2-3", "2+", "3+"]
SPAN = 1.05
RAIL_RED = "#92402f"


def deck_y(x):
    x = max(-SPAN, min(SPAN, x))
    return 0.36 * (1 - (x / SPAN) ** 2)


def deck_slope(x):
    return math.atan(-0.72 * max(-SPAN, min(SPAN, x)) / SPAN ** 2)


def spread(a, c, count):
    return [a + (c - a) * k / count for k in range(count + 1)]


def build_bridge(b):
    lod = b.lod
    dark_wood = lambda: tone("timber", b.rng.choice(["#4d3221", "#563925", "#432c1d"])) * b.jit(0.06)
    # ---- tier 0: a fallen trunk, mossy on top, with a stump on the bank it fell from
    b.at("0-1", 0)
    count = 10 if lod == 0 else 6 if lod == 1 else 3
    pts, radii = [], []
    for k in range(count + 1):
        x = -1.24 + 2.44 * k / count
        r = 0.19 - 0.05 * k / count + 0.01 * math.sin(k * 2.3)
        pts.append((x, deck_y(x) - r + 0.01, 0.03 * math.sin(k * 1.7)))
        radii.append(r)
    bark = tone("timber", "#5a4330", 1.05)
    tube(b, pts, radii, "timber", bark, segs=9 if lod == 0 else 7 if lod == 1 else 5, moss=0.95, cap_tint=tone("timber", "#b08a5a"))
    b.lathe(-1.42, 0.02, [(0.24, -0.12), (0.2, 0.1), (0.18, 0.34), (0.15, 0.4)], "timber", bark * 0.95, segs=9 if lod == 0 else 6)
    b.disc(-1.42, 0.4, 0.02, 0.15, "plank", tone("plank", "#b08a5a"), segs=9 if lod == 0 else 6)
    if lod < 2:
        for x, ang, length in ((-0.55, 0.9, 0.2), (0.1, -1.1, 0.24), (0.62, 0.5, 0.16)):
            y = deck_y(x) - 0.12
            tip = (x + 0.05, y + math.cos(ang) * length * 0.8 + 0.06, math.sin(ang) * length * 1.4)
            tube(b, [(x, y, math.sin(ang) * 0.12), tip], [0.045, 0.028], "timber", bark, segs=5, cap_tint=tone("timber", "#b08a5a"))
        for x, z, r in ((-0.85, 0.05, 0.11), (-0.35, -0.06, 0.13), (0.2, 0.05, 0.1), (0.7, -0.03, 0.09), (-1.42, 0.02, 0.1)):
            y = 0.41 if x < -1.3 else deck_y(x) + 0.0
            b.blob((x, y, z), r, paint("#5f6c34"), (1.0, 0.3, 0.8))
        for x, sd in ((-0.95, 1), (0.9, -1), (-0.2, 1), (0.45, 1), (-0.6, -1)):  # small ferns rooted in the moss
            for k in range(4 if lod == 0 else 2):
                leaf(b, (x + b.rand(-0.04, 0.04), deck_y(x) - 0.06, sd * 0.11), sd * 1.5 + b.rand(-0.9, 0.9), b.rand(0.08, 0.12), paint(b.rng.choice(LEAVES)), droop=0.35)
    if lod == 0:
        for x, y in ((-0.6, -0.06), (-0.52, -0.02), (0.36, -0.04)):
            b.blob((x, deck_y(x) - 0.17 + y, 0.17), 0.045, paint("#e4d8bf"), (1.0, 0.35, 0.8))

    # ---- tier 1: split planks lashed on two logs
    b.at("1-2", 0)
    run = 10 if lod == 0 else 6 if lod == 1 else 3
    for sd in (-0.28, 0.28):
        tube(b, [(x, deck_y(x) - 0.105, sd) for x in spread(-1.14, 1.14, run)], 0.055, "timber", dark_wood(), segs=6 if lod == 0 else 5 if lod == 1 else 4, moss=0.25)
    boards = 14 if lod < 2 else 7
    width = 2 * SPAN / boards
    for k in range(boards):
        x = -SPAN + width * (k + 0.5)
        b.push(x, deck_y(x) - 0.028, b.rand(-0.025, 0.025), ry=b.rand(-0.06, 0.06), rz=deck_slope(x))
        b.box((0, 0, 0), (width * 0.9, 0.05, 0.72 + b.rand(-0.06, 0.05)), tone("plank", b.rng.choice(["#a0704c", "#94663f", "#ab7a52"])) * b.jit(0.08), strip="plank", chamfer=0.008)
        b.pop()
    if lod < 2:
        for x in (-1.0, 1.0):
            for sd in (-1, 1):
                b.beam((x, -0.3, sd * 0.4), (x * 1.03, 0.36, sd * 0.41), 0.05, 0.05, dark_wood(), up=(1, 0, 0), chamfer=0.01)
        tube(b, [(x, deck_y(x) + 0.31 - 0.06 * math.cos(x / SPAN * math.pi / 2), 0.41) for x in spread(-1.02, 1.02, 8 if lod == 0 else 4)], 0.011, "paint", tone("paint", "#8f7a55"), segs=4, caps=False)

    # ---- tier 2: a stone arch with a red painted rail
    b.at("2+", 0)
    half_arch, crown, foot = 0.72, 0.21, -0.5
    ring_t = 0.12

    def intrados(theta):
        return np.array([half_arch * math.sin(theta), foot + (crown - foot) * math.cos(theta)])

    def ring_outer(theta):
        p = intrados(theta)
        n = np.array([math.sin(theta) / half_arch, math.cos(theta) / (crown - foot)])
        return p + n / np.linalg.norm(n) * ring_t

    def under(x):
        """Lowest stone of the wall face at x: the top of the arch ring, or the footing."""
        outer_half = half_arch + ring_t
        if abs(x) >= outer_half:
            return foot
        return foot + (crown - foot + ring_t) * math.sqrt(1 - (x / outer_half) ** 2)

    stones = 13 if lod == 0 else 9 if lod == 1 else 5
    thetas = spread(-math.pi / 2, math.pi / 2, stones)
    columns = sorted(set([round(v, 4) for v in spread(-1.14, 1.14, 12 if lod == 0 else 8 if lod == 1 else 4)] + [-(half_arch + ring_t), half_arch + ring_t]))
    grey = lambda: tone("course", b.rng.choice(["#8f8880", "#7d766e", "#857a6e"])) * b.jit(0.05)
    row_h = 0.2083
    for sd in (1, -1):
        z = sd * 0.36

        def face(pts, uvs, tint):
            b.poly(pts if sd > 0 else pts[::-1], uvs if sd > 0 else uvs[::-1], tint)

        # the arch ring: one stone to each step, lighter than the wall
        travelled = b.rand()
        for k in range(stones):
            a0, a1 = intrados(thetas[k]), intrados(thetas[k + 1])
            o0, o1 = ring_outer(thetas[k]), ring_outer(thetas[k + 1])
            length = np.linalg.norm(a1 - a0) * 1.15
            sub = b.rng.randrange(3)
            va, vb = b.vmap("course", sub, 0.08), b.vmap("course", sub, 0.7)
            ua, ub = travelled, travelled + length / UNITS
            travelled = ub + b.rand(0.02, 0.2)
            face([(a0[0], a0[1], z), (a1[0], a1[1], z), (o1[0], o1[1], z), (o0[0], o0[1], z)], [(ua, va), (ub, va), (ub, vb), (ua, vb)], grey() * 1.12)
        # the wall above and beside it, in courses
        level = foot
        while level < 0.4:
            sub = b.rng.randrange(3)
            u0 = b.rand()
            for xa, xb in zip(columns[:-1], columns[1:]):
                lo_a, lo_b = max(level, under(xa)), max(level, under(xb))
                hi_a, hi_b = min(level + row_h, deck_y(xa) + 0.0), min(level + row_h, deck_y(xb) + 0.0)
                if hi_a - lo_a < 0.004 and hi_b - lo_b < 0.004:
                    continue
                hi_a, hi_b = max(hi_a, lo_a), max(hi_b, lo_b)
                pts = [(xa, lo_a, z), (xb, lo_b, z), (xb, hi_b, z), (xa, hi_a, z)]
                uvs = [(u0 + xa / UNITS, b.vmap("course", sub, (lo_a - level) / row_h)), (u0 + xb / UNITS, b.vmap("course", sub, (lo_b - level) / row_h)),
                       (u0 + xb / UNITS, b.vmap("course", sub, (hi_b - level) / row_h)), (u0 + xa / UNITS, b.vmap("course", sub, (hi_a - level) / row_h))]
                damp = 1 + (DAMP_TINT - 1) * max(0.0, min(1.0, (0.0 - (lo_a + hi_a) / 2) / 0.45)) * 0.8
                face(pts, uvs, grey() * 0.96 * damp)
            level += row_h
    # the soffit of the arch and the faces of the footings that the stream sees
    travelled = 0.0
    for k in range(stones):
        a0, a1 = intrados(thetas[k]), intrados(thetas[k + 1])
        length = np.linalg.norm(a1 - a0)
        b.quad([(a0[0], a0[1], -0.36), (a1[0], a1[1], -0.36), (a1[0], a1[1], 0.36), (a0[0], a0[1], 0.36)], "rubble", 0.62, ulen=length, u0=travelled / UNITS)
        travelled += length
    # the deck: worn flags, and a kerb of capping stones on each side
    deck_cols = spread(-1.14, 1.14, 12 if lod == 0 else 6 if lod == 1 else 3)
    sub = 1
    for xa, xb in zip(deck_cols[:-1], deck_cols[1:]):
        b.quad([(xa, deck_y(xa) - 0.006, 0.36), (xb, deck_y(xb) - 0.006, 0.36), (xb, deck_y(xb) - 0.006, -0.36), (xa, deck_y(xa) - 0.006, -0.36)], "course", tone("course", "#857a6e") * 0.95, sub, ulen=xb - xa, u0=xa / UNITS)
    kerbs = 11 if lod == 0 else 7 if lod == 1 else 0
    for sd in (1, -1):
        if kerbs:
            width = 2.26 / kerbs
            for k in range(kerbs):
                x = -1.13 + width * (k + 0.5)
                b.push(x, deck_y(x) + 0.03, sd * 0.345, rz=deck_slope(x))
                stone_block(b, (0, 0, 0), (width * b.rand(0.9, 0.97), 0.085 + b.rand(-0.008, 0.012), 0.11), tone("course", b.rng.choice(["#9b8f80", "#8f8880", "#a39783"])), chamfer=0.016)
                b.pop()
        else:
            for xa, xb in zip(deck_cols[:-1], deck_cols[1:]):
                pts = [(xa, deck_y(xa) - 0.01, sd * 0.4), (xb, deck_y(xb) - 0.01, sd * 0.4), (xb, deck_y(xb) + 0.07, sd * 0.4), (xa, deck_y(xa) + 0.07, sd * 0.4)]
                b.quad(pts if sd > 0 else pts[::-1], "course", tone("course", "#9b8f80"), 0, ulen=xb - xa)
                top = [(xa, deck_y(xa) + 0.07, sd * 0.4), (xb, deck_y(xb) + 0.07, sd * 0.4), (xb, deck_y(xb) + 0.07, sd * 0.29), (xa, deck_y(xa) + 0.07, sd * 0.29)]
                b.quad(top if sd > 0 else top[::-1], "course", tone("course", "#9b8f80"), 0, ulen=xb - xa)
    if lod < 2:  # moss in the joints by the water, a fern at each footing
        for x, sd in ((-0.95, 1), (0.98, 1), (-1.0, -1), (0.9, -1)):
            b.blob((x, deck_y(x) + 0.075, sd * 0.345), 0.07, paint("#5f6c34"), (1.0, 0.3, 0.7))
            for k in range(2 if lod == 0 else 1):
                leaf(b, (x + b.rand(-0.06, 0.06), -0.02, sd * 0.38), sd * 1.5 + b.rand(-0.6, 0.6), b.rand(0.16, 0.22), paint(b.rng.choice(LEAVES)), droop=0.8)
    # the rail: red paint, worn
    red = lambda: tone("paint", RAIL_RED) * b.jit(0.08)
    for sd in (1, -1):
        z = sd * 0.345
        for x in (-0.53, 0.0, 0.53):
            b.beam((x, deck_y(x) + 0.06, z), (x, deck_y(x) + 0.52, z), 0.055, 0.055, red(), strip="paint", up=(1, 0, 0), chamfer=0.01)
            if lod == 0:
                b.box((x, deck_y(x) + 0.535, z), (0.075, 0.03, 0.075), red() * 0.9, strip="paint", chamfer=0.008)
        for lift, radius in ((0.46, 0.022), (0.27, 0.016)):
            if lod == 2 and lift < 0.4:
                continue
            tube(b, [(x, deck_y(x) + lift, z) for x in spread(-1.0, 1.0, 8 if lod == 0 else 4 if lod == 1 else 2)], radius, "paint", red(), segs=5 if lod == 0 else 4, caps=False)
    # the end posts of the rail give way to the roof posts at tier 3
    b.at("2-3", 0)
    for sd in (1, -1):
        for x in (-1.03, 1.03):
            b.beam((x, -0.05, sd * 0.345), (x, 0.56, sd * 0.345), 0.07, 0.07, red(), strip="paint", up=(1, 0, 0), chamfer=0.012)
            if lod < 2:
                b.lathe(x, sd * 0.345, [(0.05, 0.56), (0.035, 0.6), (0.0, 0.63)], "paint", red() * 0.9, segs=4)

    # ---- tier 3: the roof, high enough to walk under with a hat on
    b.at("3+", 0)
    plate = 1.44
    for x in (-SPAN, SPAN):
        for sd in (1, -1):
            z = sd * 0.42
            b.beam((x, -0.12, z), (x, plate, z), 0.1, 0.1, dark_wood(), up=(1, 0, 0), chamfer=0.018, caps=False)
            stone_block(b, (x, -0.03, z), (0.2, 0.1, 0.2), tone("course", "#8f8880"))
            if lod < 2:  # braces to the plate and to the tie beam
                inward = -1 if x > 0 else 1
                b.beam((x, plate - 0.36, z), (x + inward * 0.3, plate - 0.04, z), 0.06, 0.07, dark_wood(), up=(0, 0, 1), chamfer=0.012)
                b.beam((x, plate - 0.32, z), (x, plate - 0.04, z - sd * 0.24), 0.06, 0.07, dark_wood(), up=(1, 0, 0), chamfer=0.012)
        b.beam((x, plate, -0.56), (x, plate, 0.56), 0.09, 0.09, dark_wood(), chamfer=0.016)
        if lod < 2:
            b.beam((x, plate, 0.0), (x, plate + 0.42, 0.0), 0.07, 0.07, dark_wood(), up=(1, 0, 0), chamfer=0.012, caps=False)
            for sd in (1, -1):
                b.beam((x, plate + 0.04, sd * 0.34), (x, plate + 0.3, sd * 0.03), 0.05, 0.055, dark_wood(), up=(1, 0, 0), chamfer=0.01, caps=False)
    for sd in (1, -1):
        b.beam((-1.22, plate + 0.05, sd * 0.42), (1.22, plate + 0.05, sd * 0.42), 0.1, 0.09, dark_wood(), chamfer=0.016)
    gable_roof(b, -1.3, 1.3, plate + 0.5, 0.68, 0.5, 4, sag=0.1, moss_seed=7, kick=0.04, far_segs=4)
    for x in (-SPAN, SPAN):
        for sd in (1, -1):
            if lod < 2:
                b.beam((x, 1.14, sd * 0.47), (x, 1.14, sd * 0.61), 0.016, 0.016, 1.0, strip="iron", chamfer=0, caps=False)
            if lod < 2 or sd > 0:
                lantern(b, (x, 0.92, sd * 0.6), 0.05, hang=(x, 1.14, sd * 0.6))
            near = (x < 0) == (sd > 0)  # two of the four have climbed to the plate and hang a loose end over the bank; the other two are younger
            vine(b, (x, 0.12, sd * 0.42), (x, 1.22 if near else 0.98, sd * 0.42), turns=1.3 if near else 0.9, radius=0.075, count=None if near else (12 if lod == 0 else 6),
                 trail=0.36 if near else 0.2, trail_to=(1.0 if x > 0 else -1.0, -0.35 * sd))


# ------------------------------------------------------------------------------------------------ the dock and the boathouse
# pieces: 0 the deck (origin at its bank end, y = 0 on the boards, z out over the pond), 1 the rod rack, 2 the stool,
# 3 the frog post, 4 the boathouse (y = 0 where the page's ground is: the back stands on the bank, the front in the water)
DOCK_BANDS = ["1+", "2+", "3+", "4+"]
DOCK_PIECES = ["dock", "rack", "stool", "frog", "boathouse"]
DECK_END, DECK_FAR = 1.92, 2.82


def deck_boards(b, z0, z1, count, width=0.72):
    step = (z1 - z0) / count
    for k in range(count):
        z = z0 + step * (k + 0.5)
        b.push(b.rand(-0.015, 0.015), -0.02, z, ry=b.rand(-0.035, 0.035))
        b.box((0, 0, 0), (width + b.rand(-0.05, 0.04), 0.04, step * 0.88), tone("plank", b.rng.choice(["#a0704c", "#94663f", "#ab7a52", "#8d6743"])) * b.jit(0.07), strip="plank", chamfer=0.007)
        b.pop()


def pile(b, x, z, top, foot=-0.86, radius=0.047, wrap=False):
    lod = b.lod
    wood = tone("timber", "#4d3221") * b.jit(0.08)
    tube(b, [(x, foot, z), (x + b.rand(-0.01, 0.01), top - 0.02, z), (x, top, z)], [radius * 1.08, radius, radius * 0.9], "timber", wood, segs=7 if lod == 0 else 5 if lod == 1 else 4, moss=0.2, cap_tint=tone("timber", "#8d6743"))
    if wrap and lod < 2:
        b.lathe(x, z, [(radius + 0.012, top - 0.1), (radius + 0.016, top - 0.075), (radius + 0.012, top - 0.05)], "paint", tone("paint", "#b8a070"), segs=7 if lod == 0 else 5)


def hull(b, length=1.0, beam=0.34, depth=0.19):
    """A small rowing boat lying along z with its bow at +z; y = 0 is the keel."""
    lod = b.lod
    stations = 7 if lod == 0 else 5 if lod == 1 else 3
    outside = tone("plank", "#8a6a40")
    inside = tone("plank", "#6b4a30")
    rings = []
    for k in range(stations + 1):
        t = k / stations
        z = -length / 2 + length * t
        fullness = 0.82 + 0.18 * math.sin(min(1.0, t / 0.45) * math.pi / 2) if t < 0.45 else math.cos((t - 0.45) / 0.55 * math.pi / 2) ** 0.75
        half = max(0.012, beam / 2 * fullness)
        sheer = depth * (1.0 + 0.22 * (2 * t - 1) ** 2 + 0.2 * max(0.0, t - 0.6))
        keel = depth * 0.34 * max(0.0, t - 0.62) ** 1.5 / 0.38 ** 1.5
        rings.append([(-half, sheer, z), (-half * 0.74, keel + depth * 0.2, z), (0.0, keel, z), (half * 0.74, keel + depth * 0.2, z), (half, sheer, z)])
    for k in range(stations):
        for j in range(4):
            a, c = rings[k][j], rings[k][j + 1]
            d, e = rings[k + 1][j + 1], rings[k + 1][j]
            sub = j % 3
            b.quad([a, c, d, e], "plank", outside * b.jit(0.05), sub, ulen=length / stations, u0=k * length / stations / UNITS)  # outside
            lift = lambda p: (p[0] * 0.9, p[1] + 0.012, p[2])
            b.quad([lift(c), lift(a), lift(e), lift(d)], "plank", inside, sub, ulen=length / stations, u0=k * length / stations / UNITS)  # inside
    stern = rings[0]
    b.poly([stern[0], stern[4], stern[3], stern[2], stern[1]], [(0.1 + p[0] / UNITS, b.vmap("plank", 1, min(1.0, p[1] / depth))) for p in (stern[0], stern[4], stern[3], stern[2], stern[1])], outside * 0.9)
    if lod < 2:
        for z in (-length * 0.2, length * 0.14):
            k = min(stations - 1, int((z + length / 2) / length * stations))
            half = abs(rings[k][0][0]) * 0.92
            b.box((0, depth * 0.72, z), (2 * half, 0.022, 0.1), tone("plank", "#a07a40"), strip="plank", chamfer=0.005)
        for sd in (-1, 1):  # gunwales
            tube(b, [(p[4 if sd > 0 else 0][0], p[0][1] + 0.008, p[0][2]) for p in rings], 0.014, "timber", tone("timber", "#5a3a2a"), segs=4, caps=False)
    if lod == 0:
        for sd in (-1, 1):  # the oars, shipped
            tube(b, [(sd * 0.07, depth * 0.78, -length * 0.36), (sd * 0.09, depth * 0.82, length * 0.3)], 0.011, "plank", tone("plank", "#b8a888"), segs=4)
            b.box((sd * 0.07, depth * 0.78, -length * 0.4), (0.05, 0.012, 0.16), tone("plank", "#b8a888"), strip="plank", chamfer=0.003)


def build_dock(b):
    lod = b.lod
    dark_wood = lambda: tone("timber", b.rng.choice(["#4d3221", "#563925", "#432c1d"])) * b.jit(0.06)
    # ---- tier 1: the deck and the fish basket
    b.at("1+", 0)
    deck_boards(b, -0.06, DECK_END + 0.05, 14 if lod < 2 else 7)
    for x in (-0.25, 0.25):
        b.beam((x, -0.075, -0.08), (x, -0.075, DECK_END + 0.02), 0.07, 0.07, dark_wood(), chamfer=0.012 if lod == 0 else 0, caps=False)
    for k, t in enumerate((0.3, 0.65, 1.0)):
        for sd in (-1, 1):
            pile(b, sd * 0.36, DECK_END * t, 0.1 + 0.07 * ((k + (sd > 0)) % 2), wrap=(k == 2 and sd < 0))
    if lod < 2:  # two sleepers where the boards meet the bank
        for z in (-0.02, 0.2):
            tube(b, [(-0.42, -0.085, z), (0.42, -0.085, z + 0.02)], 0.05, "timber", dark_wood(), segs=5)
    bx, bz = -0.25, DECK_END
    weave = tone("canvas", "#b89664")
    around = 10 if lod == 0 else 7 if lod == 1 else 5
    b.lathe(bx, bz, [(0.09, 0.0), (0.118, 0.07), (0.13, 0.16), (0.137, 0.175)], "canvas", weave, segs=around)
    b.disc(bx, 0.13, bz, 0.122, "paint", tone("paint", "#5a4630"), segs=around)
    if lod < 2:
        b.lathe(bx, bz, [(0.14, 0.168), (0.143, 0.18), (0.13, 0.19)], "canvas", weave * 0.85, segs=around)
        arc = [(bx + math.cos(a) * 0.125, 0.18 + math.sin(a) * 0.1, bz) for a in spread(0.0, math.pi, 6 if lod == 0 else 3)]
        tube(b, arc, 0.009, "canvas", weave * 0.8, segs=4, caps=False)
    if lod == 0:  # a mooring cleat and a coil of rope
        b.box((0.2, 0.02, 0.9), (0.04, 0.035, 0.14), 1.0, strip="iron", chamfer=0.006)
        for k in range(3):
            b.lathe(0.18, 0.42, [(0.075 - k * 0.012, 0.004 + k * 0.016), (0.085 - k * 0.012, 0.012 + k * 0.016), (0.075 - k * 0.012, 0.02 + k * 0.016)], "paint", tone("paint", "#b8a070"), segs=8)

    # ---- tier 2: a longer deck with a lamp at its end, and the rack of silver rods on the bank
    b.at("2+", 0)
    deck_boards(b, DECK_END + 0.06, DECK_FAR + 0.04, 6 if lod < 2 else 3)
    for x in (-0.25, 0.25):
        b.beam((x, -0.075, DECK_END + 0.02), (x, -0.075, DECK_FAR), 0.07, 0.07, dark_wood(), chamfer=0, caps=False)
    pile(b, -0.36, DECK_FAR - 0.05, 0.14, wrap=True)
    pile(b, 0.36, DECK_FAR - 0.05, 0.62, radius=0.043)
    if lod < 2:
        b.beam((0.36, 0.56, DECK_FAR - 0.05), (0.14, 0.62, DECK_FAR - 0.05), 0.02, 0.02, 1.0, strip="iron", chamfer=0, caps=False)
    lantern(b, (0.14, 0.34, DECK_FAR - 0.05), 0.052, hang=(0.14, 0.62, DECK_FAR - 0.05))
    b.at("2+", 1)
    silver = tone("paint", "#c8ccd2")
    for sd in (-1, 1):
        tube(b, [(sd * 0.24, -0.06, 0.0), (sd * 0.235, 0.56, 0.0)], [0.036, 0.03], "timber", dark_wood(), segs=6 if lod == 0 else 4)
        if lod < 2:
            for fork in (-1, 1):
                tube(b, [(sd * 0.235, 0.54, 0.0), (sd * 0.235, 0.66, fork * 0.05)], [0.02, 0.013], "timber", dark_wood(), segs=4)
    tube(b, [(-0.3, 0.57, 0.0), (0.3, 0.57, 0.0)], 0.024, "timber", tone("timber", "#6b4a30"), segs=6 if lod == 0 else 4)
    for sd, lean in ((-1, 0.0), (1, 0.03)):
        x = sd * 0.09
        tube(b, [(x, 0.02, -0.3), (x + lean, 0.6, 0.012), (x + lean * 1.6, 1.02, 0.24)], [0.013, 0.009, 0.004], "paint", silver, segs=5 if lod == 0 else 3, caps=False)
        if lod < 2:
            b.blob((x + 0.016, 0.2, -0.2), 0.026, tone("paint", "#8f8880"), (0.6, 1.0, 1.0))
            tube(b, [(x, 0.03, -0.31), (x, 0.17, -0.225)], 0.017, "paint", tone("paint", "#6b4a30"), segs=5 if lod == 0 else 3)
    if lod < 2:
        b.lathe(0.36, -0.12, [(0.06, 0.0), (0.075, 0.12), (0.078, 0.125)], "paint", tone("paint", "#7d766e"), segs=8 if lod == 0 else 5)
        b.disc(0.36, 0.1, -0.12, 0.07, "paint", tone("paint", "#4a6a7a"), segs=8 if lod == 0 else 5)

    # ---- tier 3: the fishing stool and the stone frog on its post
    b.at("3+", 2)
    around = 12 if lod == 0 else 8 if lod == 1 else 6
    seat = tone("plank", "#8d6743")
    b.lathe(0.0, 0.0, [(0.15, 0.335), (0.19, 0.35), (0.19, 0.372), (0.175, 0.378)], "plank", seat, segs=around)
    b.disc(0.0, 0.378, 0.0, 0.176, "plank", seat * 1.05, segs=around)
    for k in range(3):
        a = 2.1 * k + 0.5
        tube(b, [(math.cos(a) * 0.17, -0.03, math.sin(a) * 0.17), (math.cos(a) * 0.1, 0.345, math.sin(a) * 0.1)], [0.024, 0.02], "timber", dark_wood(), segs=5 if lod == 0 else 4)
    if lod == 0:
        tube(b, [(math.cos(a) * 0.125, 0.15, math.sin(a) * 0.125) for a in (0.5, 2.6, 4.7, 6.78)], 0.011, "timber", dark_wood(), segs=4, caps=False)
    b.at("3+", 3)
    tube(b, [(0.0, -0.05, 0.0), (0.0, 0.42, 0.0)], [0.05, 0.043], "timber", dark_wood(), segs=7 if lod == 0 else 5, moss=0.3)
    frog = paint("#8f9a6a")
    b.blob((0.0, 0.475, -0.01), 0.1, frog, (1.0, 0.62, 0.95))
    b.blob((0.0, 0.51, 0.06), 0.068, frog * 1.04, (1.05, 0.7, 0.9))
    if lod < 2:
        for sd in (-1, 1):
            b.blob((sd * 0.045, 0.56, 0.065), 0.03, paint("#a4ae84"))
            b.blob((sd * 0.047, 0.565, 0.09), 0.012, paint("#2b241c"))
            b.blob((sd * 0.085, 0.435, 0.03), 0.045, frog * 0.92, (0.8, 0.6, 1.3))
            b.blob((sd * 0.06, 0.425, 0.095), 0.03, frog * 0.92, (0.9, 0.5, 1.1))

    # ---- tier 4: the boathouse
    b.at("4+", 4)
    boathouse(b)


def rough_stone(b, centre, radius, height, sides=6, tint=1.0, tint_low=None, turn=0.0, lean=(0.0, 0.0), squash=1.0, sub=0, taper=0.72):
    """A field stone, roughly split: an uneven ring of flat faces that swells a little above its foot and closes to a
    smaller, tilted top. Its numbers come from the builder's stream (use b.own for a stone added later)."""
    cx, cy, cz = centre
    tint = np.asarray(tint, dtype=float) * np.ones(3)
    low = tint if tint_low is None else np.asarray(tint_low, dtype=float) * np.ones(3)
    out = [b.rand(0.82, 1.12) for _ in range(sides)]
    swell = [b.rand(1.02, 1.14) for _ in range(sides)]
    crown = [b.rand(0.85, 1.1) for _ in range(sides)]
    u0 = b.rand()
    if b.lod == 2:
        out, swell, crown = [1.0] * sides, [1.0] * sides, [1.0] * sides
    levels = [(0.0, [o for o in out], low), (0.45, [o * s for o, s in zip(out, swell)], (low + tint) / 2), (1.0, [o * taper * c for o, c in zip(out, crown)], tint)]
    if b.lod > 0:
        levels = [levels[0], levels[2]]
    rings = []
    for h, radii, colour in levels:
        ring = []
        for k in range(sides):
            ang = turn + 2 * math.pi * k / sides
            dx, dz = math.cos(ang) * radii[k] * radius, math.sin(ang) * radii[k] * radius * squash
            ring.append(np.array([cx + dx, cy + height * h * (1 + lean[0] * dx / radius + lean[1] * dz / radius), cz + dz]))
        rings.append((ring, colour))
    span = 2 * math.pi * radius / sides
    for (ring_a, col_a), (ring_c, col_c) in zip(rings[:-1], rings[1:]):
        for k in range(sides):
            n = (k + 1) % sides
            b.quad([ring_a[n], ring_a[k], ring_c[k], ring_c[n]], "course", np.array([col_a, col_a, col_c, col_c]) * (0.93 + 0.14 * ((k * 7) % 5) / 4), sub, ulen=span, u0=u0 + k * span / UNITS)
    top = rings[-1][0][::-1]
    b.poly(top, [(0.5 + (p[0] - cx) / UNITS, b.vmap("course", sub, 0.5 + 0.45 * (p[2] - cz) / (radius * 1.2))) for p in top], tint * 1.1)


def footing(b, x, z, ground, water=None, seed=1):
    """What a post stands on. In the pond: a pier of two field stones, the lower one broad and green with weed under
    the water, the upper one dry and pale on top, a third stone wedged beside them, moss where the post meets the stone
    and weed at the water line. On the bank: one pad stone sunk in the turf with moss on its shoulders."""
    lod = b.lod
    with b.own(seed):
        turn_low, turn_high, turn_wedge = b.rand(0, 6.28), b.rand(0, 6.28), b.rand(0, 6.28)
        off = (b.rand(-0.03, 0.03), b.rand(-0.03, 0.03))
        grey = [tone("course", c) * b.jit(0.05) for c in (b.rng.choice(["#8f8880", "#7d766e"]), b.rng.choice(["#9b8f80", "#8f8880", "#857a6e"]), "#7d766e")]
        moss_at = [(b.rand(0, 6.28), b.rand(0.05, 0.075)) for _ in range(3)]
        subs = [b.rng.randrange(3) for _ in range(3)]
        tilt = (b.rand(-0.12, 0.12), b.rand(-0.12, 0.12))
        moss = paint("#5f6c34")
        weed = np.array([0.62, 0.8, 0.52])
        if water is not None:
            dry = water + 0.14
            with b.own(seed + 1):
                rough_stone(b, (x + off[0], ground - 0.06, z + off[1]), 0.25, water - 0.03 - ground + 0.06, 6 if lod < 2 else 5, grey[0] * weed, grey[0] * weed * 0.7, turn_low, sub=subs[0], taper=0.8)
            if lod == 2:
                with b.own(seed + 2):
                    rough_stone(b, (x, water - 0.06, z), 0.17, dry - water + 0.06, 5, grey[1], grey[1] * weed, turn_high, sub=subs[1])
                return
            with b.own(seed + 2):
                rough_stone(b, (x, water - 0.07, z), 0.175, dry - water + 0.07, 6, grey[1] * 1.05, grey[1] * weed, turn_high, tilt, sub=subs[1], taper=0.74)
            if lod == 0:
                with b.own(seed + 3):
                    rough_stone(b, (x + math.cos(turn_wedge) * 0.24, water - 0.1, z + math.sin(turn_wedge) * 0.24), 0.1, 0.17, 5, grey[2], grey[2] * weed, turn_wedge, sub=subs[2], taper=0.6)
            for k, (ang, r) in enumerate(moss_at[:3 if lod == 0 else 1]):
                if k == 0:   # a cushion on top, against the post
                    b.blob((x + math.cos(ang) * 0.085, dry + 0.005, z + math.sin(ang) * 0.085), r, moss, (1.3, 0.4, 1.1))
                else:        # and weed over the edge at the water line
                    b.blob((x + math.cos(ang) * 0.17, water + 0.015, z + math.sin(ang) * 0.17), r * 0.9, moss * np.array([0.8, 0.95, 0.8]), (1.1, 0.6, 1.1))
            return
        with b.own(seed + 2):
            rough_stone(b, (x + off[0] * 0.5, ground - 0.07, z + off[1] * 0.5), 0.18, 0.18, 6 if lod < 2 else 5, grey[1] * 1.04, grey[1] * DAMP_TINT, turn_high, tilt, sub=subs[1], taper=0.76)
        if lod < 2:
            for ang, r in moss_at[:2 if lod == 0 else 1]:
                b.blob((x + math.cos(ang) * 0.11, ground + 0.1, z + math.sin(ang) * 0.11), r, moss, (1.3, 0.4, 1.1))


def boathouse(b):
    lod = b.lod
    dark_wood = lambda: tone("timber", b.rng.choice(["#4d3221", "#563925", "#432c1d"])) * b.jit(0.06)
    hx, hz, plate, back_ground = 0.7, 0.6, 1.2, 0.26
    cream = tone("plaster", "#e4d8bf")
    # on the page the pond lies 0.03 above this frame's origin and its bed 0.2 below; the bank under the back posts is 0.25 (left) and 0.3 (right) up
    for k, (x, z, ground, water) in enumerate(((-hx, hz, -0.2, 0.03), (hx, hz, -0.2, 0.03), (-hx, -hz, 0.25, None), (hx, -hz, 0.3, None))):
        footing(b, x, z, ground, water, seed=4100 + k)
    for x in (-hx, hx):
        for z in (-hz, hz):
            b.beam((x, -0.45 if z > 0 else 0.1, z), (x, plate, z), 0.1, 0.1, dark_wood(), up=(1, 0, 0), chamfer=0.018, caps=False)
    for x in (-hx, hx):  # the long plates and the sills of the side walls
        b.beam((x, plate - 0.03, -hz - 0.1), (x, plate - 0.03, hz + 0.16), 0.1, 0.09, dark_wood(), chamfer=0.016)
        b.beam((x, 0.3, -hz), (x, 0.3, hz), 0.08, 0.08, dark_wood(), chamfer=0.012, caps=False)
        b.beam((x, 0.78, -hz), (x, 0.78, hz), 0.06, 0.06, dark_wood(), chamfer=0.01, caps=False)
    for z in (-hz, hz):
        b.beam((-hx - 0.02, plate - 0.03, z), (hx + 0.02, plate - 0.03, z), 0.09, 0.09, dark_wood(), chamfer=0.016)
    b.beam((-hx, 0.3, -hz), (hx, 0.3, -hz), 0.08, 0.08, dark_wood(), chamfer=0.012, caps=False)
    b.beam((-hx, 0.78, -hz), (hx, 0.78, -hz), 0.06, 0.06, dark_wood(), chamfer=0.01, caps=False)
    # the back wall, the one the island's usual view looks at: plaster in a timber frame over a boarded skirt, with a window
    zb = -hz
    b.quad([(hx, 0.02, zb - 0.02), (-hx, 0.02, zb - 0.02), (-hx, 0.3, zb - 0.02), (hx, 0.3, zb - 0.02)], "plank", tone("plank", "#7a5636"), 0, tint_low=tone("plank", "#7a5636") * DAMP_TINT)
    b.quad([(-hx, 0.02, zb + 0.02), (hx, 0.02, zb + 0.02), (hx, 0.3, zb + 0.02), (-hx, 0.3, zb + 0.02)], "plank", tone("plank", "#5a3b24"), 1)
    b.panel((hx, 0.3, zb - 0.015), (-hx, 0.3, zb - 0.015), plate, plate, "plaster", cream, seg=0.5)
    b.panel((-hx, 0.3, zb + 0.015), (hx, 0.3, zb + 0.015), plate, plate, "plaster", cream * 0.8, seg=0.9)
    if lod < 2:
        for sd in (-1, 1):  # braces
            b.beam((sd * hx, 0.82, zb - 0.03), (sd * (hx - 0.36), plate, zb - 0.03), 0.06, 0.05, dark_wood(), up=(0, 0, 1), chamfer=0.01, caps=False)
            b.beam((sd * 0.2, 0.3, zb - 0.03), (sd * 0.2, 0.78, zb - 0.03), 0.06, 0.05, dark_wood(), up=(0, 0, 1), chamfer=0.01, caps=False)
    # window with a box of flowers
    b.quad([(0.15, 0.86, zb - 0.03), (-0.15, 0.86, zb - 0.03), (-0.15, 1.1, zb - 0.03), (0.15, 1.1, zb - 0.03)], "glass", 1.0, u0=0.1, ulen=0.3)
    for y in (0.86, 1.1):
        b.beam((-0.18, y, zb - 0.04), (0.18, y, zb - 0.04), 0.045, 0.05, dark_wood(), chamfer=0.008)
    for x in (-0.165, 0.165, 0.0):
        b.beam((x, 0.86, zb - 0.04), (x, 1.1, zb - 0.04), 0.03 if x else 0.02, 0.045, dark_wood(), up=(0, 0, 1), chamfer=0, caps=False)
    if lod < 2:
        b.box((0.0, 0.8, zb - 0.09), (0.36, 0.07, 0.09), dark_wood(), chamfer=0.01)
        b.blob((0.0, 0.85, zb - 0.09), 0.05, paint(LEAVES[0]) * 0.85, (3.2, 0.7, 0.9))
        for k in range(5 if lod == 0 else 3):
            flower(b, (-0.14 + 0.28 * k / (4 if lod == 0 else 2) + b.rand(-0.02, 0.02), 0.89 + b.rand(0, 0.04), zb - 0.1 - b.rand(0, 0.03)), b.rand(0.032, 0.042), paint(b.rng.choice(["#d98aa6", "#e9c23f", "#f0e6d0"])))
        for k in range(4 if lod == 0 else 2):
            leaf(b, (-0.14 + 0.09 * k, 0.84, zb - 0.13), -math.pi / 2 + b.rand(-0.8, 0.8), b.rand(0.08, 0.12), paint(b.rng.choice(LEAVES)), droop=0.9)
    # the gable above it, boarded, with a round vent
    ridge, run = 1.78, 0.86
    slope = (ridge - plate - 0.08) / hx

    def gable(z, facing):
        """Upright boards under the roof line; facing is the side they are seen from (-1: from -z)."""
        half = hx + 0.02
        top = lambda x: plate + (ridge - 0.02 - plate) * (1 - abs(x) / half)
        count = 10 if lod == 0 else 6 if lod == 1 else 2
        edges = spread(-half, half, count)
        for xa, xb in zip(edges[:-1], edges[1:]):
            tint = tone("plank", b.rng.choice(["#94663f", "#a0704c", "#8a6440"])) * b.jit(0.05)
            for zz, side, shade in ((z, facing, 1.0), (z - facing * 0.03, -facing, 0.6)):
                bl, br, tr, tl = (xa, plate, zz), (xb, plate, zz), (xb, top(xb), zz), (xa, top(xa), zz)
                pts = [br, tr, tl, bl] if side > 0 else [bl, tl, tr, br]
                b.quad(pts, "plank", tint * shade, b.rng.randrange(3), ulen=max(top(xa), top(xb)) - plate)

    gable(zb - 0.015, -1)
    if lod < 2:
        vent = [(math.cos(a) * 0.075, 1.42 + math.sin(a) * 0.075, zb - 0.02) for a in spread(0.0, 2 * math.pi, 8)[:-1]]
        b.poly(vent[::-1], [(0.3 + 0.01 * k, b.vmap("paint", 0, 0.5)) for k in range(len(vent))], tone("paint", "#241a14"))
    # the side walls: plaster above a boarded skirt, open towards the pond for the last third
    for sd in (-1, 1):
        x = sd * hx
        z0, z1 = -hz, 0.18
        outer = [(x + sd * 0.02, 0.02, z0), (x + sd * 0.02, 0.02, z1)]
        skirt = [(outer[0][0], 0.02, z0), (outer[1][0], -0.3, z1), (outer[1][0], 0.3, z1), (outer[0][0], 0.3, z0)]
        b.quad(skirt if sd < 0 else [skirt[1], skirt[0], skirt[3], skirt[2]], "plank", tone("plank", "#7a5636"), 2, tint_low=tone("plank", "#7a5636") * DAMP_TINT)
        inner = [(x - sd * 0.02, 0.02, z0), (x - sd * 0.02, -0.3, z1), (x - sd * 0.02, 0.3, z1), (x - sd * 0.02, 0.3, z0)]
        b.quad(inner if sd > 0 else [inner[1], inner[0], inner[3], inner[2]], "plank", tone("plank", "#5a3b24"), 1)
        if sd < 0:
            b.panel((x - 0.015, 0.3, z0), (x - 0.015, 0.3, z1), plate, plate, "plaster", cream, seg=0.5)
            b.panel((x + 0.015, 0.3, z1), (x + 0.015, 0.3, z0), plate, plate, "plaster", cream * 0.8, seg=0.9)
        else:
            b.panel((x + 0.015, 0.3, z1), (x + 0.015, 0.3, z0), plate, plate, "plaster", cream, seg=0.5)
            b.panel((x - 0.015, 0.3, z0), (x - 0.015, 0.3, z1), plate, plate, "plaster", cream * 0.8, seg=0.9)
        b.beam((x, 0.3, z1), (x, plate, z1), 0.07, 0.07, dark_wood(), up=(1, 0, 0), chamfer=0.012, caps=False)
        if lod < 2:
            b.beam((x + sd * 0.03, 0.8, z1), (x + sd * 0.03, plate, z1 - 0.34), 0.05, 0.06, dark_wood(), up=(1, 0, 0), chamfer=0.01, caps=False)
            b.beam((x, plate - 0.3, hz), (x, plate, hz - 0.28), 0.06, 0.07, dark_wood(), up=(1, 0, 0), chamfer=0.012)
    # the open front: a tie beam with a king post, and the lamp over the water
    b.beam((0.0, plate + 0.08, hz), (0.0, ridge - 0.08, hz), 0.07, 0.07, dark_wood(), up=(1, 0, 0), chamfer=0.012, caps=False)
    if lod < 2:
        for sd in (-1, 1):
            b.beam((sd * 0.5, plate + 0.1, hz), (sd * 0.04, ridge - 0.18, hz), 0.05, 0.055, dark_wood(), up=(0, 0, 1), chamfer=0.01, caps=False)
            b.beam((sd * hx, plate - 0.3, hz), (sd * (hx - 0.28), plate, hz), 0.06, 0.07, dark_wood(), up=(0, 0, 1), chamfer=0.012)
    lantern(b, (0.0, 0.84, hz + 0.02), 0.055, hang=(0.0, plate, hz + 0.02))
    # the roof, its ridge running out towards the pond
    b.push(0.0, 0.0, 0.0, ry=-math.pi / 2)
    gable_roof(b, -hz - 0.22, hz + 0.3, ridge, run, run * slope, 4, sag=0.03, moss_seed=11, kick=0.03)
    b.pop()
    # the boat, afloat inside
    b.push(0.05, 0.035, 0.08, ry=0.06)
    hull(b)
    b.pop()
    if lod < 2:  # a mooring line from the bow to the front post
        rope(b, (0.05, 0.27, 0.56), (hx - 0.05, 0.5, hz), sag=0.1, radius=0.008)
    # against the back wall, on the bank: an oar, a barrel, a crate and a coil of net
    yb = back_ground
    if lod < 2:
        tube(b, [(0.48, yb + 0.02, zb - 0.2), (0.44, yb + 0.6, zb - 0.09), (0.42, 1.14, zb - 0.045)], 0.013, "plank", tone("plank", "#b8a888"), segs=5 if lod == 0 else 3)
        b.push(0.42, 1.14, zb - 0.045, rx=-0.1)
        b.box((0.0, 0.11, 0.0), (0.075, 0.24, 0.014), tone("plank", "#b8a888"), strip="plank", chamfer=0.004)
        b.pop()
    around = 10 if lod == 0 else 7 if lod == 1 else 5
    b.lathe(-0.42, zb - 0.24, [(0.1, yb - 0.08), (0.125, yb + 0.1), (0.125, yb + 0.2), (0.1, yb + 0.33)], "plank", tone("plank", "#8d6743"), segs=around, sub=1)
    b.disc(-0.42, yb + 0.33, zb - 0.24, 0.1, "plank", tone("plank", "#a0704c"), segs=around)
    if lod < 2:
        for y in (yb + 0.06, yb + 0.25):
            b.lathe(-0.42, zb - 0.24, [(0.128, y), (0.128, y + 0.025)], "iron", 1.0, segs=around)
        b.push(-0.08, yb, zb - 0.3, ry=0.35)
        b.box((0.0, 0.07, 0.0), (0.26, 0.18, 0.2), tone("plank", "#a0704c"), strip="plank", chamfer=0.01)
        b.pop()
        for k in range(3):
            b.lathe(0.16, zb - 0.27, [(0.085 - k * 0.014, yb + 0.0 + k * 0.02), (0.097 - k * 0.014, yb + 0.012 + k * 0.02), (0.085 - k * 0.014, yb + 0.026 + k * 0.02)], "paint", tone("paint", "#6f8a80"), segs=8 if lod == 0 else 5)


# ------------------------------------------------------------------------------------------------ the hen coop
# frame: the page's coop group (the pop hole faces +z, the wing and the yard lie along +x), y = 0 on the yard
COOP_BANDS = ["1-2", "1+", "2+", "3+"]
STRAW = "#bfa560"


def straw(b, at, count, spread_r=0.1, length=(0.1, 0.16)):
    """Loose stalks: thin blades lying every way."""
    v = b.vmap("paint", 0, 0.5)
    for _ in range(count * 3):
        base = np.array([at[0] + b.rand(-spread_r, spread_r), at[1] + b.rand(0.0, 0.015), at[2] + b.rand(-spread_r, spread_r)])
        ang, reach = b.rand(0, 6.28), b.rand(*length)
        along = np.array([math.cos(ang), b.rand(0.0, 0.45), math.sin(ang)]) * reach
        side = np.array([-math.sin(ang), 0.0, math.cos(ang)]) * 0.006
        b.both([tuple(base - side), tuple(base + side), tuple(base + along)], [(0.3, v), (0.31, v), (0.305, v)], paint(STRAW) * b.jit(0.15), back=0.8)


def hutch(b, x0, x1, hz, floor, eave, ridge, run, rows, seed, legs, over=(0.1, 0.1)):
    """A boarded hutch on legs with a shingled roof, its ridge along x."""
    lod = b.lod
    dark_wood = lambda: tone("timber", b.rng.choice(["#4d3221", "#563925", "#432c1d"])) * b.jit(0.06)
    boards = lambda: tone("plank", b.rng.choice(["#a0704c", "#94663f", "#ab7a52"])) * b.jit(0.05)
    for x, z in legs:
        b.beam((x, -0.03, z), (x, floor + 0.02, z), 0.06, 0.06, dark_wood(), up=(1, 0, 0), chamfer=0.01, caps=False)
        if lod < 2:
            stone_block(b, (x, 0.0, z), (0.12, 0.05, 0.12), tone("course", "#7d766e") * 0.9, chamfer=0.012)
    b.box(((x0 + x1) / 2, floor - 0.02, 0.0), (x1 - x0 + 0.04, 0.045, 2 * hz + 0.04), dark_wood(), chamfer=0.01)
    for sd in (1, -1):
        pts = [(x0, floor, sd * hz), (x1, floor, sd * hz), (x1, eave, sd * hz), (x0, eave, sd * hz)]
        b.quad(pts if sd > 0 else pts[::-1], "plank", boards(), b.rng.randrange(3), tint_low=tone("plank", "#7a5636"))
    for x, facing in ((x0, -1), (x1, 1)):
        pts = [(x, floor, facing * hz), (x, floor, -facing * hz), (x, eave, -facing * hz), (x, ridge - 0.02, 0.0), (x, eave, facing * hz)]
        uvs = [(0.3 + p[2] / UNITS, b.vmap("plank", 1, min(1.0, (p[1] - floor) / (ridge - floor)))) for p in pts]
        b.poly(pts, uvs, boards() * 0.95)
    if lod < 2:
        for x in (x0, x1):
            for z in (-hz, hz):
                b.beam((x, floor, z), (x, eave + 0.01, z), 0.045, 0.045, dark_wood(), up=(1, 0, 0), chamfer=0.008, caps=False)
    gable_roof(b, x0 - over[0], x1 + over[1], ridge, run, (ridge - eave - 0.012) * run / hz, rows, sag=0.012, moss_seed=seed, thick=0.016, kick=0.012, scale=0.5)


def build_coop(b):
    lod = b.lod
    dark_wood = lambda: tone("timber", b.rng.choice(["#4d3221", "#563925", "#432c1d"])) * b.jit(0.06)
    hole = tone("paint", "#241a14")
    # ---- tier 1: the raised coop
    b.at("1+")
    floor, eave, ridge, hz = 0.15, 0.5, 0.76, 0.275
    hutch(b, -0.4, 0.4, hz, floor, eave, ridge, 0.37, 4, 21, [(-0.35, -0.22), (0.35, -0.22), (-0.35, 0.22), (0.35, 0.22)])
    # the pop hole, with an arched head, and a shuttered window at the back
    zf = hz + 0.004
    arch = [(-0.05, floor + 0.01), (0.15, floor + 0.01), (0.15, floor + 0.17), (0.11, floor + 0.23), (0.05, floor + 0.25), (-0.01, floor + 0.23), (-0.05, floor + 0.17)]
    b.poly([(x, y, zf) for x, y in arch], [(0.3 + 0.01 * k, b.vmap("paint", 0, 0.5)) for k in range(len(arch))], hole)
    new_wood = tone("paint", "#d6b684")  # sawn boards not yet weathered: the lightest wood of the coop
    with b.own(1031):
        # daylight that falls through the hole onto the straw of the floor: a warm wedge low in the dark
        sun_low, sun_high = tone("paint", "#e2bd68"), tone("paint", "#5a4226")
        vp = b.vmap("paint", 0, 0.5)
        b.poly([(-0.035, floor + 0.012, zf + 0.005), (0.135, floor + 0.012, zf + 0.005), (0.105, floor + 0.085, zf + 0.005), (0.0, floor + 0.07, zf + 0.005)],
               [(0.3, vp), (0.31, vp), (0.31, vp), (0.3, vp)], np.array([sun_low, sun_low, sun_high, sun_high]))
        # the door, hung on the jamb away from the ramps and left standing open: it reaches out past the eave into the sun
        b.push(-0.065, 0.0, zf + 0.012, ry=-0.42)
        b.box((0.0, floor + 0.118, 0.11), (0.016, 0.2, 0.2), new_wood, strip="paint", chamfer=0.004 if lod < 2 else 0)
        b.box((0.0, floor + 0.232, 0.11), (0.016, 0.03, 0.13), new_wood * 0.94, strip="paint", chamfer=0.004 if lod < 2 else 0)
        if lod < 2:
            for y in (floor + 0.06, floor + 0.18):
                b.box((0.011, y, 0.11), (0.008, 0.026, 0.19), tone("plank", "#8a5f3c"), strip="plank", chamfer=0)
        if lod == 0:
            b.box((0.012, floor + 0.12, 0.185), (0.01, 0.012, 0.03), 1.0, strip="iron", chamfer=0)
        b.pop()
    if lod < 2:
        for a, c in zip(arch[1:], arch[2:] + arch[:1]):
            dark_wood()  # the frame was dark: its numbers are still drawn so that what follows keeps its own
            b.beam((a[0], a[1], zf + 0.012), (c[0], c[1], zf + 0.012), 0.038, 0.026, new_wood * (0.9 if a[0] == c[0] else 1.0), strip="paint", up=(0, 0, 1), chamfer=0, caps=False)
        b.box((0.05, floor - 0.005, zf + 0.04), (0.26, 0.022, 0.09), tone("plank", "#a0704c"), strip="plank", chamfer=0.005)
    else:  # far away the frame is one pale band over the hole and one each side
        with b.own(1032):
            for x in (-0.062, 0.162):
                b.box((x, floor + 0.1, zf + 0.008), (0.03, 0.2, 0.016), new_wood, strip="paint", chamfer=0)
            b.box((0.05, floor + 0.255, zf + 0.008), (0.2, 0.03, 0.016), new_wood, strip="paint", chamfer=0)
    zr = -hz - 0.004
    b.quad([(0.12, 0.26, zr), (-0.12, 0.26, zr), (-0.12, 0.4, zr), (0.12, 0.4, zr)], "paint", hole, ulen=0.02, v0=0.4, v1=0.6)
    if lod < 2:
        for y in (0.26, 0.4):
            b.beam((-0.14, y, zr - 0.01), (0.14, y, zr - 0.01), 0.028, 0.03, dark_wood(), chamfer=0)
        for x in (-0.13, -0.045, 0.045, 0.13):
            b.beam((x, 0.26, zr - 0.01), (x, 0.4, zr - 0.01), 0.022 if abs(x) > 0.1 else 0.012, 0.025, dark_wood(), up=(0, 0, 1), chamfer=0, caps=False)
    # the nest box on the end, with a lid that lifts
    b.box((-0.47, 0.3, 0.0), (0.14, 0.16, 0.36), tone("plank", "#94663f"), strip="plank", chamfer=0.008)
    b.push(-0.475, 0.39, 0.0, rz=0.3)
    b.box((0.0, 0.0, 0.0), (0.2, 0.02, 0.4), tone("plank", "#7a5636"), strip="plank", chamfer=0.005)
    b.pop()
    if lod < 2:
        for z in (-0.12, 0.12):
            b.box((-0.4, 0.405, z), (0.02, 0.03, 0.05), 1.0, strip="iron", chamfer=0)
    if lod < 2:
        straw(b, (0.05, floor + 0.01, hz + 0.05), 5 if lod == 0 else 3, 0.07, (0.07, 0.11))
    # the first, short ramp
    b.at("1-2")
    b.push(0.05, 0.075, hz + 0.19, rx=0.4)
    b.box((0, 0, 0), (0.17, 0.02, 0.42), tone("plank", "#a0704c"), strip="plank", chamfer=0.005)
    if lod < 2:
        for k in range(3):
            b.box((0, 0.016, -0.13 + 0.13 * k), (0.17, 0.014, 0.022), dark_wood(), chamfer=0)
    b.pop()

    # ---- tier 2: a lower wing of nest boxes, open at the front, and a long ramp
    b.at("2+")
    wf, we, wr, whz = 0.15, 0.42, 0.63, 0.25
    hutch(b, 0.43, 1.12, whz, wf, we, wr, 0.33, 4, 22, [(1.07, -0.2), (1.07, 0.2)], over=(-0.08, 0.1))
    zf = whz + 0.004
    for x0 in (0.5, 0.8):  # two nests behind a perch rail
        b.quad([(x0, wf + 0.06, zf), (x0 + 0.25, wf + 0.06, zf), (x0 + 0.25, we - 0.04, zf), (x0, we - 0.04, zf)], "paint", hole, ulen=0.02, v0=0.4, v1=0.6)
        if lod < 2:
            b.blob((x0 + 0.125, wf + 0.085, zf + 0.0), 0.05, paint(STRAW), (2.2, 0.55, 0.5))
            straw(b, (x0 + 0.125, wf + 0.1, zf + 0.02), 4 if lod == 0 else 2, 0.08, (0.06, 0.1))
    if lod < 2:
        b.beam((0.46, wf + 0.06, zf + 0.012), (1.09, wf + 0.06, zf + 0.012), 0.03, 0.03, dark_wood(), chamfer=0)
        b.beam((0.775, wf + 0.06, zf + 0.012), (0.775, we - 0.04, zf + 0.012), 0.03, 0.025, dark_wood(), up=(0, 0, 1), chamfer=0, caps=False)
        b.beam((0.46, we - 0.04, zf + 0.012), (1.09, we - 0.04, zf + 0.012), 0.03, 0.03, dark_wood(), chamfer=0)
        # a feed pail on the end wall
        b.lathe(1.2, -0.08, [(0.045, 0.22), (0.058, 0.32), (0.06, 0.325)], "paint", tone("paint", "#7d766e"), segs=8 if lod == 0 else 5)
        b.beam((1.13, 0.4, -0.08), (1.2, 0.4, -0.08), 0.014, 0.014, 1.0, strip="iron", chamfer=0, caps=False)
        b.beam((1.2, 0.4, -0.08), (1.2, 0.325, -0.08), 0.008, 0.008, 1.0, strip="iron", chamfer=0, caps=False)
    b.push(0.15, 0.075, hz + 0.44, rx=0.17)
    b.box((0, 0, 0), (0.22, 0.022, 0.9), tone("plank", "#a0704c"), strip="plank", chamfer=0.006)
    if lod < 2:
        for k in range(5):
            b.box((0, 0.018, -0.36 + 0.18 * k), (0.22, 0.016, 0.026), dark_wood(), chamfer=0)
    b.pop()
    if lod < 2:
        straw(b, (0.3, 0.02, 0.5), 8 if lod == 0 else 4, 0.16)

    # ---- tier 3: the hen yard, the trough and the grain, and a weathercock on the roof
    b.at("3+")
    x0, x1, z0, z1 = 1.6, 2.6, -0.8, 0.5
    post = lambda x, z, h=0.46: (b.beam((x, -0.04, z), (x, h, z), 0.06, 0.06, dark_wood(), up=(1, 0, 0), chamfer=0.012, caps=False),
                                 b.lathe(x, z, [(0.045, h), (0.0, h + 0.05)], "timber", dark_wood(), segs=4))
    for x in (x0, x1):
        for z in (z0, z1):
            post(x, z)
    rail = lambda: tone("plank", "#8d6743") * b.jit(0.07)
    pale = lambda: tone("plank", b.rng.choice(["#a88952", "#b89664", "#9a7b48"])) * b.jit(0.07)

    def run_of_pales(a, c, count, skip=()):
        a, c = np.array(a, dtype=float), np.array(c, dtype=float)
        along = (c - a) / np.linalg.norm(c - a)
        for y in (0.13, 0.31):
            if lod == 2 and y < 0.2:
                continue
            b.beam(tuple(a + (0, y, 0)), tuple(c + (0, y, 0)), 0.03, 0.04, rail(), strip="plank", chamfer=0, caps=False)
        if lod == 2:
            return
        for k in range(count):
            if k in skip:
                continue
            p = a + (c - a) * (k + 0.5) / count
            h = 0.36 + b.rand(-0.02, 0.03)
            lean = along * b.rand(-0.012, 0.012)
            top = p + lean + np.array([0.0, h, 0.0])
            side = np.array([-along[2], 0.0, along[0]]) * 0.022
            b.beam(tuple(p + side + (0, 0.02, 0)), tuple(top + side), 0.045, 0.014, pale(), strip="plank", up=tuple(side / 0.022), chamfer=0, caps=False)
            b.poly([tuple(top + side * 1.3 - along * 0.0225), tuple(top + side * 1.3 + along * 0.0225), tuple(top + side * 1.3 + (0, 0.04, 0))],
                   [(0.3, b.vmap("plank", 0, 0.2)), (0.31, b.vmap("plank", 0, 0.2)), (0.305, b.vmap("plank", 0, 0.6))], pale())
            b.poly([tuple(top + side * 0.7 + along * 0.0225), tuple(top + side * 0.7 - along * 0.0225), tuple(top + side * 0.7 + (0, 0.04, 0))],
                   [(0.3, b.vmap("plank", 0, 0.2)), (0.31, b.vmap("plank", 0, 0.2)), (0.305, b.vmap("plank", 0, 0.6))], pale() * 0.8)

    count = 8 if lod == 0 else 5
    run_of_pales((x0, 0, z0), (x1, 0, z0), count)
    run_of_pales((x1, 0, z1), (x0, 0, z1), count)
    run_of_pales((x1, 0, z0), (x1, 0, z1), count + 2)
    run_of_pales((x0, 0, z0), (x0, 0, -0.32), 4 if lod == 0 else 3)   # the side towards the coop keeps a gateway
    post(x0, -0.32, 0.4)
    post(x0, 0.12, 0.4)
    run_of_pales((x0, 0, 0.12), (x0, 0, z1), 3 if lod == 0 else 2)
    if lod < 2:  # the gate, left ajar
        b.push(x0, 0.0, 0.12, ry=2.2)
        for y in (0.13, 0.31):
            b.beam((0, y, 0.02), (0, y, 0.42), 0.03, 0.035, rail(), strip="plank", chamfer=0)
        for k in range(4):
            b.beam((0.02, 0.04, 0.07 + 0.1 * k), (0.02, 0.37, 0.07 + 0.1 * k), 0.045, 0.014, pale(), strip="plank", up=(1, 0, 0), chamfer=0)
        b.beam((0.022, 0.13, 0.03), (0.022, 0.31, 0.41), 0.03, 0.014, rail(), strip="plank", up=(1, 0, 0), chamfer=0, caps=False)
        b.pop()
    # trough: a hollowed stone with water
    b.push(2.1, 0.0, -0.35)
    stone_block(b, (0, 0.075, 0), (0.62, 0.17, 0.36), tone("course", "#8f8880"), chamfer=0.03, sub=0)
    b.quad([(-0.25, 0.164, 0.13), (0.25, 0.164, 0.13), (0.25, 0.164, -0.13), (-0.25, 0.164, -0.13)], "paint", tone("paint", "#2f4f5a"), ulen=0.02, v0=0.4, v1=0.6)
    b.pop()
    sack(b, (1.88, 0.0, -0.61), 0.13, 0.5, "#c2a877", label=1.9)  # taller than the fence: its tied mouth stands clear of the top rail
    if lod < 2:
        sack(b, (2.16, 0.0, -0.67), 0.09, 0.27, "#cdb98c", label=0.12, lying=True)
    with b.own(1033):  # and one out in the open of the yard, tipped against the long side of the trough
        sack(b, (2.26, 0.0, -0.04), 0.105, 0.3, "#d6c493", label=math.pi / 2, tip=(math.pi, 0.5))
    if lod == 0:
        for _ in range(16):
            b.blob((b.rand(1.75, 2.45), 0.012, b.rand(-0.1, 0.4)), 0.012, paint("#e0c070"), (1.0, 0.5, 1.0))
    # weathercock
    b.beam((0.0, ridge - 0.02, 0.0), (0.0, 1.26, 0.0), 0.02, 0.02, 1.0, strip="iron", up=(1, 0, 0), chamfer=0, caps=False)
    gold = tone("paint", "#d9a440")
    b.beam((-0.2, 1.1, 0.0), (0.16, 1.1, 0.0), 0.014, 0.014, gold * 0.8, strip="paint", chamfer=0, caps=False)
    v = b.vmap("paint", 0, 0.5)
    flat = lambda pts, tint: b.both([(x, y, 0.0) for x, y in pts], [(0.3 + 0.01 * k, v) for k in range(len(pts))], tint)
    flat([(-0.27, 1.1), (-0.19, 1.065), (-0.19, 1.135)], gold)                       # arrow head
    flat([(0.14, 1.1), (0.21, 1.065), (0.19, 1.1), (0.21, 1.135)], gold)             # fletching
    cock = [(-0.085, 1.16), (-0.03, 1.15), (0.02, 1.17), (0.075, 1.25), (0.11, 1.31), (0.06, 1.3), (0.03, 1.26), (-0.01, 1.25), (-0.045, 1.3), (-0.04, 1.36), (-0.075, 1.375), (-0.115, 1.33), (-0.14, 1.32), (-0.11, 1.3), (-0.1, 1.24)]
    centre = (-0.02, 1.24)
    for a, c in zip(cock, cock[1:] + cock[:1]):
        flat([centre, a, c], gold)
    flat([(-0.075, 1.375), (-0.06, 1.41), (-0.09, 1.4), (-0.105, 1.36)], tone("paint", "#b8382c"))  # comb
    if lod < 2:
        b.lathe(0.0, 0.0, [(0.0, 1.13), (0.022, 1.15), (0.0, 1.17)], "paint", gold * 0.9, segs=5)


# ------------------------------------------------------------------------------------------------ the windmill
# frame: the page's mill group (the door faces +z), y = 0 on the ground; the sails are a mesh of their own on the hub
MILL_BANDS = ["1+", "2+", "3+"]
SAIL_BANDS = ["1+"]
HUB = (0.0, 2.62, 0.86)
TOWER_H = 2.5
FLAGS = ["#c46a4a", "#d9b25a", "#5d8a3c", "#7a5ea8"]


def tower_r(y):
    return 0.63 - 0.19 * max(0.0, min(1.0, y / TOWER_H))


def build_mill(b):
    lod = b.lod
    dark_wood = lambda: tone("timber", b.rng.choice(["#4d3221", "#563925", "#432c1d"])) * b.jit(0.06)
    b.at("1+")
    # ---- the tower: a dressed footing, then small rubble laid in bands (drawn finer than the house wall's, so the stones
    # stay small on so slim a tower), a dressed band under the cap; warm grey, green and damp at the foot
    around = 20 if lod == 0 else 12 if lod == 1 else 8
    greys = ["#8f8880", "#857a6e", "#9b8f80", "#8a8074"]
    warm = np.array([1.05, 1.0, 0.93])
    b.ring(0.0, 0.0, 0.71, 0.67, -0.12, 0.07, "course", 0, tone("course", "#7d766e") * 0.92, segs=around, tint_low=tone("course", "#7d766e") * DAMP_TINT * 0.8)
    fine = 0.62
    bands = 8
    foot_y, top_y = 0.06, TOWER_H - 0.2
    b.push(s=fine)
    for k in range(bands):
        y0, y1 = foot_y + (top_y - foot_y) * k / bands, foot_y + (top_y - foot_y) * (k + 1) / bands
        base = tone("rubble", b.rng.choice(greys)) * warm * b.jit(0.04)
        low = base * (1 + (DAMP_TINT - 1) * max(0.0, 1 - k / 2.0) * 0.9) * (0.9 if k else 1.0)
        arcs = 4 if lod == 0 else 2 if lod == 1 else 1
        turn = b.rand(0, 6.28)
        u_off = b.rand()
        for part in range(arcs):
            a0, a1 = turn + 2 * math.pi * part / arcs, turn + 2 * math.pi * (part + 1) / arcs
            shade = b.jit(0.06) if arcs > 1 else 1.0
            b.ring(0.0, 0.0, tower_r(y0) / fine, tower_r(y1) / fine, y0 / fine, y1 / fine, "rubble", 0, base * shade, a0=a0, a1=a1, segs=around // arcs, u_off=u_off,
                   v0=0.0 if k % 2 == 0 else 1.0, v1=1.0 if k % 2 == 0 else 0.0, tint_low=low * shade)
    b.pop()
    b.ring(0.0, 0.0, tower_r(top_y) + 0.012, tower_r(TOWER_H) + 0.012, top_y, TOWER_H, "course", 1, tone("course", "#9b8f80") * warm, segs=around)
    if lod == 0:  # stones that stand proud of the wall, so the outline is not a lathe's
        for _ in range(18):
            y, ang = b.rand(0.15, TOWER_H - 0.3), b.rand(0, 6.28)
            if abs(math.sin(ang) - 1) < 0.25 and (y < 1.0 or 1.35 < y < 2.0):
                continue  # not across the door or the window
            r = tower_r(y)
            b.push(math.cos(ang) * (r - 0.03), y, math.sin(ang) * (r - 0.03), ry=-ang + math.pi / 2, s=fine)
            stone_block(b, (0, 0, 0), (b.rand(0.13, 0.2) / fine, b.rand(0.07, 0.1) / fine, 0.085 / fine), tone("rubble", b.rng.choice(greys)) * warm * b.rand(0.98, 1.08), strip="rubble", sub=0, chamfer=0.014 / fine)
            b.pop()
    if lod < 2:
        for ang, r in ((0.3, 0.1), (2.3, 0.13), (3.6, 0.09), (5.2, 0.12)):
            b.blob((math.cos(ang) * 0.69, 0.05, math.sin(ang) * 0.69), r, paint("#5f6c34"), (1.3, 0.5, 1.0))
    # ---- the door: boards in a frame, one stone step up; it leans back with the wall
    lean = -math.atan(0.19 / TOWER_H)
    door_frame = (0.0, 0.0, tower_r(0.0) + 0.014)
    b.push(*door_frame, rx=lean)
    door = tone("plank", "#7a5636")
    b.quad([(-0.17, 0.08, 0), (0.17, 0.08, 0), (0.17, 0.66, 0), (-0.17, 0.66, 0)], "plank", door, 1, ulen=0.34)
    b.poly([(-0.17, 0.66, 0), (0.17, 0.66, 0), (0.1, 0.76, 0), (-0.1, 0.76, 0)], [(0.3, b.vmap("plank", 2, 0.1)), (0.385, b.vmap("plank", 2, 0.1)), (0.37, b.vmap("plank", 2, 0.6)), (0.32, b.vmap("plank", 2, 0.6))], door)
    for x in (-0.2, 0.2):
        b.beam((x, 0.04, 0.012), (x, 0.68, 0.012), 0.07, 0.08, dark_wood(), up=(0, 0, 1), chamfer=0.012, caps=False)
        b.beam((x, 0.66, 0.012), (x * 0.5, 0.79, 0.012), 0.07, 0.08, dark_wood(), up=(0, 0, 1), chamfer=0.012)
    b.beam((-0.12, 0.79, 0.012), (0.12, 0.79, 0.012), 0.07, 0.08, dark_wood(), chamfer=0.012)
    if lod < 2:
        b.box((0.0, 0.3, 0.012), (0.34, 0.035, 0.02), 1.0, strip="iron", chamfer=0)
        b.box((0.0, 0.55, 0.012), (0.34, 0.035, 0.02), 1.0, strip="iron", chamfer=0)
        b.lathe(0.11, 0.03, [(0.0, 0.4), (0.022, 0.42), (0.0, 0.44)], "iron", 1.0, segs=5)
    b.pop()
    stone_block(b, (0.0, 0.03, tower_r(0.0) + 0.1), (0.56, 0.09, 0.3), tone("course", "#9b8f80"), chamfer=0.02)

    # ---- the windows: dark by day at tier 1; from tier 2 the glass in front of them glows with the lamps
    def window(ang, y, w=0.2, h=0.26, glass=True):
        r = tower_r(y) + 0.006
        b.push(math.cos(ang) * r, y, math.sin(ang) * r, ry=-ang + math.pi / 2)
        b.at("1+")
        b.quad([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], "paint", tone("paint", "#241a14"), ulen=0.02, v0=0.4, v1=0.6)
        for x in (-w / 2 - 0.02, w / 2 + 0.02):
            b.beam((x, -h / 2 - 0.03, 0.02), (x, h / 2 + 0.03, 0.02), 0.045, 0.05, dark_wood(), up=(0, 0, 1), chamfer=0.008 if lod == 0 else 0, caps=False)
        b.beam((-w / 2 - 0.05, h / 2 + 0.03, 0.02), (w / 2 + 0.05, h / 2 + 0.03, 0.02), 0.05, 0.055, dark_wood(), chamfer=0.008)
        b.beam((-w / 2 - 0.06, -h / 2 - 0.03, 0.035), (w / 2 + 0.06, -h / 2 - 0.03, 0.035), 0.05, 0.08, dark_wood(), chamfer=0.008)
        if lod < 2:
            b.beam((0, -h / 2, 0.014), (0, h / 2, 0.014), 0.016, 0.02, dark_wood(), up=(0, 0, 1), chamfer=0, caps=False)
            b.beam((-w / 2, 0.02, 0.014), (w / 2, 0.02, 0.014), 0.016, 0.02, dark_wood(), chamfer=0, caps=False)
        if glass:
            b.at("2+")
            b.quad([(-w / 2, -h / 2, 0.006), (w / 2, -h / 2, 0.006), (w / 2, h / 2, 0.006), (-w / 2, h / 2, 0.006)], "glass", 1.0, u0=0.2, ulen=w)
        b.at("3+")
        if lod < 2:  # a window box in bloom for the feast
            b.box((0, -h / 2 - 0.09, 0.07), (w + 0.1, 0.06, 0.08), dark_wood(), chamfer=0.008)
            b.blob((0, -h / 2 - 0.05, 0.07), 0.04, paint(LEAVES[0]) * 0.85, (3.0, 0.7, 0.9))
            for k in range(4 if lod == 0 else 3):
                flower(b, (-w / 2 + (w * k / (3 if lod == 0 else 2)), -h / 2 - 0.01 + b.rand(0, 0.03), 0.08 + b.rand(0, 0.02)), b.rand(0.03, 0.04), paint(b.rng.choice(["#d98aa6", "#e9c23f", "#f0e6d0"])))
        b.pop()
        b.at("1+")

    window(math.pi / 2, 1.62)
    window(math.pi / 2 + 2.1, 1.25, 0.16, 0.22)
    window(math.pi / 2 - 2.0, 1.95, 0.16, 0.22)

    # ---- the cap: a timber curb on brackets and a shingled cone that flares at the eaves; the bird's perch is its tip, at 3.38
    b.at("1+")
    b.ring(0.0, 0.0, tower_r(TOWER_H) + 0.02, tower_r(TOWER_H) + 0.09, TOWER_H - 0.03, TOWER_H + 0.03, "timber", 0, dark_wood(), segs=around)
    b.ring(0.0, 0.0, tower_r(TOWER_H) + 0.09, tower_r(TOWER_H) + 0.09, TOWER_H + 0.03, TOWER_H + 0.11, "timber", 0, dark_wood(), segs=around)
    if lod < 2:
        for k in range(8):
            ang = 2 * math.pi * (k + 0.5) / 8
            ca, sa = math.cos(ang), math.sin(ang)
            r = tower_r(TOWER_H - 0.25)
            b.beam((ca * r, TOWER_H - 0.26, sa * r), (ca * (r + 0.13), TOWER_H - 0.02, sa * (r + 0.13)), 0.05, 0.06, dark_wood(), up=(-sa, 0, ca), chamfer=0.01 if lod == 0 else 0)
    eave_r, eave_y, tip_y = 0.69, TOWER_H + 0.08, 3.3
    rows = 5 if lod < 2 else 3
    profile = []
    for k in range(rows + 1):
        t = k / rows
        profile.append((eave_r * (1 - t ** 1.7) + 0.02 * (1 - t), eave_y + (tip_y - eave_y) * t ** 0.85))  # a full, rounded cap
    for k in range(rows):
        (r0, y0), (r1, y1) = profile[k], profile[k + 1]
        tint = np.array([1.0, 1.0, 1.0]) * b.jit(0.06)
        moss = 1 + (MOSS_TINT - 1) * (0.7 if k == 0 else 0.25 if k == 1 else 0.0)
        b.ring(0.0, 0.0, r0 + 0.03, max(r1, 0.03), y0, y1 + 0.012, "shingle", b.rng.randrange(4), tint, segs=around, tint_low=tint * moss)
        if lod < 2:
            b.ring(0.0, 0.0, r0 + 0.03, r0 + 0.03, y0 - 0.02, y0, "shingle", 0, tint * 0.5, segs=around, v0=0.0, v1=0.08)
    b.disc(0.0, eave_y - 0.02, 0.0, eave_r + 0.06, "plank", tone("plank", "#3e2a1b", 1.1), segs=around, up=False, sub=1)
    b.lathe(0.0, 0.0, [(0.045, tip_y - 0.03), (0.03, tip_y + 0.02), (0.05, tip_y + 0.045), (0.0, 3.38)], "iron", 1.0, segs=6 if lod < 2 else 4)
    # the wind shaft comes out of a little dormer in the cap
    hx_, hy_, hz_ = HUB
    b.box((0.0, hy_, 0.5), (0.34, 0.3, 0.4), dark_wood(), chamfer=0.016)
    b.push(0.0, 0.0, 0.52, ry=-math.pi / 2)
    gable_roof(b, -0.24, 0.22, hy_ + 0.32, 0.25, 0.17, 3, moss_seed=31, thick=0.014, soffit=False, scale=0.5)
    b.pop()
    tube(b, [(0.0, hy_, 0.66), (0.0, hy_, hz_ - 0.03)], 0.06, "timber", tone("timber", "#3a2a1c"), segs=8 if lod == 0 else 6, caps=False)
    # the tail pole, by which the cap is turned to the wind
    tube(b, [(0.0, TOWER_H + 0.1, -0.5), (0.1, 1.5, -1.0), (0.22, 0.08, -1.42)], [0.04, 0.036, 0.03], "timber", dark_wood(), segs=6 if lod == 0 else 4)
    if lod < 2:
        for sd in (-1, 1):
            b.beam((sd * 0.3, TOWER_H + 0.06, -0.38), (0.06, 1.75, -0.92), 0.035, 0.035, dark_wood(), chamfer=0, caps=False)
        tube(b, [(0.22, -0.05, -1.42), (0.22, 0.2, -1.42)], 0.04, "timber", dark_wood(), segs=5)

    # ---- tier 2: milling: sacks of flour by the door and a handcart
    b.at("2+")
    for k, (x, z) in enumerate(((-0.46, 0.84), (0.42, 0.9), (-0.3, 1.1))):
        sack(b, (x, 0.0, z), 0.11, 0.27, "#ddd0ae", label=math.pi / 2 + 0.3 * (k - 1))
    if lod < 2:
        b.push(-0.4, 0.0, 0.98, rz=1.35, ry=0.5)
        sack(b, (0.11, -0.02, 0.0), 0.1, 0.25, "#d4c6a2")
        b.pop()
    b.push(0.44, 0.0, 1.4, ry=0.3)
    bed = tone("plank", "#8d6743")
    b.box((0.0, 0.25, 0.0), (0.62, 0.045, 0.42), bed, strip="plank", chamfer=0.008)
    for z in (-0.21, 0.21):
        b.box((0.0, 0.32, z), (0.62, 0.1, 0.025), bed * 0.92, strip="plank", chamfer=0.005)
    b.box((-0.31, 0.32, 0.0), (0.025, 0.1, 0.42), bed * 0.92, strip="plank", chamfer=0.005)
    for z in (-0.26, 0.26):
        wheel_segs = 10 if lod == 0 else 7 if lod == 1 else 5
        b.push(-0.05, 0.14, z, rx=math.pi / 2)
        b.lathe(0.0, 0.0, [(0.14, -0.02), (0.14, 0.02)], "iron", 1.0, segs=wheel_segs)
        b.disc(0.0, 0.02, 0.0, 0.14, "plank", tone("plank", "#6b4a30"), segs=wheel_segs)
        b.disc(0.0, -0.02, 0.0, 0.14, "plank", tone("plank", "#6b4a30"), segs=wheel_segs, up=False)
        b.pop()
    for z in (-0.17, 0.17):
        b.beam((0.3, 0.25, z), (0.74, 0.37, z), 0.03, 0.03, dark_wood(), chamfer=0)
    b.beam((0.26, 0.23, 0.0), (0.3, 0.0, 0.0), 0.035, 0.035, dark_wood(), chamfer=0, caps=False)
    sack(b, (-0.08, 0.27, 0.02), 0.1, 0.24, "#ddd0ae", label=1.2)
    b.pop()

    # ---- tier 3: the feast: a garland round the tower and a line of flags down to a pole on the green
    b.at("3+")
    if lod < 2:
        count = 22 if lod == 0 else 12
        for k in range(count):
            ang = 2 * math.pi * k / count
            y = 1.02 + 0.07 * math.sin(ang * 4)
            r = tower_r(y) + 0.03
            p = (math.cos(ang) * r, y, math.sin(ang) * r)
            leaf(b, p, ang + b.rand(-1.2, 1.2), b.rand(0.09, 0.13), paint(b.rng.choice(LEAVES)), droop=0.7)
            if k % 2 == 0:
                flower(b, (p[0] * 1.03, p[1] + 0.02, p[2] * 1.03), b.rand(0.035, 0.05), paint(b.rng.choice(["#d98aa6", "#e9c23f", "#f0e6d0", "#c46ab0"])))
    else:
        b.ring(0.0, 0.0, tower_r(1.0) + 0.03, tower_r(1.08) + 0.03, 1.0, 1.08, "paint", 0, paint("#5d8a3c"), segs=around)
    top, pole = np.array([0.5, TOWER_H + 0.07, 0.5]), np.array([1.25, 1.3, 1.25])
    tube(b, [(1.25, -0.1, 1.25), (1.25, 0.7, 1.25), (1.25, 1.36, 1.25)], [0.034, 0.03, 0.022], "timber", dark_wood(), segs=6 if lod == 0 else 4)
    if lod < 2:
        b.lathe(1.25, 1.25, [(0.0, 1.36), (0.035, 1.39), (0.0, 1.43)], "paint", tone("paint", "#d9a440"), segs=6)
    line = rope(b, tuple(top), tuple(pole), sag=0.22, radius=0.008, tint=tone("paint", "#4a3a2a"), segs=10 if lod == 0 else 5 if lod == 1 else 2)
    flags = 9 if lod == 0 else 5 if lod == 1 else 3
    along = (pole - top) / np.linalg.norm(pole - top)
    v = b.vmap("paint", 0, 0.5)
    for k in range(flags):
        t = (k + 0.5) / flags
        i = min(len(line) - 2, int(t * (len(line) - 1)))
        f = t * (len(line) - 1) - i
        p = line[i] + (line[i + 1] - line[i]) * f
        w = 0.07 if lod < 2 else 0.11
        colour = tone("paint", FLAGS[k % 4]) * b.jit(0.06)
        b.both([tuple(p - along * w), tuple(p + along * w), (p[0] + b.rand(-0.02, 0.02), p[1] - 0.17, p[2] + b.rand(-0.02, 0.02))], [(0.3, v), (0.31, v), (0.305, v)], colour)
    # a wreath on the door
    if lod < 2:
        b.push(*door_frame, rx=lean)
        for k in range(8):
            ang = 2 * math.pi * k / 8
            leaf(b, (math.cos(ang) * 0.07, 0.52 + math.sin(ang) * 0.07, 0.03), ang + 1.6, 0.07, paint(b.rng.choice(LEAVES)), droop=0.2)
        flower(b, (0.0, 0.45, 0.05), 0.03, paint("#b8382c"))
        b.pop()


def build_sails(b):
    """Four common sails on the hub (the hub turns about z): a stock, a ladder of bars and cream cloth, patched."""
    lod = b.lod
    b.at("1+")
    wood = lambda: tone("timber", b.rng.choice(["#4d3221", "#563925"])) * b.jit(0.06)
    tube(b, [(0, 0, -0.07), (0, 0, 0.07)], 0.1, "timber", tone("timber", "#3a2a1c"), segs=8 if lod == 0 else 6)
    for k in range(4):
        b.push(0, 0, 0, rz=math.pi / 2 * k)
        length = 1.9
        b.beam((0, 0.0, 0.0), (0, length, 0.0), 0.09, 0.07, wood(), up=(0, 0, 1), chamfer=0.014 if lod == 0 else 0)
        if True:  # the far level keeps the frame too: without it a sail is a bare white paddle
            b.beam((0.37, 0.36, 0.0), (0.37, length - 0.03, 0.0), 0.05, 0.045, wood(), up=(0, 0, 1), chamfer=0, caps=False)
            if lod < 2:
                b.beam((-0.1, 0.36, 0.0), (-0.1, length - 0.03, 0.0), 0.04, 0.04, wood(), up=(0, 0, 1), chamfer=0, caps=False)
            bars = 7 if lod == 0 else 4 if lod == 1 else 3
            for r in range(bars):
                y = 0.36 + (length - 0.39) * r / (bars - 1)
                b.beam((-0.11, y, 0.016), (0.39, y, 0.016), 0.042, 0.036, wood(), chamfer=0, caps=False)
        # the cloth: set full on two sails, reefed to a roll at the tip on the others, so no two read the same
        cloth = tone("canvas", "#e4d8bf") * b.jit(0.04)
        y0, y1 = 0.4, length - 0.07
        if k % 2 == 1:
            y0 = 0.4 + 0.42
        rows = 5 if lod == 0 else 3 if lod == 1 else 1
        b.ao = 0.25  # the bars stand right in front of the cloth: with the full occlusion it would turn grey
        for r in range(rows):
            ya, yb = y0 + (y1 - y0) * r / rows, y0 + (y1 - y0) * (r + 1) / rows
            belly = lambda y: -0.022 - 0.03 * math.sin((y - y0) / (y1 - y0) * math.pi)
            pts = [(0.035, ya, belly(ya)), (0.345, ya, belly(ya) * 0.7), (0.345, yb, belly(yb) * 0.7), (0.035, yb, belly(yb))]
            uvs = [(0.1, b.vmap("canvas", 0, 0.05)), (0.1 + 0.31 / UNITS, b.vmap("canvas", 0, 0.05)), (0.1 + 0.31 / UNITS, b.vmap("canvas", 0, 0.95)), (0.1, b.vmap("canvas", 0, 0.95))]
            b.both(pts, uvs, cloth * (1.0 if r % 2 == 0 else 0.94), back=0.8)
        b.ao = 1.0
        if k % 2 == 1 and lod < 2:
            tube(b, [(0.03, y0 - 0.03, -0.02), (0.35, y0 - 0.03, -0.02)], 0.035, "canvas", cloth * 0.9, segs=6 if lod == 0 else 4)
        if lod < 2:
            patch = tone("canvas", "#c46a4a" if k == 0 else "#d9b25a" if k == 2 else "#b6a585")
            y = y0 + (y1 - y0) * (0.35 + 0.2 * (k % 3))
            pts = [(0.12, y, -0.045), (0.25, y + 0.01, -0.043), (0.24, y + 0.16, -0.045), (0.11, y + 0.15, -0.047)]
            b.both([(p[0], p[1], p[2] + 0.02 + 0.012) for p in pts], [(0.5, b.vmap("canvas", 0, 0.2)), (0.53, b.vmap("canvas", 0, 0.2)), (0.53, b.vmap("canvas", 0, 0.8)), (0.5, b.vmap("canvas", 0, 0.8))], patch)
        b.pop()


# ------------------------------------------------------------------------------------------------ the camp (house tier 0)
# pieces, each with y = 0 on its own ground: 0 the tent (ridge along x, the way in at -x, towards the fire),
# 1 the fire ring (the tripod, the cauldron and the embers stay the page's), 2 the log seat, 3 the crate
CAMP_BANDS = ["0-1"]
CAMP_PIECES = ["campTent", "campFire", "campSeat", "campCrate"]
CANVAS = "#c9b48a"
CANVAS_GAIN = np.array([0.93, 0.83, 0.79])  # set from the page: what brings the sunlit slope to CANVAS on screen at noon
FIRE_FROM_SEAT = (0.975, -0.222)  # the unit vector from the seat to the fire on the page (x, z)


def build_camp(b):
    lod = b.lod
    dark_wood = lambda: tone("timber", b.rng.choice(["#4d3221", "#563925", "#432c1d"])) * b.jit(0.06)
    b.at("0-1", 0)
    half, base, ridge = 0.71, 0.56, 1.04
    cols, rows = (18, 7) if lod == 0 else (12, 4) if lod == 1 else (6, 2)
    cloth = tone("canvas", CANVAS) * CANVAS_GAIN
    pegs = (-1.0, -1 / 3, 1 / 3, 1.0)
    out_y, out_z = base / math.hypot(base, ridge), ridge / math.hypot(base, ridge)  # the way out of a slope, before it sags

    def taut(u):
        """1 on the lines along which a peg pulls the cloth tight down the slope, 0 in the slack between them."""
        return max(math.exp(-((u - peg) / 0.1) ** 2) for peg in pegs)

    def drape(u, t, sd):
        """How far the cloth stands proud of its slope (+) or hangs into the tent (-): a taut crease from every peg up to
        the ridge, a swag hanging between each pair of pegs, and across the swags long diagonal folds of slack, deepest half
        way down and different on the two slopes."""
        pull = taut(u)
        loose = 0.5 - 0.5 * math.cos(u * math.pi * 3)
        hang = math.sin(math.pi * min(1.0, t * 1.1)) ** 0.7
        slack = 0.62 * math.sin(u * 6.4 + t * 3.1 * sd + 0.9 * sd) + 0.38 * math.sin(u * 10.3 - t * 4.6 + 2.1 * sd)
        return 0.055 * pull * t ** 0.9 - 0.05 * loose * t ** 1.4 + 0.03 * slack * hang * (1 - 0.7 * pull)

    def surface(u, t, sd):
        """u in -1..1 along the ridge, t from the ridge (0) to the hem (1): the cloth sags between the frames, bellies in,
        and is scalloped along the hem where the pegs hold it down."""
        ridge_y = ridge - 0.085 * (1 - u * u)
        loose = 0.5 - 0.5 * math.cos(u * math.pi * 3)          # 0 at the four pegs, 1 between them
        hem_y = 0.02 + 0.06 * loose
        belly = 0.058 * math.sin(math.pi * t) * (1 - 0.45 * u * u)
        off = drape(u, t, sd) - belly
        y = ridge_y + (hem_y - ridge_y) * t + off * out_y
        z = sd * (base * t + off * out_z - 0.028 * loose * t * t)
        return np.array([u * half, y, z])

    def normal(u, t, sd):
        e = 0.012
        du = surface(min(1, u + e), t, sd) - surface(max(-1, u - e), t, sd)
        dt = surface(u, min(1, t + e), sd) - surface(u, max(0, t - e), sd)
        n = np.cross(dt, du) * sd
        return n / np.linalg.norm(n)

    def weather(u, t, sd):
        """The colour of the cloth at a point: paler along the taut lines and the ridge where sun and rain have bleached
        it, deeper in the folds, grubby along the hem."""
        fold = drape(u, t, sd)
        e = 0.03
        lee = (drape(min(1.0, u + e), t, sd) - drape(max(-1.0, u - e), t, sd)) / (2 * e * half)   # the slope of the fold along the ridge
        # painted as if the light came along the ridge: one flank of every fold bright, the other in its shade, the hollows deeper still.
        # On the page the sun stands square to a slope at noon and its own shading of these folds is too even to read.
        k = 1.0 - 0.46 * lee * sd + 3.0 * min(0.0, fold) + 1.2 * max(0.0, fold) - 0.14 * t ** 2.5 + 0.05 * (1 - t) ** 2
        warm = np.array([1.0, 1.0 - 0.03 * t * t, 1.0 - 0.1 * t * t])   # the hem goes ochre with mud
        return cloth * max(0.58, min(1.22, k)) * warm

    # two patches, each a few squares of the same grid lifted off the cloth, so that they lie on its folds at every level;
    # the larger is on the side the island is usually seen from. (side, column, row) -> dye
    patches = {}
    if lod < 2:
        for sd, (i0, i1, j0, j1), colour in ((1, (10, 12, 2, 4) if lod == 0 else (7, 8, 1, 2), "#a8834f"), (-1, (4, 6, 2, 3) if lod == 0 else (2, 3, 1, 2), "#8f7f9a")):
            for i in range(i0, i1):
                for j in range(j0, j1):
                    patches[(sd, i, j)] = (tone("canvas", colour) * CANVAS_GAIN, (i - i0) / (i1 - i0), (i + 1 - i0) / (i1 - i0), (j - j0) / (j1 - j0), (j + 1 - j0) / (j1 - j0))
    for sd in (1, -1):
        for i in range(cols):
            ua, ub = -1 + 2 * i / cols, -1 + 2 * (i + 1) / cols
            for j in range(rows):
                ta, tb = j / rows, (j + 1) / rows
                corners = [(ua, tb), (ub, tb), (ub, ta), (ua, ta)] if sd > 0 else [(ub, tb), (ua, tb), (ua, ta), (ub, ta)]
                pts = [surface(u, t, sd) for u, t in corners]
                normals = [normal(u, t, sd) for u, t in corners]
                if (sd, i, j) in patches:
                    dye, fa, fb, ga, gb = patches[(sd, i, j)]
                    b.ao = 0.15
                    b.poly([p + n * 0.008 for p, n in zip(pts, normals)],
                           [(0.7 + 0.04 * (fa if u == ua else fb), b.vmap("canvas", 0, 0.1 + 0.8 * (ga if t == ta else gb))) for u, t in corners],
                           np.array([dye * weather(u, t, sd) / cloth for u, t in corners]), normals)
                    b.ao = 1.0
                va, vb = (0.3, 0.7) if j % 2 == 0 else (0.7, 0.3)
                uvs = [(0.5 + u * half / UNITS, b.vmap("canvas", 0, vb if t == tb else va)) for u, t in corners]
                tints = np.array([weather(u, t, sd) for u, t in corners])
                b.ao = 0.15  # the folds are shaded by weather(); sixteen rays over a hollow sheet only speckle it
                b.poly(pts, uvs, tints, normals)
                b.ao = 1.0
                b.poly(pts[::-1], uvs[::-1], tints[::-1] * 0.62, [-n for n in normals[::-1]])
    v_mid = b.vmap("canvas", 0, 0.5)
    # the back is closed; the front flaps are rolled and tied back
    back = [(half, 0.02, -base + 0.01), (half, 0.02, base - 0.01), (half + 0.03, ridge * 0.5, 0.0), (half, ridge - 0.01, 0.0)]
    b.poly([back[1], back[0], back[2]], [(0.2, v_mid), (0.48, v_mid), (0.34, b.vmap("canvas", 0, 0.9))], cloth * 0.9)
    b.poly([back[0], back[3], back[2]], [(0.2, v_mid), (0.34, b.vmap("canvas", 0, 0.1)), (0.34, b.vmap("canvas", 0, 0.9))], cloth * 0.86)
    b.poly([back[3], back[1], back[2]], [(0.34, b.vmap("canvas", 0, 0.1)), (0.48, v_mid), (0.34, b.vmap("canvas", 0, 0.9))], cloth * 0.94)
    b.poly([back[0], back[1], back[3]], [(0.2, v_mid), (0.48, v_mid), (0.34, b.vmap("canvas", 0, 0.1))], cloth * 0.55)
    for sd in (1, -1):
        edge = [(-half, 0.02, sd * (base - 0.01)), (-half, 0.02, sd * 0.4), (-half, ridge - 0.22, sd * 0.07), (-half, ridge - 0.01, 0.0)]
        flap = edge if sd < 0 else edge[::-1]
        uvs = [(0.2 + p[2] / UNITS + 0.2, b.vmap("canvas", 0, min(0.98, 0.02 + p[1]))) for p in flap]
        b.both(flap, uvs, cloth * 0.92, back=0.66)
        if lod < 2:
            tube(b, [(-half - 0.02, 0.1, sd * 0.4), (-half - 0.03, 0.48, sd * 0.24), (-half - 0.02, ridge - 0.24, sd * 0.075)], [0.03, 0.04, 0.028], "canvas", cloth * 0.84, segs=6 if lod == 0 else 4)
            for y, z in ((0.3, 0.32), (0.66, 0.165)):
                b.lathe(-half - 0.027, sd * z, [(0.043, y - 0.012), (0.043, y + 0.012)], "paint", tone("paint", "#6b4a30"), segs=5)
    # two crossed poles at each end carry the ridge; the lashing sits where they cross
    for x in (-half - 0.02, half + 0.03):
        for sd in (1, -1):
            tube(b, [(x, -0.04, sd * (base + 0.05)), (x, ridge + 0.17, -sd * 0.095)], [0.028, 0.02], "timber", dark_wood(), segs=6 if lod == 0 else 4 if lod == 1 else 3)
        if lod < 2:
            b.push(x, ridge + 0.0, 0.0, rz=math.pi / 2)
            b.lathe(0.0, 0.0, [(0.045, -0.035), (0.05, 0.0), (0.045, 0.035)], "paint", tone("paint", "#b8a070"), segs=6)
            b.pop()
    # guy ropes to stakes clear of the way in, and pegs along the hems
    for stake, top in (((-0.96, 0.0, 0.74), (-half - 0.02, ridge + 0.02, 0.0)), ((-0.96, 0.0, -0.74), (-half - 0.02, ridge + 0.02, 0.0)),
                       ((1.0, 0.0, -0.72), (half + 0.03, ridge + 0.02, 0.0)), ((1.06, 0.0, 0.5), (half + 0.03, ridge + 0.02, 0.0))):
        rope(b, top, (stake[0], 0.07, stake[2]), sag=0.03, radius=0.007, segs=3 if lod == 0 else 1)
        lean = np.array([stake[0], 0.0, stake[2]]) - np.array([top[0], 0.0, top[2]])
        lean = lean / np.linalg.norm(lean) * 0.05
        b.beam((stake[0] - lean[0], -0.06, stake[2] - lean[2]), (stake[0] + lean[0], 0.13, stake[2] + lean[2]), 0.03, 0.03, dark_wood(), chamfer=0, caps=lod < 2)
    if lod < 2:
        for sd in (1, -1):
            for u in (-1.0, -1 / 3, 1 / 3, 1.0):
                foot = surface(u, 1.0, sd)
                b.beam((foot[0], -0.04, foot[2] + sd * 0.01), (foot[0], 0.07, foot[2] + sd * 0.045), 0.022, 0.022, dark_wood(), chamfer=0, caps=False)
    # the bed inside: a straw mat, a blanket and a pillow
    b.box((0.02, 0.035, 0.0), (0.96, 0.06, 0.44), tone("canvas", "#b6a585"), strip="canvas", chamfer=0.015)
    b.box((-0.12, 0.075, 0.0), (0.56, 0.035, 0.42), tone("paint", "#7a5ea8") * 0.9, strip="paint", chamfer=0.012)
    b.blob((0.36, 0.1, 0.0), 0.09, paint("#e4d8bf"), (0.9, 0.45, 1.5))
    # a lamp on a crook beside the way in
    crook = [(-0.9, -0.05, 0.86), (-0.9, 0.5, 0.86), (-0.89, 0.72, 0.85), (-0.84, 0.8, 0.82), (-0.78, 0.76, 0.79)]
    tube(b, crook if lod < 2 else [crook[0], crook[2], crook[4]], 0.014, "iron", 1.0, segs=5 if lod == 0 else 4 if lod == 1 else 3)
    lantern(b, (-0.78, 0.56, 0.79), 0.042, hang=(-0.78, 0.76, 0.79))

    # ---- the fire ring
    b.at("0-1", 1)
    around = 9
    for k in range(around):
        ang = 2 * math.pi * k / around + b.rand(-0.12, 0.12)
        r = b.rand(0.095, 0.125)
        pebble(b, (math.cos(ang) * 0.35, r * 0.42, math.sin(ang) * 0.35), r, b.rng.choice(["#8f8880", "#7d766e", "#9b8f80"]), (1.0, b.rand(0.6, 0.78), b.rand(0.78, 0.95)))
    b.disc(0.0, 0.012, 0.0, 0.3, "paint", tone("paint", "#3a332e"), segs=9 if lod < 2 else 6)
    for k in range(3):
        ang = 2.094 * k + 0.4
        ca, sa = math.cos(ang), math.sin(ang)
        tube(b, [(ca * 0.25, 0.035, sa * 0.25), (-ca * 0.05, 0.19, -sa * 0.05)], [0.045, 0.036], "timber", tone("timber", "#2b221c"), segs=6 if lod == 0 else 4, cap_tint=tone("timber", "#5a3a2a"))
    if lod == 0:
        for k in range(5):
            ang = b.rand(0, 6.28)
            pebble(b, (math.cos(ang) * b.rand(0.08, 0.24), 0.02, math.sin(ang) * b.rand(0.08, 0.24)), b.rand(0.02, 0.035), "#241d19")

    # ---- the seat: a hewn log set across the line to the fire, so that she sits on it and not in it
    b.at("0-1", 2)
    fx, fz = FIRE_FROM_SEAT
    b.push(0.0, 0.0, 0.0, ry=math.atan2(fz, fx) * -1 + math.pi / 2)
    start = b.mark()
    count = 6 if lod == 0 else 4 if lod == 1 else 2
    bark = tone("timber", "#6f4c30")
    tube(b, [(x, 0.118 + 0.006 * math.sin(k * 2.1), 0.0) for k, x in enumerate(spread(-0.46, 0.46, count))], [0.14 + 0.008 * math.sin(k * 1.7) for k in range(count + 1)], "timber", bark,
         segs=10 if lod == 0 else 8 if lod == 1 else 6, moss=0.3, cap_tint=tone("timber", "#b08a5a"))
    b.warp(start, lambda p: (p[0], p[1] if p[1] < 0.228 else 0.228 + (p[1] - 0.228) * 0.12, p[2]))
    b.quad([(-0.44, 0.236, 0.085), (0.44, 0.236, 0.085), (0.44, 0.236, -0.085), (-0.44, 0.236, -0.085)], "plank", tone("plank", "#b08a5a"), 1, ulen=0.88)
    for x in (-0.3, 0.3):
        tube(b, [(x, 0.03, -0.2), (x, 0.03, 0.2)], 0.05, "timber", bark * 0.9, segs=6 if lod == 0 else 4, cap_tint=tone("timber", "#b08a5a"))
    if lod < 2:
        tube(b, [(0.2, 0.2, -0.1), (0.24, 0.27, -0.19)], [0.035, 0.024], "timber", bark, segs=5, cap_tint=tone("timber", "#b08a5a"))
        b.blob((-0.3, 0.2, -0.1), 0.06, paint("#5f6c34"), (1.2, 0.35, 0.8))
    b.pop()

    # ---- the crate with her potions, and a sack beside it
    b.at("0-1", 3)
    crate = lambda: tone("plank", b.rng.choice(["#8a6440", "#94663f", "#7a5636"])) * b.jit(0.05)
    for y in (0.06, 0.17, 0.28):
        b.box((0.0, y, 0.0), (0.5, 0.1, 0.4), crate(), strip="plank", chamfer=0.008)
    if lod < 2:
        for x in (-0.235, 0.235):
            for z in (-0.185, 0.185):
                b.beam((x, 0.0, z), (x, 0.34, z), 0.055, 0.055, dark_wood(), up=(1, 0, 0), chamfer=0.008, caps=False)
    b.push(0.0, 0.345, 0.0, ry=0.07)
    b.box((0.0, 0.0, 0.0), (0.56, 0.026, 0.45), tone("plank", "#a0704c"), strip="plank", chamfer=0.008)
    b.pop()
    segs = 8 if lod == 0 else 6 if lod == 1 else 4
    for colour, dx in (("#7a3dff", -0.13), ("#1fc8b0", 0.0), ("#ffb15a", 0.13)):
        glass = tone("paint", colour)
        b.lathe(dx, 0.02, [(0.036, 0.36), (0.045, 0.385), (0.04, 0.46), (0.02, 0.5), (0.018, 0.545)], "paint", glass, segs=segs)
        b.disc(dx, 0.36, 0.02, 0.036, "paint", glass * 0.7, segs=segs, up=False)
        b.lathe(dx, 0.02, [(0.02, 0.545), (0.02, 0.565), (0.0, 0.57)], "paint", tone("paint", "#b08a5a"), segs=segs)
    sack(b, (0.02, 0.0, 0.3), 0.085, 0.2, "#c9b48a")
    if lod < 2:
        b.lathe(-0.2, 0.3, [(0.05, 0.0), (0.065, 0.11), (0.067, 0.115)], "paint", tone("paint", "#7d766e"), segs=8 if lod == 0 else 5)


# ------------------------------------------------------------------------------------------------ the ward pillars
# pillar: y = 0 on the ground. crystal, rune ring and cap: about their own centres, which the page floats at 1.95, 1.78 and 2.25.
PILLAR_BANDS = ["1+"]
# three inscriptions, one to each carved face, read from the top drum down. Strokes of a sign: ((x, y), (x, y)) in a box 0.09 by 0.16.
# No sign is a closed triangle: cut to a few quads, far away, that would read as a road sign and not as writing.
GLYPHS = {
    "elk": [((0.0, -0.08), (0.0, 0.08)), ((0.0, 0.005), (-0.045, 0.07)), ((0.0, 0.005), (0.045, 0.07))],                                   # ward
    "hail": [((-0.04, -0.08), (-0.04, 0.08)), ((0.04, -0.08), (0.04, 0.08)), ((-0.04, 0.035), (0.04, -0.035))],
    "spear": [((0.0, -0.08), (0.0, 0.08)), ((0.0, 0.08), (-0.045, 0.03)), ((0.0, 0.08), (0.045, 0.03))],
    "herd": [((-0.03, -0.08), (-0.03, 0.08)), ((-0.03, -0.01), (0.04, 0.035)), ((-0.03, 0.035), (0.04, 0.08))],                            # hearth
    "yew": [((0.0, -0.08), (0.0, 0.08)), ((0.0, 0.08), (0.042, 0.035)), ((0.0, -0.08), (-0.042, -0.035))],
    "home": [((0.0, 0.08), (0.04, 0.02)), ((0.04, 0.02), (-0.04, -0.08)), ((0.0, 0.08), (-0.04, 0.02)), ((-0.04, 0.02), (0.04, -0.08))],
    "folk": [((-0.04, -0.08), (-0.04, 0.08)), ((0.04, -0.08), (0.04, 0.08)), ((-0.04, 0.08), (0.04, 0.0)), ((0.04, 0.08), (-0.04, 0.0))],   # sky
    "need": [((0.0, -0.08), (0.0, 0.08)), ((-0.042, 0.04), (0.042, -0.02))],
    "sun": [((0.032, 0.08), (-0.032, 0.03)), ((-0.032, 0.03), (0.032, -0.03)), ((0.032, -0.03), (-0.032, -0.08))],
}
INSCRIPTIONS = {0: ("elk", "hail", "spear"), 2: ("herd", "home", "yew"), 4: ("folk", "sun", "need")}  # face -> signs, top drum first


def hex_drum(b, r0, r1, y0, y1, turn, tint, sub, shift=(0.0, 0.0), tint_low=None, sides=6, top=False, strip="course"):
    """One drum of a six-sided shaft: flat faces, the stone strip wrapped round."""
    u = b.rand()
    for k in range(sides):
        a0, a1 = turn + 2 * math.pi * k / sides, turn + 2 * math.pi * (k + 1) / sides
        pts = [(shift[0] + math.cos(a1) * r0, y0, shift[1] + math.sin(a1) * r0), (shift[0] + math.cos(a0) * r0, y0, shift[1] + math.sin(a0) * r0),
               (shift[0] + math.cos(a0) * r1, y1, shift[1] + math.sin(a0) * r1), (shift[0] + math.cos(a1) * r1, y1, shift[1] + math.sin(a1) * r1)]
        b.quad(pts, strip, np.asarray(tint, dtype=float) * b.jit(0.05), sub, u0=u + k * r0 / UNITS, tint_low=tint_low)
    if top:
        ring = [(shift[0] + math.cos(turn + 2 * math.pi * k / sides) * r1, y1, shift[1] + math.sin(turn + 2 * math.pi * k / sides) * r1) for k in range(sides)][::-1]
        b.poly(ring, [(0.5 + p[0] / UNITS, b.vmap(strip, sub, 0.5 + p[2] / (2 * r1 + 0.02) * 0.9)) for p in ring], np.asarray(tint, dtype=float) * 1.05)


def build_pillar(b):
    lod = b.lod
    b.at("1+")
    greys = ["#8f8880", "#7d766e", "#857a6e"]
    stone = lambda: tone("course", b.rng.choice(greys)) * b.jit(0.04)
    damp = tone("course", "#7d766e") * DAMP_TINT
    hex_drum(b, 0.42, 0.4, -0.06, 0.09, 0.3, stone() * 0.95, 0, tint_low=damp * 0.9, top=True)
    hex_drum(b, 0.34, 0.33, 0.09, 0.17, 0.55, stone(), 1, tint_low=damp, top=True)
    drums = 5 if lod < 2 else 2
    y_base, y_top = 0.17, 1.44
    faces = []
    for k in range(drums):
        y0, y1 = y_base + (y_top - y_base) * k / drums, y_base + (y_top - y_base) * (k + 1) / drums
        r0, r1 = 0.275 - 0.075 * k / drums, 0.275 - 0.075 * (k + 1) / drums
        turn = 0.2 + (b.rand(-0.07, 0.07) if lod < 2 else 0.0)
        shift = (b.rand(-0.008, 0.008), b.rand(-0.008, 0.008)) if lod < 2 else (0.0, 0.0)
        tint = stone()
        hex_drum(b, r0 + 0.004, r1 + 0.004, y0, y1 - (0.006 if lod < 2 else 0), turn, tint, k % 3, shift, tint_low=tint * (0.8 if k else 1.0) * (DAMP_TINT if k == 0 else 1.0), top=(k == drums - 1))
        faces.append((y0, y1, (r0 + r1) / 2 + 0.004, turn, shift))
    # the runes: a different inscription cut into each of three faces (so a pillar turned by a third of a turn shows another one).
    # The glass strip is the only part the pillar's glow reaches. The near level has three signs to a face, each in a dark cut;
    # the middle level keeps the upper two, the far level the top one: the same signs in the same places, never a stand-in shape.
    def sign(name, face, y_mid, r, turn, shift, cut):
        ang = turn + 2 * math.pi * (face + 0.5) / 6
        apothem = r * math.cos(math.pi / 6) + 0.004
        b.push(shift[0] + math.cos(ang) * apothem, y_mid, shift[1] + math.sin(ang) * apothem, ry=-ang + math.pi / 2, rx=-0.06)
        for (ax, ay), (cx, cy) in GLYPHS[name]:
            along = np.array([cx - ax, cy - ay])
            along = along / np.linalg.norm(along)
            across = np.array([-along[1], along[0]])
            for half, more, lift, strip in (((0.016, 0.011, 0.0, "course"),) if cut else ()) + ((0.009, 0.006, 0.003 if cut else 0.0, "glass"),):
                a, c = np.array([ax, ay]) - along * more, np.array([cx, cy]) + along * more
                side = across * half
                pts = [(a[0] - side[0], a[1] - side[1], lift), (c[0] - side[0], c[1] - side[1], lift), (c[0] + side[0], c[1] + side[1], lift), (a[0] + side[0], a[1] + side[1], lift)]
                if np.cross(np.array(pts[1]) - np.array(pts[0]), np.array(pts[3]) - np.array(pts[0]))[2] < 0:
                    pts = pts[::-1]
                if strip == "glass":
                    b.quad(pts, "glass", 1.0, u0=0.3, ulen=0.02, v0=0.45, v1=0.55)
                else:
                    b.quad(pts, "course", 0.34, 0, u0=0.3, ulen=0.02, v0=0.45, v1=0.55)
        b.pop()

    for face, signs in INSCRIPTIONS.items():
        if lod < 2:
            for k, name in enumerate(signs[:3 if lod == 0 else 2]):
                y0, y1, r, turn, shift = faces[3 - k]
                sign(name, face, (y0 + y1) / 2, r, turn, shift, cut=lod == 0)
        else:  # where the top sign stands on the near level's fourth drum
            y_mid = y_base + (y_top - y_base) * 0.7
            sign(signs[0], face, y_mid, 0.275 - 0.075 * 0.7 + 0.004, 0.2, (0.0, 0.0), cut=False)
    # the cradle: a flared collar and four stone fingers round the place where the crystal hangs
    hex_drum(b, 0.205, 0.26, y_top, y_top + 0.07, 0.2, stone() * 1.04, 0, top=True)
    for k in range(4):
        ang = math.pi / 4 + math.pi / 2 * k
        b.push(math.cos(ang) * 0.2, y_top + 0.07, math.sin(ang) * 0.2, ry=-ang + math.pi / 2, rx=0.28)
        stone_block(b, (0.0, 0.065, 0.0), (0.085, 0.15, 0.07), stone() * 1.06, chamfer=0.016 if lod == 0 else 0.0)
        b.pop()
    if lod < 2:  # moss in the joints and at the foot, ivy up one side
        for ang, y, r in ((0.5, 0.1, 0.1), (2.4, 0.1, 0.08), (4.3, 0.18, 0.07), (1.4, 0.69, 0.05), (3.6, 0.95, 0.045), (5.5, 0.44, 0.05), (0.2, 1.5, 0.05)):
            rr = 0.37 if y < 0.15 else 0.31 if y < 0.2 else 0.275 - 0.075 * (y - 0.17) / 1.27 - 0.01
            b.blob((math.cos(ang) * rr, y, math.sin(ang) * rr), r, paint("#5f6c34"), (1.2, 0.45, 1.2))
        # the ivy climbs a plain face, not across an inscription: a stem pressed to the stone, leaves hanging off it
        ivy = lambda y: 5.95 + 0.2 * math.sin((y - 0.2) * 13.0)
        hug = lambda y, out: (math.cos(ivy(y)) * (0.275 - 0.075 * (y - 0.17) / 1.27 + out), y, math.sin(ivy(y)) * (0.275 - 0.075 * (y - 0.17) / 1.27 + out))
        reach = 10 if lod == 0 else 5
        tube(b, [hug(0.12 + 0.98 * k / reach, 0.0) for k in range(reach + 1)], [0.008 - 0.005 * k / reach for k in range(reach + 1)], "paint", paint("#476a2e") * 0.8, segs=3, caps=False)
        for k in range(11 if lod == 0 else 6):
            y = 0.2 + (0.085 if lod == 0 else 0.16) * k
            ang = ivy(y) + b.rand(-1.1, 1.1)
            soft_leaf(b, hug(y, 0.0), (math.cos(ang), 0.0, math.sin(ang)), b.rand(0.07, 0.105) * (1 - 0.35 * (y - 0.2)), paint(b.rng.choice(LEAVES)) * (1 + 0.25 * (y - 0.2)), droop=b.rand(0.7, 1.1))


def gem(b, centre, radius, up, down, turn=0.0, squash=0.88):
    """A six-sided crystal: flat facets, a short girdle."""
    cx, cy, cz = centre
    v = b.vmap("paint", 0, 0.5)
    ring = lambda y, r: [(cx + math.cos(turn + math.pi / 3 * k) * r, cy + y, cz + math.sin(turn + math.pi / 3 * k) * r * squash) for k in range(6)]
    high, low = ring(up * 0.28, radius), ring(-down * 0.2, radius * 0.9)
    for k in range(6):
        n = (k + 1) % 6
        b.poly([(cx, cy + up, cz), high[n], high[k]], [(0.3, v), (0.31, v), (0.32, v)], 1.0)
        b.poly([high[k], high[n], low[n], low[k]], [(0.3, v), (0.31, v), (0.32, v), (0.31, v)], 0.92)
        b.poly([(cx, cy - down, cz), low[k], low[n]], [(0.3, v), (0.31, v), (0.32, v)], 0.84)


def build_crystal(b):
    b.at("1+")
    gem(b, (0.0, 0.0, 0.0), 0.125, 0.2, 0.22, turn=0.2)
    if b.lod < 2:
        gem(b, (0.19, 0.03, 0.02), 0.035, 0.07, 0.06, turn=0.9)
        gem(b, (-0.17, -0.06, -0.07), 0.028, 0.055, 0.05, turn=0.1)
        gem(b, (-0.03, 0.02, 0.2), 0.024, 0.05, 0.045, turn=0.5)


def build_rune_ring(b):
    """Eight shards of the same crystal hanging in a ring."""
    b.at("1+")
    for k in range(8):
        ang = 2 * math.pi * k / 8
        big = k % 2 == 0
        b.push(math.cos(ang) * 0.33, 0.012 if big else -0.02, math.sin(ang) * 0.33, ry=-ang + math.pi / 2)
        gem(b, (0.0, 0.0, 0.0), 0.042 if big else 0.028, 0.075 if big else 0.045, 0.075 if big else 0.045, turn=0.0, squash=0.45)
        b.pop()


def build_cap(b):
    """A little copper roof on four iron stems, gone green at the eaves: with it the pillar reads as a stone lantern."""
    lod = b.lod
    b.at("1+")
    copper, green, iron = tone("paint", "#b8734a"), tone("paint", "#6fa392"), tone("paint", "#2a2624")
    around = 8 if lod < 2 else 6
    profile = [(0.37, -0.035), (0.31, 0.0), (0.2, 0.075), (0.09, 0.2), (0.03, 0.31)]
    mix = [0.9, 0.55, 0.2, 0.0, 0.0]
    for k in range(len(profile) - 1):
        (r0, y0), (r1, y1) = profile[k], profile[k + 1]
        low = copper + (green - copper) * mix[k]
        high = copper + (green - copper) * mix[k + 1]
        b.ring(0.0, 0.0, r0, r1, y0, y1, "paint", 0, high, segs=around, tint_low=low, a0=0.39, a1=0.39 + 2 * math.pi)
    b.disc(0.0, -0.035, 0.0, 0.37, "paint", copper * 0.45, segs=around, up=False)
    b.lathe(0.0, 0.0, [(0.03, 0.31), (0.018, 0.35), (0.036, 0.385), (0.0, 0.43)], "paint", copper * 1.1, segs=6 if lod < 2 else 4)
    for k in range(4):
        ang = math.pi / 4 + math.pi / 2 * k
        ca, sa = math.cos(ang), math.sin(ang)
        stem = [(ca * 0.235, -0.66, sa * 0.235), (ca * 0.3, -0.42, sa * 0.3), (ca * 0.31, -0.2, sa * 0.31), (ca * 0.27, -0.03, sa * 0.27)]
        tube(b, stem if lod < 2 else [stem[0], stem[2], stem[3]], 0.016, "paint", iron, segs=5 if lod == 0 else 4 if lod == 1 else 3, caps=False)
        if lod == 0:
            b.blob((ca * 0.37, -0.06, sa * 0.37), 0.018, copper)


# ------------------------------------------------------------------------------------------------ the list of structures
# name -> (builder, bands, piece names or None, the page object it hangs on, seed, ground height for the occlusion or None)
STRUCTURES = {
    "bridge": (build_bridge, BRIDGE_BANDS, ["bridge"], "island", 101, None),
    "dock": (build_dock, DOCK_BANDS, DOCK_PIECES, "island", 102, {1: 0.0, 2: 0.0, 3: 0.0}),
    "coop": (build_coop, COOP_BANDS, None, "coop", 103, 0.0),
    "mill": (build_mill, MILL_BANDS, None, "mill", 104, 0.0),
    "sails": (build_sails, SAIL_BANDS, None, "millHub", 105, None),
    "camp": (build_camp, CAMP_BANDS, CAMP_PIECES, "island", 106, 0.0),
    "pillar": (build_pillar, PILLAR_BANDS, None, "pillar", 107, 0.0),
    "crystal": (build_crystal, PILLAR_BANDS, None, "crystal", 108, None),
    "rune": (build_rune_ring, PILLAR_BANDS, None, "rune", 109, None),
    "cap": (build_cap, PILLAR_BANDS, None, "cap", 110, None),
}


def span(band):
    lo = int(band[0])
    return lo, (99 if band.endswith("+") else int(band.split("-")[1]))


def finish(b, ground=None, occlusion=True):
    """Bake the occlusion into the vertex colour. A vertex is shaded by its own piece only, and only by parts that are
    there at the first tier it shows at, so a later addition never darkens what stood before it."""
    for store in b.parts.values():
        count = len(store["p"])
        store["P"] = np.array(store["p"], dtype=np.float64).reshape(-1, 3)
        store["N"] = np.array(store["n"], dtype=np.float64).reshape(-1, 3)
        store["C"] = np.array(store["c"], dtype=np.float64).reshape(-1, 3)
        store["UV"] = np.array(store["uv"], dtype=np.float64).reshape(-1, 2)
        store["K"] = np.array(store["piece"], dtype=np.int64).reshape(-1)
        store["T"] = np.array(store["tri"], dtype=np.int64).reshape(-1, 3)
        lengths = np.linalg.norm(store["N"], axis=1)
        store["N"] = store["N"] / np.maximum(lengths, 1e-9)[:, None]
        assert len(store["K"]) == count
    if not occlusion:
        return
    rng = np.random.default_rng(5)
    rays = []
    while len(rays) < 16:
        v = rng.normal(size=3)
        v /= np.linalg.norm(v)
        if v[2] > 0.15:
            rays.append(v)
    rays = np.array(rays)
    weight_total = rays[:, 2].sum()
    reach = 0.6
    trees = {}

    def tree(piece, tier):
        key = (piece, tier)
        if key not in trees:
            verts, tris = [], []
            for band, store in b.parts.items():
                lo, hi = span(band)
                if not (lo <= tier < hi) or not len(store["P"]):
                    continue
                keep = store["K"][store["T"][:, 0]] == piece
                base = len(verts)
                verts.extend(Vector(p) for p in store["P"])
                tris.extend((base + int(t[0]), base + int(t[1]), base + int(t[2])) for t in store["T"][keep])
            level = ground.get(piece) if isinstance(ground, dict) else ground
            if level is not None:
                n = len(verts)
                verts.extend([Vector((-9, level - 0.01, -9)), Vector((9, level - 0.01, -9)), Vector((9, level - 0.01, 9)), Vector((-9, level - 0.01, 9))])
                tris.extend([(n, n + 2, n + 1), (n, n + 3, n + 2)])
            trees[key] = BVHTree.FromPolygons(verts, tris) if tris else None
        return trees[key]

    for band, store in b.parts.items():
        lo, _ = span(band)
        P, N, C, K = store["P"], store["N"], store["C"], store["K"]
        for i in range(len(P)):
            bvh = tree(int(K[i]), lo)
            if bvh is None:
                continue
            n = N[i]
            helper = np.array([0.0, 1.0, 0.0]) if abs(n[1]) < 0.9 else np.array([1.0, 0.0, 0.0])
            t1 = np.cross(n, helper)
            t1 /= np.linalg.norm(t1)
            t2 = np.cross(n, t1)
            origin = Vector(P[i] + n * 0.02)
            blocked = 0.0
            for ray in rays:
                d = t1 * ray[0] + t2 * ray[1] + n * ray[2]
                hit = bvh.ray_cast(origin, Vector(d), reach)
                if hit[0] is not None:
                    blocked += ray[2] * (1.0 - hit[3] / reach) ** 0.5
            C[i] *= 1.0 - 0.55 * store["ao"][i] * blocked / weight_total


def assemble(levels, bands):
    """One vertex and index list for the three levels; ranges[level][band] = [first index, index count]."""
    positions, normals, uvs, colours, pieces, indices, ranges = [], [], [], [], [], [], []
    base = start = 0
    for b in levels:
        row = []
        for band in bands:
            store = b.parts[band]
            count = len(store["P"])
            if count:
                positions.append(store["P"])
                normals.append(store["N"])
                uvs.append(store["UV"])
                colours.append(store["C"])
                pieces.append(store["K"])
                indices.append(store["T"] + base)
            row.append([start * 3, len(store["T"]) * 3])
            start += len(store["T"])
            base += count
        ranges.append(row)
    return {
        "P": np.concatenate(positions), "N": np.concatenate(normals), "UV": np.concatenate(uvs), "C": np.concatenate(colours),
        "K": np.concatenate(pieces), "I": np.concatenate(indices), "ranges": ranges,
    }


def weld(arrays, with_uv=True):
    """Vertices that are the same once packed (position, normal, uv, colour, piece) become one vertex. Every polygon is
    written with corners of its own, so a smooth surface repeats each point four or six times; the page's format does not
    change (it is indexed already), the index only points at fewer vertices. They stay in the order they were first used.
    Returns the packed arrays p, n, uv, c, k and the new index."""
    packed = {
        "p": np.clip(np.round(arrays["P"] * 2048), -32767, 32767).astype("<i2"),
        "n": np.clip(np.round(arrays["N"] * 127), -127, 127).astype("i1"),
        "uv": np.clip(np.round(arrays["UV"] * 32768), 0, 65535).astype("<u2"),
        "c": np.clip(np.round(arrays["C"] * 170), 0, 255).astype("u1"),
        "k": arrays["K"].astype("u1"),
    }
    columns = [packed[key].reshape(len(packed["p"]), -1).astype(np.int64) for key in (("p", "n", "uv", "c", "k") if with_uv else ("p", "n", "c", "k"))]
    _, first, inverse = np.unique(np.hstack(columns), axis=0, return_index=True, return_inverse=True)
    order = np.argsort(first)
    rank = np.empty(len(order), dtype=np.int64)
    rank[order] = np.arange(len(order))
    keep = first[order]
    packed = {key: value[keep] for key, value in packed.items()}
    return packed, rank[inverse.reshape(-1)][arrays["I"]].astype("<u4")


def pack(meshes, out_dir):
    """small.bin + small.json: Int16 positions (1/2048), Int8 normals, Uint16 uv (1/32768), Uint8 colour (1/170), Uint8 piece, Uint32 index."""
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
        packed, index = weld(arrays)
        header["meshes"][name] = {
            "bands": bands, "pieces": piece_names, "parent": parent, "verts": int(len(packed["p"])), "tris": int(len(index)), "ranges": arrays["ranges"],
            "p": push(packed["p"]), "n": push(packed["n"]), "uv": push(packed["uv"]), "c": push(packed["c"]), "k": push(packed["k"]), "i": push(index),
        }
    with open(os.path.join(out_dir, "small.bin"), "wb") as handle:
        handle.write(blob)
    with open(os.path.join(out_dir, "small.json"), "w", encoding="utf-8") as handle:
        json.dump(header, handle)
    return header


# ------------------------------------------------------------------------------------------------ previews in Blender
# where a piece stands in the preview scene (x, y, z in page axes, turn about y): close to how the page lays them out
PREVIEW_AT = {
    "bridge": (0, 0, 0, 0), "dock": (0, 0, 0, 0), "rack": (0.9, 0.0, -0.9, 0.6), "stool": (-0.9, 0.04, 0.4, 0), "frog": (-1.0, 0.04, 1.1, 0),
    "boathouse": (2.6, -0.32, 2.2, 0.0), "campTent": (1.2, 0, 0, 0), "campFire": (0, 0, 0, 0), "campSeat": (-1.1, 0, 0.25, 0), "campCrate": (1.8, 0, 0.95, 0),
}
PREVIEW_ROW = {"bridge": 0, "dock": 6, "coop": 12, "mill": 18, "sails": 18, "camp": 24, "pillar": 30, "crystal": 30, "rune": 30, "cap": 30}
PREVIEW_LIFT = {"sails": HUB, "crystal": (0, 1.95, 0), "rune": (0, 1.78, 0), "cap": (0, 2.25, 0)}


def to_object(name, lod, b, bands, piece_names, material, collection):
    """The level as one Blender object (Blender axes x, -z, y), every face tagged with the tiers it shows at."""
    P, N, UV, C, I, tier_from, tier_to = [], [], [], [], [], [], []
    base = 0
    lift = PREVIEW_LIFT.get(name, (0, 0, 0))
    for band in bands:
        store = b.parts[band]
        if not len(store["P"]):
            continue
        points, vectors = store["P"].copy(), store["N"].copy()
        for piece in np.unique(store["K"]):
            x, y, z, ry = PREVIEW_AT.get(piece_names[piece], (0, 0, 0, 0)) if piece_names else (0, 0, 0, 0)
            c, s = math.cos(ry), math.sin(ry)
            rot = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
            mask = store["K"] == piece
            points[mask] = points[mask] @ rot.T + np.array([x, y, z])
            vectors[mask] = vectors[mask] @ rot.T
        P.append(points + np.array(lift))
        N.append(vectors)
        UV.append(store["UV"])
        C.append(store["C"])
        I.append(store["T"] + base)
        lo, hi = span(band)
        tier_from.extend([lo] * len(store["T"]))
        tier_to.extend([hi] * len(store["T"]))
        base += len(store["P"])
    P, N, UV, C, I = (np.concatenate(a) for a in (P, N, UV, C, I))
    mesh = bpy.data.meshes.new(f"Small.{name}.L{lod}")
    mesh.vertices.add(len(P))
    mesh.vertices.foreach_set("co", np.stack([P[:, 0] + PREVIEW_ROW[name], -P[:, 2], P[:, 1]], axis=1).astype(np.float32).ravel())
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
    mesh.attributes.new("tier_from", "INT", "FACE").data.foreach_set("value", tier_from)
    mesh.attributes.new("tier_to", "INT", "FACE").data.foreach_set("value", tier_to)
    obj = bpy.data.objects.new(f"Small.{name}.L{lod}", mesh)
    collection.objects.link(obj)
    return obj


def main(out_dir, occlusion=True, only=None, trim_dir=None):
    trim_dir = trim_dir or os.path.join(os.path.dirname(out_dir), "house")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(trim_dir, "trim_layout.json"), encoding="utf-8") as handle:
        layout = json.load(handle)
    scene = bpy.data.scenes.get("Small") or bpy.data.scenes.new("Small")
    material = HOUSE["preview_material"](trim_dir)
    material.use_backface_culling = True  # as on the page: sheets seen from both sides are drawn as two faces
    meshes, report = {}, {}
    for name, (builder, bands, piece_names, parent, seed, ground) in STRUCTURES.items():
        if only and name not in only:
            continue
        for obj in [o for o in scene.objects if o.name.startswith(f"Small.{name}.")]:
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
            collection = bpy.data.collections.get(f"SmallL{lod}") or bpy.data.collections.new(f"SmallL{lod}")
            if collection.name not in [c.name for c in scene.collection.children]:
                scene.collection.children.link(collection)
            to_object(name, lod, b, bands, piece_names, material, collection)
            levels.append(b)
        arrays = assemble(levels, bands)
        meshes[name] = (arrays, bands, piece_names, parent)
        report[name] = {"verts": int(len(arrays["P"])), "tris": [int(sum(c for _, c in row) // 3) for row in arrays["ranges"]],
                        "tiers": {band: [row[k][1] // 3 for row in arrays["ranges"]] for k, band in enumerate(bands)}}
    if not only:
        pack(meshes, out_dir)
    return report
