"""The house and its tower (tiers 1 to 5) for Dao Coi Nuoc, rebuilt on the architecture trim sheet.

Run inside Blender (after trim_sheet.py):
    import runpy
    runpy.run_path(r"...\\blender\\house.py")["main"](r"...\\blender\\out\\house")

Everything is built in the house's own units and axes as the page uses them (x along the ridge, y up, z towards the
porch; the page scales the group by 1.3), with the footprint numbers of buildHouse, so the rooms, the door, the
windows, the smoke and the marks inside keep their places. Geometry is written by hand as quads with trim-sheet UVs;
vertex colour carries a tint and the baked ambient occlusion. Three levels of detail and a shadow proxy are made.
Parts are stored by the tiers they show at, in an order that makes every tier one contiguous range:
1-2, 1-3, 1+, 2+, 3+, 4+, 5+.
"""
import json
import math
import os
import random
import struct

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HX, HZ, FLO, WT, PL, APEX = 2.6, 1.9, 0.3, 2.2, 0.55, 3.85
TX, TZ, TR, TH = 2.2, -1.45, 1.25, 4.8
SLOPE = (APEX - WT) / HZ
RL, EF, EB = HX + 0.35, HZ + 0.25, HZ + 0.35
PORCH = 2.75
SAG = 0.16
UNITS = 4.0
BANDS = ["1-2", "1-3", "1+", "2+", "3+", "4+", "5+"]
GROUPS = ["body", "roof"]


def lin(hex_colour):
    value = hex_colour.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(value[i:i + 2], 16) / 255.0
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return np.array(out)


PAINT_BASE = 0.75  # linear grey of the neutral "paint" strip; a colour on it is colour / PAINT_BASE


def paint(hex_colour, gain=1.0):
    return lin(hex_colour) / PAINT_BASE * gain


def roof_y(z):
    """Height of the roof boards over depth z; outside the walls the eaves kick up a little."""
    a = abs(z)
    if a <= HZ:
        return APEX - SLOPE * a
    return APEX - SLOPE * HZ - SLOPE * 0.62 * (a - HZ)


def in_hall(x, z, m=0.0):
    return abs(x) < HX - m and abs(z) < HZ - m


def in_tower(x, z, m=0.0):
    return math.hypot(x - TX, z - TZ) < TR + m


class Builder:
    def __init__(self, lod, layout):
        self.lod = lod
        self.layout = layout["strips"]
        self.rng = random.Random(1234)
        self.parts = {(g, b): {"p": [], "n": [], "uv": [], "c": [], "sag": [], "ao": [], "tri": []} for g in GROUPS for b in BANDS}
        self.part = ("body", "1+")
        self.sag = False
        self.ao = 1.0  # how much of the baked occlusion a piece takes

    # ---- low level
    def at(self, group, band, sag=False):
        self.part = (group, band)
        self.sag = sag

    def rand(self, a=0.0, b=1.0):
        return a + (b - a) * self.rng.random()

    def jit(self, amount=0.08):
        return 1.0 + self.rand(-amount, amount)

    def vmap(self, strip, sub, t):
        s0, s1, n = self.layout[strip]
        n = max(1, int(n))
        k = sub % n
        lo = s0 + (s1 - s0) * k / n
        hi = s0 + (s1 - s0) * (k + 1) / n
        inset = 2.5 / 1024
        return lo + inset + t * (hi - lo - 2 * inset)

    def poly(self, pts, uvs, tint, normals=None):
        store = self.parts[self.part]
        pts = [np.asarray(p, dtype=float) for p in pts]
        if normals is None:
            n = np.cross(pts[1] - pts[0], pts[-1] - pts[0])
            length = np.linalg.norm(n)
            if length < 1e-12:
                return
            normals = [n / length] * len(pts)
        base = len(store["p"])
        shift = math.floor(min(u for u, _ in uvs))
        tint = np.asarray(tint, dtype=float)
        for k, (p, n, (u, v)) in enumerate(zip(pts, normals, uvs)):
            store["p"].append(p)
            store["n"].append(np.asarray(n, dtype=float))
            store["uv"].append((u - shift, v))
            colour = tint[k] if tint.ndim == 2 else tint
            store["c"].append(colour if colour.ndim else np.array([colour, colour, colour]))
            store["sag"].append(self.sag)
            store["ao"].append(self.ao)
        for i in range(1, len(pts) - 1):
            store["tri"].append((base, base + i, base + i + 1))

    def quad(self, pts, strip, tint=1.0, sub=0, ulen=None, v0=0.0, v1=1.0, normals=None, u0=None, tint_low=None):
        """pts: bottom-left, bottom-right, top-right, top-left as seen from outside; tint_low colours the bottom edge."""
        if tint_low is not None:
            high = np.asarray(tint, dtype=float) * np.ones(3)
            low = np.asarray(tint_low, dtype=float) * np.ones(3)
            tint = np.array([low, low, high, high])
        p = [np.asarray(q, dtype=float) for q in pts]
        if ulen is None:
            ulen = (np.linalg.norm(p[1] - p[0]) + np.linalg.norm(p[2] - p[3])) / 2
        if u0 is None:
            u0 = self.rand()
        u1 = u0 + ulen / UNITS
        a, b = self.vmap(strip, sub, v0), self.vmap(strip, sub, v1)
        self.poly(p, [(u0, a), (u1, a), (u1, b), (u0, b)], tint, normals)

    def beam(self, a, b, w, d, tint=1.0, strip="timber", chamfer=0.014, up=None, caps=True, sub=None):
        """A bar from a to b, w wide across and d deep along `up`; long edges are chamfered at the nearest level."""
        a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
        axis = b - a
        length = np.linalg.norm(axis)
        if length < 1e-6:
            return
        axis = axis / length
        up = np.array([0.0, 1.0, 0.0]) if up is None else np.asarray(up, dtype=float)
        if abs(np.dot(up, axis)) > 0.95:
            up = np.array([1.0, 0.0, 0.0])
        side = np.cross(up, axis)
        side /= np.linalg.norm(side)
        up2 = np.cross(axis, side)
        hw, hd = w / 2, d / 2
        if self.lod == 0 and chamfer > 0:
            c = min(chamfer, hw * 0.45, hd * 0.45)
            ring = [(-hw + c, -hd), (hw - c, -hd), (hw, -hd + c), (hw, hd - c), (hw - c, hd), (-hw + c, hd), (-hw, hd - c), (-hw, -hd + c)]
        else:
            ring = [(-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd)]
        tint_v = np.asarray(tint, dtype=float) * self.jit(0.07)
        sub = self.rng.randrange(8) if sub is None else sub
        u0 = self.rand()
        count = len(ring)
        s_lo, s_hi, s_n = self.layout[strip]
        strip_height = (s_hi - s_lo) / max(1, int(s_n)) * UNITS
        for i in range(count):
            s0, s1 = ring[i], ring[(i + 1) % count]
            p0 = a + side * s0[0] + up2 * s0[1]
            p1 = a + side * s1[0] + up2 * s1[1]
            p2 = b + side * s1[0] + up2 * s1[1]
            p3 = b + side * s0[0] + up2 * s0[1]
            # a face takes only as much of the strip as it is wide, so a narrow face never squeezes the whole strip (and its neighbours) into a few pixels
            share = min(1.0, math.hypot(s1[0] - s0[0], s1[1] - s0[1]) / strip_height)
            v_from = self.rand(0.0, 1.0 - share)
            # u runs along the bar, so the quad is turned: bottom edge = p0 -> p3
            self.quad([p1, p2, p3, p0], strip, tint_v, sub, ulen=length, u0=u0, v0=v_from, v1=v_from + share)
        if caps and self.lod < 2:
            for end, flip in ((a, False), (b, True)):
                pts = [end + side * s[0] + up2 * s[1] for s in ring]
                if not flip:
                    pts = pts[::-1]
                uvs = [(u0 + (s[0] + hw) / UNITS, self.vmap(strip, sub, (s[1] + hd) / max(d, 1e-6))) for s in (ring if flip else ring[::-1])]
                self.poly(pts, uvs, tint_v * 0.9)

    def box(self, centre, size, tint=1.0, strip="timber", ry=0.0, chamfer=0.012, caps=True, sub=None, tilt=0.0):
        """Axis-aligned box turned by ry about y (and tilted by `tilt` about its long axis); the long side takes the grain."""
        cx, cy, cz = centre
        sx, sy, sz = size
        c, s = math.cos(ry), math.sin(ry)
        ex, ez = np.array([c, 0.0, -s]), np.array([s, 0.0, c])
        ey = np.array([0.0, 1.0, 0.0])
        centre = np.array([cx, cy, cz], dtype=float)
        if sx >= sy and sx >= sz:
            self.beam(centre - ex * sx / 2, centre + ex * sx / 2, sz, sy, tint, strip, chamfer, up=ey, caps=caps, sub=sub)
        elif sz >= sy:
            self.beam(centre - ez * sz / 2, centre + ez * sz / 2, sx, sy, tint, strip, chamfer, up=ey, caps=caps, sub=sub)
        else:
            self.beam(centre - ey * sy / 2, centre + ey * sy / 2, sx, sz, tint, strip, chamfer, up=ez, caps=caps, sub=sub)

    def panel(self, bl, br, top_l, top_r, strip, tint=1.0, seg=0.55, sub=0):
        """A wall face from the bottom edge bl-br up to the heights top_l / top_r (world y), cut into mirrored bands."""
        bl, br = np.asarray(bl, dtype=float), np.asarray(br, dtype=float)
        height = max(top_l - bl[1], top_r - br[1])
        if height < 0.01:
            return
        bands = 1 if self.lod == 2 else max(1, math.ceil(height / seg))
        u0 = self.rand()
        ulen = np.linalg.norm(br - bl)
        for k in range(bands):
            t0, t1 = k / bands, (k + 1) / bands
            p0 = bl + np.array([0, (top_l - bl[1]) * t0, 0])
            p1 = br + np.array([0, (top_r - br[1]) * t0, 0])
            p2 = br + np.array([0, (top_r - br[1]) * t1, 0])
            p3 = bl + np.array([0, (top_l - bl[1]) * t1, 0])
            v0, v1 = (0.0, 1.0) if k % 2 == 0 else (1.0, 0.0)
            self.quad([p0, p1, p2, p3], strip, tint, sub, ulen=ulen, v0=v0, v1=v1, u0=u0)

    def ring(self, cx, cz, r0, r1, y0, y1, strip, sub=0, tint=1.0, a0=0.0, a1=2 * math.pi, segs=24, inward=False, skip=None, u_off=None, v0=0.0, v1=1.0, tint_low=None):
        """A band of a cone or cylinder about a vertical axis, smooth along the turn; skip(angle_mid) leaves gaps."""
        u_off = self.rand() if u_off is None else u_off
        slope_n = (r0 - r1) / max(abs(y1 - y0), 1e-6)
        for k in range(segs):
            ta, tb = a0 + (a1 - a0) * k / segs, a0 + (a1 - a0) * (k + 1) / segs
            if skip and skip((ta + tb) / 2):
                continue
            pts, normals = [], []
            for ang, r, y in ((ta, r0, y0), (tb, r0, y0), (tb, r1, y1), (ta, r1, y1)):
                pts.append((cx + math.cos(ang) * r, y, cz + math.sin(ang) * r))
                n = np.array([math.cos(ang), slope_n, math.sin(ang)])
                n /= np.linalg.norm(n)
                normals.append(-n if inward else n)
            rm = (r0 + r1) / 2
            ua, ub = u_off + ta * rm / UNITS, u_off + tb * rm / UNITS
            a, b = self.vmap(strip, sub, v0), self.vmap(strip, sub, v1)
            order = [1, 0, 3, 2] if not inward else [0, 1, 2, 3]
            uvs = [(ua, a), (ub, a), (ub, b), (ua, b)]
            colours = tint
            if tint_low is not None:
                high, low = np.asarray(tint, dtype=float) * np.ones(3), np.asarray(tint_low, dtype=float) * np.ones(3)
                colours = np.array([[low, low, high, high][i] for i in order])
            self.poly([pts[i] for i in order], [uvs[i] for i in order], colours, [normals[i] for i in order])

    def disc(self, cx, y, cz, r, strip, tint=1.0, segs=20, up=True, sub=0, r_in=0.0):
        centre_uv = (0.5, self.vmap(strip, sub, 0.5))
        for k in range(segs):
            ta, tb = 2 * math.pi * k / segs, 2 * math.pi * (k + 1) / segs
            pa = (cx + math.cos(ta) * r, y, cz + math.sin(ta) * r)
            pb = (cx + math.cos(tb) * r, y, cz + math.sin(tb) * r)
            ua = (0.5 + math.cos(ta) * r / UNITS, self.vmap(strip, sub, 0.5 + 0.5 * math.sin(ta)))
            ub = (0.5 + math.cos(tb) * r / UNITS, self.vmap(strip, sub, 0.5 + 0.5 * math.sin(tb)))
            pts, uvs = ([(cx, y, cz), pb, pa], [centre_uv, ub, ua]) if up else ([(cx, y, cz), pa, pb], [centre_uv, ua, ub])
            self.poly(pts, uvs, tint)

    def blob(self, centre, radius, tint, squash=(1.0, 1.0, 1.0)):
        """A small soft clump (flower head, herb, stone) on the neutral strip; smooth, so it reads round."""
        cx, cy, cz = centre
        around, rings = (7, 3) if self.lod == 0 else (5, 2) if self.lod == 1 else (4, 1)
        tint = np.asarray(tint, dtype=float) * self.jit(0.1)
        v = self.vmap("paint", 0, 0.5)
        spin = self.rand(0, 6.28)

        def point(i, j):
            polar = math.pi * j / (rings + 1)
            ang = spin + 2 * math.pi * i / around
            n = np.array([math.sin(polar) * math.cos(ang), math.cos(polar), math.sin(polar) * math.sin(ang)])
            return (cx + n[0] * radius * squash[0], cy + n[1] * radius * squash[1], cz + n[2] * radius * squash[2]), n

        for i in range(around):
            for j in range(rings + 1):
                a, na = point(i, j)
                b_, nb = point(i + 1, j)
                c, nc = point(i + 1, j + 1)
                d, nd = point(i, j + 1)
                if j == 0:
                    self.poly([a, c, d], [(0.3, v), (0.32, v), (0.34, v)], tint, [na, nc, nd])
                elif j == rings:
                    self.poly([a, b_, c], [(0.3, v), (0.32, v), (0.34, v)], tint, [na, nb, nc])
                else:
                    self.poly([a, b_, c, d], [(0.3, v), (0.32, v), (0.34, v), (0.32, v)], tint, [na, nb, nc, nd])

    def lathe(self, cx, cz, profile, strip, tint=1.0, segs=12, sub=0):
        """Turned shape from (radius, y) pairs, bottom to top."""
        u_off = self.rand()
        for (r0, y0), (r1, y1) in zip(profile[:-1], profile[1:]):
            if abs(y1 - y0) < 1e-6:
                if r1 < r0:
                    self.disc(cx, y0, cz, r0, strip, tint, segs, up=True, sub=sub)
                continue
            self.ring(cx, cz, r0, r1, y0, y1, strip, sub, tint, segs=segs, u_off=u_off)


# ------------------------------------------------------------------------------------------------ the house
C_DARK = [lin(c) / lin("#4d3221") for c in ("#4d3221", "#563925", "#432c1d")]
C_STONE = 1.0
GREEN_SHUTTER = "#556f4d"
MOSS_TINT = np.array([0.8, 1.0, 0.56])   # over the roof texture this reads as a moss cushion
DAMP_TINT = np.array([0.6, 0.76, 0.5])    # stone at the foot of a wall: damp, green
FLOWERS = ["#d84a33", "#e9c23f", "#f0e6d0", "#c46ab0"]
LEAVES = ["#4f7433", "#5d8a3c", "#476a2e"]


def dark(b):
    return b.rng.choice(C_DARK) * b.jit(0.08)


def build_walls(b):
    lod = b.lod
    tower_cut_back = TX - math.sqrt(TR * TR - (HZ + TZ) ** 2)
    tower_cut_east = TZ + math.sqrt(TR * TR - (HX - TX) ** 2)
    runs = [
        dict(ax="x", fix=HZ, side=1, u0=-HX, u1=HX, top=lambda u: WT, flowers=True,
             open=[(-0.46, 0.46, FLO, 1.75, "door"), (-1.95, -1.15, 1.0, 1.78, "win"), (1.15, 1.95, 1.0, 1.78, "win")]),
        dict(ax="x", fix=-HZ, side=-1, u0=-HX, u1=tower_cut_back + 0.02, top=lambda u: WT, flowers=False,
             open=[(-1.95, -1.25, 1.05, 1.7, "win"), (-0.55, 0.15, 1.05, 1.7, "win")]),
        dict(ax="z", fix=-HX, side=-1, u0=-HZ, u1=HZ, top=lambda u: roof_y(u) - 0.04, gable=True, flowers=False,
             open=[(0.75, 1.45, 1.05, 1.7, "win")]),
        dict(ax="z", fix=HX, side=1, u0=tower_cut_east - 0.02, u1=HZ, top=lambda u: roof_y(u) - 0.04, gable=True, flowers=False,
             open=[(0.45, 1.15, 1.05, 1.7, "win")]),
    ]
    for run in runs:
        ax, fix, side, u0, u1, top = run["ax"], run["fix"], run["side"], run["u0"], run["u1"], run["top"]
        gable = run.get("gable", False)

        def at(u, y, o):
            return (u, y, fix + side * o) if ax == "x" else (fix + side * o, y, u)

        # the outside is seen from +side: with ax == "x" and side > 0 "left to right" is increasing u
        flip = (ax == "x") == (side > 0)

        def face(a, c, y0, ya, yb, o, strip, tint, inside=False):
            """Wall face between u = a..c from y0 up to ya (at a) / yb (at c), on the plane at offset o."""
            left, right, tl, tr = (a, c, ya, yb) if flip != inside else (c, a, yb, ya)
            b.panel(at(left, y0, o), at(right, y0, o), tl, tr, strip, tint)

        b.at("body", "1+")
        posts = {round(u0, 3), round(u1, 3)}
        for o in run["open"]:
            posts.add(round(o[0] - 0.065, 3))
            posts.add(round(o[1] + 0.065, 3))
        marks = sorted(posts)
        extra = []
        for i in range(len(marks) - 1):
            gap = marks[i + 1] - marks[i]
            n = int(gap // 1.0)
            for k in range(1, n + 1):
                extra.append(marks[i] + gap * k / (n + 1))
        marks = sorted(marks + extra)
        plaster = np.array([1.0, 1.0, 1.0])
        for i in range(len(marks) - 1):
            a, c = marks[i], marks[i + 1]
            if c - a < 0.02:
                continue
            opening = next((o for o in run["open"] if a >= o[0] - 0.1 and c <= o[1] + 0.1), None)
            ta, tc = top(a), top(c)
            tint = plaster * b.jit(0.035)
            if opening:
                if opening[2] > PL + 0.02:
                    face(a, c, PL, opening[2], opening[2], 0.03, "plaster", tint)
                    face(a, c, FLO + 0.74, opening[2], opening[2], -0.07, "plaster", tint * 0.96, inside=True)
                face(a, c, opening[3], ta, tc, 0.03, "plaster", tint)
                face(a, c, opening[3], min(ta, WT) if not gable else ta, min(tc, WT) if not gable else tc, -0.07, "plaster", tint * 0.96, inside=True)
                # reveals of the opening
                if lod < 2 and opening[4] == "win":
                    for uu, sgn in ((opening[0], 1), (opening[1], -1)):
                        pts = [at(uu, opening[2], 0.03), at(uu, opening[2], -0.07), at(uu, opening[3], -0.07), at(uu, opening[3], 0.03)]
                        if (sgn > 0) != flip:
                            pts = pts[::-1]
                        b.quad(pts, "plaster", tint * 0.9)
            else:
                face(a, c, PL, ta, tc, 0.03, "plaster", tint)
                face(a, c, FLO + 0.74, ta, tc, -0.07, "plaster", tint * 0.96, inside=True)
                if c - a > 0.3 and lod < 2:
                    b.beam(at(a, 1.21, 0), at(c, 1.21, 0), 0.17, 0.1, dark(b), caps=False)
                    ya, yb = PL + 0.12, 1.16
                    sgn = 1 if i % 2 else -1
                    p0, p1 = (at(a + 0.02, ya, 0.01), at(c - 0.02, yb, 0.01)) if sgn > 0 else (at(a + 0.02, yb, 0.01), at(c - 0.02, ya, 0.01))
                    b.beam(p0, p1, 0.15, 0.09, dark(b), caps=False)
                    yd = min(WT - 0.12, min(ta, tc) - 0.04)
                    if yd - 1.26 > 0.3:
                        p0, p1 = (at(a + 0.02, yd, 0.01), at(c - 0.02, 1.26, 0.01)) if sgn > 0 else (at(a + 0.02, 1.26, 0.01), at(c - 0.02, yd, 0.01))
                        b.beam(p0, p1, 0.15, 0.09, dark(b), caps=False)
            if opening:
                b.beam(at(a - 0.05, opening[3] + 0.06, 0), at(c + 0.05, opening[3] + 0.06, 0), 0.19, 0.12, dark(b), caps=lod == 0)
                if opening[4] == "win":
                    b.beam(at(a - 0.08, opening[2] - 0.045, 0.02), at(c + 0.08, opening[2] - 0.045, 0.02), 0.22, 0.09, dark(b), caps=lod == 0)
        for u in marks:  # posts
            b.beam(at(u, PL - 0.02, 0), at(u, top(u), 0), 0.13, 0.17, dark(b), up=np.array(at(0, 0, 1)) - np.array(at(0, 0, 0)), caps=False, chamfer=0.018)
        b.beam(at(u0 - 0.03, PL + 0.02, 0), at(u1 + 0.03, PL + 0.02, 0), 0.2, 0.12, dark(b), caps=False, chamfer=0.02)
        b.beam(at(u0 - 0.03, WT - 0.06, 0), at(u1 + 0.03, WT - 0.06, 0), 0.2, 0.12, dark(b), caps=False, chamfer=0.02)
        if gable:
            apex_u = 0.0
            for ua, ub in ((u0, min(apex_u, u1)), (max(apex_u, u0), u1)):
                if ub - ua > 0.05:
                    b.beam(at(ua, top(ua) - 0.05, 0), at(ub, top(ub) - 0.05, 0), 0.17, 0.1, dark(b), caps=False, chamfer=0.018)
            if u0 < 0 < u1:
                b.beam(at(0, WT, 0), at(0, top(0) - 0.08, 0), 0.13, 0.17, dark(b), up=np.array(at(0, 0, 1)) - np.array(at(0, 0, 0)), caps=False)
        # wainscot inside, with its rail
        skip_door = run["flowers"]
        inner_o = -0.1
        for a, c in zip(marks[:-1], marks[1:]):
            mid = (a + c) / 2
            if skip_door and abs(mid) < 0.5:
                continue
            x, _, z = at(mid, 0, inner_o)
            if in_tower(x, z, 0.12):
                continue
            left, right = (c, a) if flip else (a, c)
            b.quad([at(left, FLO, inner_o), at(right, FLO, inner_o), at(right, FLO + 0.72, inner_o), at(left, FLO + 0.72, inner_o)], "plank", 0.82 * b.jit(0.05), sub=b.rng.randrange(3))
        if lod < 2:
            b.beam(at(u0, FLO + 0.75, -0.11), at(u1, FLO + 0.75, -0.11), 0.06, 0.05, dark(b), caps=False)
        for o in run["open"]:
            if o[4] == "win":
                window(b, run, at, flip, o)


def window(b, run, at, flip, o):
    lod = b.lod
    uc, yc, w, h = (o[0] + o[1]) / 2, (o[2] + o[3]) / 2, o[1] - o[0], o[3] - o[2]
    left, right = (uc - w / 2, uc + w / 2) if flip else (uc + w / 2, uc - w / 2)
    sgn = 1 if flip else -1
    out = np.array(at(0, 0, 1)) - np.array(at(0, 0, 0))  # the wall's outward normal: upright boards lie flat against it
    b.at("body", "1+")
    # glass, set back in the opening
    b.quad([at(left, o[2], -0.02), at(right, o[2], -0.02), at(right, o[3], -0.02), at(left, o[3], -0.02)], "glass", 1.0, ulen=w * 2.2)
    frame = lin("#3a281b") / lin("#4d3221")
    if lod < 2:
        for uu in (uc - w / 2 + 0.025, uc + w / 2 - 0.025):
            b.beam(at(uu, o[2], 0.0), at(uu, o[3], 0.0), 0.05, 0.08, frame, up=out, caps=False, chamfer=0.008)
        for yy in (o[2] + 0.025, o[3] - 0.025):
            b.beam(at(uc - w / 2, yy, 0.0), at(uc + w / 2, yy, 0.0), 0.08, 0.05, frame, caps=False, chamfer=0.008)
        b.beam(at(uc, o[2], 0.0), at(uc, o[3], 0.0), 0.03, 0.05, frame, up=out, caps=False, chamfer=0)
        b.beam(at(uc - w / 2, yc + 0.05, 0.0), at(uc + w / 2, yc + 0.05, 0.0), 0.05, 0.03, frame, caps=False, chamfer=0)
        b.beam(at(uc - w / 2 - 0.04, o[2] - 0.02, -0.11), at(uc + w / 2 + 0.04, o[2] - 0.02, -0.11), 0.16, 0.04, 1.0, strip="plank", caps=True)
    # shutters: three boards, two ledges and a brace each
    green = paint(GREEN_SHUTTER)
    for sd in (-1, 1):
        sw = w / 2 + 0.02
        cx = uc + sd * (w / 2 + 0.07 + sw / 2)
        if lod == 2:
            l, r = (cx - sw / 2, cx + sw / 2) if flip else (cx + sw / 2, cx - sw / 2)
            b.quad([at(l, o[2], 0.13), at(r, o[2], 0.13), at(r, o[3], 0.13), at(l, o[3], 0.13)], "paint", green * b.jit(0.05))
            continue
        for k in range(3):
            ux = cx - sw / 2 + sw / 6 + k * sw / 3
            b.beam(at(ux, o[2] - 0.01, 0.13), at(ux, o[3] + 0.01, 0.13), sw / 3 - 0.008, 0.035, green * b.jit(0.07), strip="paint", up=out, caps=lod == 0, chamfer=0.006)
        if lod == 0:
            for yy in (o[3] - 0.12, o[2] + 0.12):
                b.beam(at(cx - sw / 2, yy, 0.155), at(cx + sw / 2, yy, 0.155), 0.02, 0.06, green * 0.78, strip="paint", chamfer=0)
            b.beam(at(cx - sd * sw / 2, o[2] + 0.14, 0.155), at(cx + sd * sw / 2, o[3] - 0.14, 0.155), 0.05, 0.02, green * 0.78, strip="paint", up=out, chamfer=0)
            for yy in (o[3] - 0.12, o[2] + 0.12):
                b.beam(at(uc + sd * (w / 2 + 0.02), yy, 0.12), at(uc + sd * (w / 2 + 0.08), yy, 0.12), 0.03, 0.03, 1.0, strip="iron", chamfer=0)
    # planter under the sill: front windows from tier 1, the others from tier 4
    b.at("body", "1+" if run["flowers"] else "4+")
    planter(b, at, uc, o[2] - 0.12, w, sgn)


def flower(b, centre, radius, colour):
    """A small open blossom: petals round a yellow eye (a soft dot at the far level)."""
    lod = b.lod
    cx, cy, cz = centre
    if lod == 2:
        b.blob((cx, cy + radius * 0.3, cz), radius * 1.1, colour, (1.0, 0.6, 1.0))
        return
    colour = np.asarray(colour, dtype=float) * b.jit(0.08)
    petals = 5 if lod == 0 else 4
    v = b.vmap("paint", 0, 0.5)
    spin, cup = b.rand(0, 6.28), b.rand(0.25, 0.55)
    lean_x, lean_z = b.rand(-0.3, 0.3), b.rand(0.0, 0.5)
    for k in range(petals):
        am = spin + 2 * math.pi * k / petals
        def at_angle(a, r, lift):
            x, z = math.cos(a) * r, math.sin(a) * r
            return (cx + x, cy + radius * lift + (x * lean_x - z * lean_z) * 0.6, cz + z)
        pts = [(cx, cy, cz), at_angle(am + 0.6, radius * 0.62, cup * 0.6), at_angle(am, radius, cup), at_angle(am - 0.6, radius * 0.62, cup * 0.6)]
        uvs = [(0.3, v), (0.31, v), (0.32, v), (0.31, v)]
        b.poly(pts, uvs, colour)
        b.poly(pts[::-1], uvs, colour * 0.72)
    if lod == 0:
        b.blob((cx, cy + radius * 0.16, cz), radius * 0.26, paint("#e9c23f"))


def leaf(b, base, angle, length, colour, droop=0.5):
    """A pointed leaf that arches away from its base; both sides are drawn."""
    bx, by, bz = base
    dx, dz = math.cos(angle), math.sin(angle)
    sx, sz = -dz, dx
    width = length * 0.36
    mid = (bx + dx * length * 0.5, by + length * 0.22, bz + dz * length * 0.5)
    tip = (bx + dx * length, by - length * droop * 0.5, bz + dz * length)
    pts = [base, (mid[0] + sx * width, mid[1], mid[2] + sz * width), tip, (mid[0] - sx * width, mid[1], mid[2] - sz * width)]
    v = b.vmap("paint", 0, 0.5)
    uvs = [(0.3, v), (0.31, v), (0.32, v), (0.31, v)]
    colour = np.asarray(colour, dtype=float) * b.jit(0.1)
    b.poly(pts, uvs, colour)
    b.poly(pts[::-1], uvs, colour * 0.75)


def planter(b, at, uc, y, w, sgn):
    lod = b.lod
    b.beam(at(uc - w / 2 - 0.03, y, 0.17), at(uc + w / 2 + 0.03, y, 0.17), 0.15, 0.13, dark(b), chamfer=0.014)
    if lod < 2:  # two little brackets
        for uu in (uc - w / 2 + 0.06, uc + w / 2 - 0.06):
            b.beam(at(uu, y - 0.16, 0.1), at(uu, y - 0.06, 0.22), 0.04, 0.04, dark(b), chamfer=0)
    # a clump: a low cushion of leaves, blossoms at two heights in small groups of one colour, leaves spilling over the rim
    out = np.array(at(0, 0, 1)) - np.array(at(0, 0, 0))
    out_angle = math.atan2(out[2], out[0])
    b.blob(at(uc, y + 0.05, 0.17), 0.07, paint(LEAVES[0]) * 0.85, (w / 0.14 * 0.5, 0.75, 1.0))
    groups = 4 if lod == 0 else 3
    for gi in range(groups):
        colour = paint(FLOWERS[(gi + b.rng.randrange(2)) % len(FLOWERS)])
        centre_u = uc - w / 2 + w * (gi + 0.5) / groups + b.rand(-0.03, 0.03)
        for _ in range(3 if lod == 0 else 2 if lod == 1 else 1):
            uu = centre_u + b.rand(-0.07, 0.07)
            b_flower = at(uu, y + 0.1 + b.rand(0.0, 0.09), 0.17 + b.rand(-0.04, 0.07))
            flower(b, b_flower, b.rand(0.038, 0.052) * (1.0 if lod == 0 else 1.25), colour)
    if lod < 2:
        for i in range(9 if lod == 0 else 5):
            uu = uc - w / 2 + w * b.rand(0.03, 0.97)
            leaf(b, at(uu, y + 0.07, 0.2), out_angle + b.rand(-0.9, 0.9), b.rand(0.09, 0.14), paint(b.rng.choice(LEAVES)), droop=b.rand(0.5, 1.1))
    if lod == 0:  # trailing stems
        for i in range(5):
            uu = uc + b.rand(-w / 2, w / 2)
            b.beam(at(uu, y - 0.04, 0.25), at(uu + b.rand(-0.04, 0.04), y - 0.2 - b.rand(0, 0.06), 0.27), 0.012, 0.012, paint("#4f7433"), strip="paint", chamfer=0, caps=False)


def build_base(b):
    """Floor, plinth, door frame, tie beams, chimney, porch deck, water butt."""
    lod = b.lod
    b.at("body", "1+")
    # floor planks in the hall, flagstones in the tower
    rows = 23 if lod == 0 else 8 if lod == 1 else 1
    depth = 2 * HZ - 0.12
    for r in range(rows):
        z0 = -HZ + 0.06 + depth * r / rows
        z1 = -HZ + 0.06 + depth * (r + 1) / rows
        x1 = HX - 0.06
        zc = (z0 + z1) / 2
        if abs(zc - TZ) < TR - 0.2:
            x1 = min(x1, TX - math.sqrt((TR - 0.2) ** 2 - (zc - TZ) ** 2))
        b.quad([(-HX + 0.06, FLO, z1), (x1, FLO, z1), (x1, FLO, z0), (-HX + 0.06, FLO, z0)], "plank", b.jit(0.06), sub=r % 3)
    b.disc(TX, FLO - 0.004, TZ, TR - 0.1, "rubble", 0.95, segs=20 if lod < 2 else 10)
    # plinth: three courses with a slight batter and a weathered cap
    def plinth(ax, fix, side, u0, u1, door=False):
        def at(u, y, o):
            return (u, y, fix + side * o) if ax == "x" else (fix + side * o, y, u)
        flip = (ax == "x") == (side > 0)
        spans = [(u0, u1)]
        if door:
            spans = [(u0, -0.6), (0.6, u1)]
        for a, c in spans:
            pieces = []
            n = max(1, round((c - a) / 0.5)) if lod < 2 else 1
            for k in range(n):
                ua, ub = a + (c - a) * k / n, a + (c - a) * (k + 1) / n
                x, _, z = at((ua + ub) / 2, 0, 0.13)
                if not in_tower(x, z, 0.1):
                    pieces.append((ua, ub))
            for ua, ub in pieces:
                l, r = (ua, ub) if flip else (ub, ua)
                for course in range(3):
                    y0, y1 = course * 0.18, course * 0.18 + 0.18
                    o0, o1 = 0.25 - course * 0.012, 0.25 - (course + 1) * 0.012
                    bump = b.rand(-0.006, 0.006)
                    foot = DAMP_TINT if course == 0 else (1 + DAMP_TINT) / 2 if course == 1 else None
                    b.quad([at(l, y0, o0 + bump), at(r, y0, o0 + bump), at(r, y1, o1 + bump), at(l, y1, o1 + bump)], "course", b.jit(0.05), sub=course, tint_low=foot)
                b.quad([at(l, 0.54, 0.214), at(r, 0.54, 0.214), at(r, 0.57, 0.09), at(l, 0.57, 0.09)], "course", 0.9, sub=1, v0=0.1, v1=0.5)
            if lod == 0:  # a few stones that stand proud of the courses
                for _ in range(max(1, int((c - a) * 1.6))):
                    u = b.rand(a + 0.15, c - 0.15)
                    x, _, z = at(u, 0, 0.13)
                    if in_tower(x, z, 0.3):
                        continue
                    course = b.rng.randrange(3)
                    length = b.rand(0.22, 0.36)
                    b.beam(at(u - length / 2, course * 0.18 + 0.09, 0.22), at(u + length / 2, course * 0.18 + 0.09, 0.22), 0.1, 0.15, b.jit(0.08), strip="course", chamfer=0.03, sub=b.rng.randrange(3))
    plinth("x", HZ, 1, -HX - 0.12, HX + 0.12, door=True)
    plinth("x", -HZ, -1, -HX - 0.12, HX + 0.12)
    plinth("z", -HX, -1, -HZ, HZ)
    plinth("z", HX, 1, -HZ, HZ)
    # heavy arched door frame (the door itself stays on its hinge in the page)
    dw, dh = 0.42, 1.03
    frame = lin("#3e2a1c") / lin("#4d3221")
    for sx in (-1, 1):
        b.beam((sx * (dw + 0.06), FLO, HZ - 0.01), (sx * (dw + 0.06), FLO + dh, HZ - 0.01), 0.12, 0.22, frame, up=(0, 0, 1), caps=False, chamfer=0.02)
    arcs = 8 if lod == 0 else 5 if lod == 1 else 3
    for k in range(arcs):
        a0, a1 = math.pi * k / arcs, math.pi * (k + 1) / arcs
        r = dw + 0.06
        b.beam((math.cos(a0) * r, FLO + dh + math.sin(a0) * r, HZ - 0.01), (math.cos(a1) * r, FLO + dh + math.sin(a1) * r, HZ - 0.01), 0.22, 0.12, frame, up=(0, 0, 1), caps=False, chamfer=0.02)
    if lod == 0:  # keystone
        b.box((0, FLO + dh + dw + 0.09, HZ + 0.02), (0.16, 0.2, 0.26), frame * 1.25, chamfer=0.02)
    b.box((0, FLO - 0.03, HZ + 0.05), (1.1, 0.06, 0.34), 1.0, strip="course", chamfer=0.02, sub=0)
    # tie beams under the roof
    for x in (-1.9, -0.65, 0.6):
        b.beam((x, WT - 0.07, -HZ + 0.05), (x, WT - 0.07, HZ - 0.05), 0.13, 0.15, dark(b), caps=False, chamfer=0.02)
    b.beam((1.85, WT - 0.07, 0.18), (1.85, WT - 0.07, HZ - 0.05), 0.13, 0.15, dark(b), caps=False, chamfer=0.02)
    chimney(b)
    b.at("body", "1+")
    # porch deck, edge beam, piers and steps
    rows = 6 if lod == 0 else 3 if lod == 1 else 1
    pw = 1.55
    for r in range(rows):
        z0, z1 = HZ + 0.06 + (PORCH - HZ - 0.06) * r / rows, HZ + 0.06 + (PORCH - HZ - 0.06) * (r + 1) / rows
        b.quad([(-pw, FLO, z1), (pw, FLO, z1), (pw, FLO, z0), (-pw, FLO, z0)], "plank", b.jit(0.06), sub=r % 3)
    b.beam((-pw - 0.025, FLO - 0.07, PORCH), (pw + 0.025, FLO - 0.07, PORCH), 0.06, 0.16, dark(b), chamfer=0.014)
    for sx in (-1, 1):
        b.quad([(sx * pw, FLO - 0.14, PORCH if sx > 0 else HZ), (sx * pw, FLO - 0.14, HZ if sx > 0 else PORCH), (sx * pw, FLO, HZ if sx > 0 else PORCH), (sx * pw, FLO, PORCH if sx > 0 else HZ)], "timber", dark(b))
        for z in (HZ + 0.22, PORCH - 0.1):
            b.box((sx * (pw - 0.1), (FLO - 0.05) / 2, z), (0.26, FLO - 0.05, 0.26), b.jit(0.06), strip="rubble", chamfer=0.03)
    b.box((0, 0.14, PORCH + 0.16), (1.24, 0.13, 0.32), b.jit(0.05), strip="course", chamfer=0.03, sub=0)
    b.box((0, 0.05, PORCH + 0.43), (1.36, 0.1, 0.32), b.jit(0.05), strip="course", chamfer=0.03, sub=2)
    # water butt at the corner: staves, two hoops, dark water
    bx, bz = 2.25, 2.2
    segs = 14 if lod == 0 else 10 if lod == 1 else 7
    b.lathe(bx, bz, [(0.185, 0.03), (0.215, 0.2), (0.225, 0.33), (0.21, 0.5), (0.195, 0.58)], "plank", lin("#7a5232") / lin("#a0704c") * 1.1, segs=segs, sub=1)
    b.disc(bx, 0.55, bz, 0.19, "glass", 0.9, segs=segs)
    if lod < 2:
        for y, r in ((0.13, 0.208), (0.47, 0.219)):
            b.ring(bx, bz, r, r, y - 0.018, y + 0.018, "iron", segs=segs)
    # broom by the door
    if lod < 2:
        b.beam((0.68, FLO + 0.02, HZ + 0.18), (0.66, FLO + 1.08, HZ + 0.07), 0.028, 0.028, lin("#7a5a3a") / lin("#a0704c"), strip="plank", chamfer=0, caps=False)
        b.lathe(0.69, HZ + 0.19, [(0.11, FLO), (0.07, FLO + 0.2), (0.02, FLO + 0.3)], "canvas", paint("#c29a58") * 0.9, segs=7)


def chimney(b):
    """A tapered stack of field stones on the west gable; the top comes with tier 2."""
    lod = b.lod
    cx, cz = -HX - 0.27, -0.5

    def half(y):
        if y <= 2.3:
            t = y / 2.3
            return 0.33 - 0.07 * t, 0.57 - 0.1 * t
        if y <= 2.75:
            t = (y - 2.3) / 0.45
            return 0.26 - 0.08 * t, 0.47 - 0.22 * t
        t = min(1.0, (y - 2.75) / 1.95)
        return 0.18 - 0.025 * t, 0.25 - 0.035 * t

    def stack(y_from, y_to):
        step = 0.2 if lod == 0 else 0.4 if lod == 1 else 0.9
        y = y_from
        course = 0
        while y < y_to - 0.01:
            y1 = min(y + step, y_to)
            (ax0, az0), (ax1, az1) = half(y), half(y1)
            jx, jz = (b.rand(-0.007, 0.007), b.rand(-0.007, 0.007)) if lod == 0 else (0, 0)
            sub_off = b.rand()
            for face_i in range(4):
                corners0 = [(-ax0, -az0), (ax0, -az0), (ax0, az0), (-ax0, az0)]
                corners1 = [(-ax1, -az1), (ax1, -az1), (ax1, az1), (-ax1, az1)]
                a0, c0 = corners0[face_i], corners0[(face_i + 1) % 4]
                a1, c1 = corners1[face_i], corners1[(face_i + 1) % 4]
                pts = [(cx + c0[0] + jx, y, cz + c0[1] + jz), (cx + a0[0] + jx, y, cz + a0[1] + jz), (cx + a1[0] + jx, y1, cz + a1[1] + jz), (cx + c1[0] + jx, y1, cz + c1[1] + jz)]
                v0, v1 = (0.0, 1.0) if course % 2 == 0 else (1.0, 0.0)
                frac = min(1.0, (y1 - y) / 0.5)
                b.quad(pts, "rubble", b.jit(0.04), v0=v0 * frac + (1 - frac) * 0.3 if v0 else 0.0, v1=frac if v1 else 0.0, u0=sub_off + face_i * 0.23,
                       tint_low=DAMP_TINT if y < 0.01 else None)
            if lod == 0:  # stones standing proud, so the edges are not ruled lines
                for _ in range(2):
                    face_i = b.rng.randrange(4)
                    yy = b.rand(y + 0.05, y1 - 0.05)
                    hx_, hz_ = half(yy)
                    along = b.rand(-0.6, 0.6)
                    size = (b.rand(0.16, 0.26), b.rand(0.1, 0.16), 0.05)
                    if face_i == 0:
                        b.box((cx + along * hx_, yy, cz - hz_), size, b.jit(0.05), strip="rubble", chamfer=0.022)
                    elif face_i == 2:
                        b.box((cx + along * hx_, yy, cz + hz_), size, b.jit(0.05), strip="rubble", chamfer=0.022)
                    else:
                        sx = 1 if face_i == 1 else -1
                        b.box((cx + sx * hx_, yy, cz + along * hz_), (size[2], size[1], size[0]), b.jit(0.05), strip="rubble", chamfer=0.022)
            y = y1
            course += 1

    b.at("body", "1+")
    b.ao = 0.45
    stack(0.0, 3.96)
    if lod < 2:  # shoulder stones where the stack narrows
        b.box((cx, 2.34, cz), (0.6, 0.09, 1.02), 0.92, strip="course", chamfer=0.03, sub=1)
    b.at("body", "2+")
    stack(3.96, 4.68)
    ax, az = half(4.68)
    b.box((cx, 4.72, cz), (ax * 2 + 0.14, 0.08, az * 2 + 0.16), 0.85, strip="course", chamfer=0.025, sub=2)
    for dz in (-0.12, 0.12):
        b.lathe(cx, cz + dz, [(0.075, 4.76), (0.062, 4.9), (0.07, 4.99), (0.045, 4.99)], "paint", paint("#a8573a"), segs=10 if lod == 0 else 6)
    b.at("body", "1-2")  # loose stones on the unfinished top, two rocks at the foot
    for k in range(6 if lod < 2 else 3):
        a = k / 6 * 2 * math.pi + 0.3
        b.box((cx + math.cos(a) * 0.1, 4.03 + (k % 3) * 0.08, cz + math.sin(a) * 0.12), (0.2, 0.13, 0.17), b.jit(0.1), strip="rubble", ry=a, chamfer=0.04)
    for sd in (-1, 1):
        b.box((cx + sd * 0.42, 0.08, cz + sd * 0.2), (0.3, 0.2, 0.26), b.jit(0.1), strip="rubble", ry=b.rand(0, 3), chamfer=0.06)
    b.ao = 1.0


def roof_rows(b, sd, x_span, z_from, z_to, rows, y_at, thick=0.03, x_cut=None, segs=None, moss=None):
    """Courses of shingles from z_from (high) to z_to (low) on the side sd; each course steps over the next."""
    lod = b.lod
    segs = segs or (12 if lod == 0 else 6 if lod == 1 else 2)
    for r in range(rows):
        za = z_from + (z_to - z_from) * r / rows
        zb = z_from + (z_to - z_from) * (r + 1) / rows
        zb_over = zb + (z_to - z_from) / rows * 0.12
        x0, x1 = x_span
        if x_cut:
            x0, x1 = x_cut(sd * (za + zb) / 2, x0, x1)
        if x1 - x0 < 0.05:
            continue
        sub = b.rng.randrange(4)
        u0 = b.rand()
        lift = b.rand(0.0, 0.008) if lod == 0 else 0.0
        tint = b.jit(0.05)
        for k in range(segs):
            xa, xb = x0 + (x1 - x0) * k / segs, x0 + (x1 - x0) * (k + 1) / segs
            ya, yb = y_at(za) + 0.006 + lift, y_at(zb_over) + thick + lift
            pts = [(xa, yb, sd * zb_over), (xb, yb, sd * zb_over), (xb, ya, sd * za), (xa, ya, sd * za)]
            if sd < 0:
                pts = [pts[1], pts[0], pts[3], pts[2]]
            face_tint = tint
            if moss:  # per corner, so the green fades instead of stepping from one piece to the next
                corner = [(xa, zb_over), (xb, zb_over), (xb, za), (xa, za)]
                if sd < 0:
                    corner = [corner[1], corner[0], corner[3], corner[2]]
                face_tint = np.array([tint * (1 + (MOSS_TINT - 1) * moss(cx_, sd * cz_)) for cx_, cz_ in corner])
            b.quad(pts, "shingle", face_tint, sub, ulen=xb - xa, u0=u0 + (xa - x0) / UNITS if sd > 0 else u0 + (x1 - xb) / UNITS)
            if lod < 2:  # the butt ends
                yl = y_at(zb_over) + 0.004
                pts = [(xa, yl, sd * zb_over), (xb, yl, sd * zb_over), (xb, yb, sd * zb_over), (xa, yb, sd * zb_over)]
                if sd < 0:
                    pts = [pts[1], pts[0], pts[3], pts[2]]
                b.quad(pts, "shingle", tint * 0.55, sub, ulen=xb - xa, v0=0.0, v1=0.07, u0=u0 + (xa - x0) / UNITS if sd > 0 else u0 + (x1 - xb) / UNITS)


def build_roof(b):
    lod = b.lod
    b.at("roof", "1+", sag=True)

    def cut(z, x0, x1):
        if abs(z - TZ) < TR + 0.06:  # round the tower
            x1 = min(x1, TX - math.sqrt((TR + 0.06) ** 2 - (z - TZ) ** 2))
        if -1.02 < z < 0.02:  # the chimney comes up through the west eave
            x0 = max(x0, -HX + 0.02)
        return x0, x1

    def moss(x, z):
        """0..1: by the chimney foot, in the nooks of the dormers, and along the eaves."""
        amount = max(0.0, 1.0 - math.hypot(x + 2.6, z + 0.45) / 1.15)
        if z > 0:
            for dx in (-1.3, 1.3):
                amount = max(amount, 0.85 * (1.0 - math.hypot((x - dx) * 0.9, (z - 0.42) * 1.6) / 0.8))
                amount = max(amount, 0.7 * (1.0 - math.hypot((abs(x - dx) - 0.56) * 2.2, (z - 0.85) * 1.1) / 0.6))
        edge = (EF if z > 0 else EB) - abs(z)
        ripple = 0.5 + 0.5 * math.sin(x * 3.1 + z * 1.7) * math.sin(x * 1.3 - 2.0)
        amount = max(amount, (0.2 + 0.45 * ripple) * max(0.0, 1.0 - edge / 0.55))
        return min(1.0, max(0.0, amount))

    for sd, run in ((1, EF), (-1, EB)):
        rows = 14 if lod < 2 else 7
        roof_rows(b, sd, (-RL, RL), 0.03, run, rows, roof_y, x_cut=cut, moss=moss)
        # boards under the shingles, seen from the rooms when the roof is lifted
        segs = 8 if lod < 2 else 2
        for k in range(segs):
            xa, xb = -RL + 2 * RL * k / segs, -RL + 2 * RL * (k + 1) / segs
            for za, zb in ((0.0, HZ), (HZ, run)):
                pts = [(xa, roof_y(za) - 0.03, sd * za), (xb, roof_y(za) - 0.03, sd * za), (xb, roof_y(zb) - 0.03, sd * zb), (xa, roof_y(zb) - 0.03, sd * zb)]
                if sd < 0:
                    pts = [pts[1], pts[0], pts[3], pts[2]]
                b.quad(pts, "plank", lin("#3e2a1b") / lin("#a0704c") * 1.3, sub=k % 3)
        # fascia and barge boards
        for k in range(segs):
            xa, xb = -RL - 0.02 + (2 * RL + 0.04) * k / segs, -RL - 0.02 + (2 * RL + 0.04) * (k + 1) / segs
            b.beam((xa, roof_y(run) - 0.02, sd * (run + 0.01)), (xb, roof_y(run) - 0.02, sd * (run + 0.01)), 0.04, 0.13, dark(b), caps=k in (0, segs - 1), chamfer=0.012)
        for x in (-RL - 0.02, RL + 0.02):
            if x > 0 and sd < 0:
                continue  # the tower stands in this corner
            pieces = [(0.0, HZ), (HZ, run + 0.03)]
            for za, zb in pieces:
                b.beam((x, roof_y(za) + 0.0, sd * za), (x, roof_y(zb) + 0.0, sd * zb), 0.07, 0.2, dark(b), caps=False, chamfer=0.018)
        if lod == 0:  # rafter tails under the eaves
            for k in range(13):
                x = -RL + 0.25 + (2 * RL - 0.5) * k / 12
                if sd < 0 and in_tower(x, -HZ - 0.1, 0.1):
                    continue
                b.beam((x, roof_y(HZ - 0.1) - 0.1, sd * (HZ - 0.1)), (x, roof_y(run - 0.03) - 0.09, sd * (run - 0.03)), 0.06, 0.09, dark(b), chamfer=0.012)
    # ridge: a log with saddle boards
    segs = 12 if lod == 0 else 6 if lod == 1 else 2
    for k in range(segs):
        xa, xb = -RL - 0.06 + (2 * RL + 0.12) * k / segs, -RL - 0.06 + (2 * RL + 0.12) * (k + 1) / segs
        b.beam((xa, APEX + 0.045, 0), (xb, APEX + 0.045, 0), 0.15, 0.13, lin("#4b3220") / lin("#4d3221"), caps=k in (0, segs - 1), chamfer=0.04)
    if lod == 0:  # single shingles that have lifted or slipped
        for _ in range(46):
            sd = b.rng.choice((1, -1))
            x, z = b.rand(-RL + 0.2, RL - 0.2), b.rand(0.25, (EF if sd > 0 else EB) - 0.1)
            if in_tower(x, sd * z, 0.25) or (x < -HX + 0.3 and -1.2 < sd * z < 0.2):
                continue
            w = b.rand(0.16, 0.22)
            y = roof_y(z) + 0.045
            dz = 0.13
            pts = [(x - w / 2, roof_y(z + dz) + 0.06 + b.rand(0, 0.02), sd * (z + dz)), (x + w / 2, roof_y(z + dz) + 0.06 + b.rand(0, 0.02), sd * (z + dz)), (x + w / 2, y, sd * (z - dz)), (x - w / 2, y, sd * (z - dz))]
            if sd < 0:
                pts = [pts[1], pts[0], pts[3], pts[2]]
            b.quad(pts, "shingle", b.jit(0.12), b.rng.randrange(4), ulen=w)
    if lod < 2:  # moss cushions in the same places
        spots = [(-2.38, -0.95), (-2.3, 0.05), (-2.45, 0.32), (-2.2, -1.25), (-2.05, 0.2), (2.6, 1.95), (-0.3, 2.0), (-2.2, 2.02), (1.1, 2.05), (-1.4, -2.1), (0.2, -2.12)]
        for x, z in spots:
            for _ in range(2 if lod == 0 else 1):
                px, pz = x + b.rand(-0.1, 0.1), z + b.rand(-0.06, 0.06)
                b.blob((px, roof_y(pz) + 0.03, pz), b.rand(0.045, 0.075), paint("#5f6c34") * 0.82 * b.jit(0.12), (1.5, 0.28, 1.2))
    # fresh boards over two leaks until tier 3
    b.at("roof", "1-2", sag=True)
    for sd, x0, x1, z0, z1 in ((1, 0.4, 1.2, 0.55, 1.05), (-1, -1.6, -0.8, 1.05, 1.6)):
        n = 4 if lod < 2 else 1
        for k in range(n):
            xa, xb = x0 + (x1 - x0) * k / n + 0.014, x0 + (x1 - x0) * (k + 1) / n - 0.014
            b.beam(((xa + xb) / 2, roof_y(z0) + 0.055, sd * z0), ((xa + xb) / 2, roof_y(z1) + 0.055, sd * z1), xb - xa, 0.025, 0.92 * b.jit(0.07), strip="plank", chamfer=0.004, sub=k % 3)
    dormers(b)


def dormers(b):
    lod = b.lod
    b.at("roof", "2+", sag=True)
    zf, wd, hh, pitch = 1.12, 0.84, 0.56, 0.62
    yb = roof_y(zf)
    yr = yb + hh
    z_back = (APEX - yr) / SLOPE
    ridge_y = yr + (wd / 2 + 0.12) * math.tan(pitch)
    frame = lin("#3a281b") / lin("#4d3221")
    for dx in (-1.3, 1.3):
        tint = b.jit(0.03)
        # front wall with its window
        b.quad([(dx - wd / 2, yb - 0.05, zf), (dx + wd / 2, yb - 0.05, zf), (dx + wd / 2, yr, zf), (dx - wd / 2, yr, zf)], "plaster", tint)
        gable_top = yr + (wd / 2) * math.tan(pitch)
        b.poly([(dx - wd / 2, yr, zf), (dx + wd / 2, yr, zf), (dx, gable_top, zf)], [(0.1, b.vmap("plaster", 0, 0.1)), (0.1 + wd / UNITS, b.vmap("plaster", 0, 0.1)), (0.1 + wd / 2 / UNITS, b.vmap("plaster", 0, 0.9))], tint)
        # cheeks, tucked into the roof
        for sd in (-1, 1):
            x = dx + sd * (wd / 2)
            pts = [(x, yb - 0.05, zf), (x, yr, z_back), (x, yr, zf)]
            if sd < 0:
                pts = pts[::-1]
            b.poly(pts, [(0.2, b.vmap("plaster", 0, 0.05)), (0.2 + (zf - z_back) / UNITS, b.vmap("plaster", 0, 0.95)), (0.2, b.vmap("plaster", 0, 0.95))] if sd > 0 else [(0.2, b.vmap("plaster", 0, 0.95)), (0.2 + (zf - z_back) / UNITS, b.vmap("plaster", 0, 0.95)), (0.2, b.vmap("plaster", 0, 0.05))], tint * 0.94)
            b.beam((x, yb - 0.04, zf + 0.01), (x, yr + 0.02, zf + 0.01), 0.07, 0.1, dark(b), up=(0, 0, 1), caps=False)
        b.beam((dx - wd / 2 - 0.03, yr, zf + 0.012), (dx + wd / 2 + 0.03, yr, zf + 0.012), 0.1, 0.07, dark(b), caps=False)
        b.beam((dx - wd / 2 - 0.03, yb + 0.03, zf + 0.012), (dx + wd / 2 + 0.03, yb + 0.03, zf + 0.012), 0.1, 0.07, dark(b), caps=False)
        wy = yb + hh / 2 + 0.02
        b.quad([(dx - 0.19, wy - 0.15, zf + 0.012), (dx + 0.19, wy - 0.15, zf + 0.012), (dx + 0.19, wy + 0.15, zf + 0.012), (dx - 0.19, wy + 0.15, zf + 0.012)], "glass", 1.0, ulen=0.9)
        if lod < 2:
            for ox in (-0.21, 0.21):
                b.beam((dx + ox, wy - 0.18, zf + 0.03), (dx + ox, wy + 0.18, zf + 0.03), 0.04, 0.05, frame, up=(0, 0, 1), caps=False, chamfer=0.006)
            for oy in (-0.17, 0.17):
                b.beam((dx - 0.23, wy + oy, zf + 0.03), (dx + 0.23, wy + oy, zf + 0.03), 0.05, 0.04, frame, caps=False, chamfer=0.006)
            b.beam((dx, wy - 0.15, zf + 0.03), (dx, wy + 0.15, zf + 0.03), 0.02, 0.03, frame, up=(0, 0, 1), caps=False, chamfer=0)
        # little roof: two planes from the ridge down to the eaves, running back into the main roof
        half = wd / 2 + 0.12
        for sd in (-1, 1):
            rows = 3 if lod < 2 else 1
            for r in range(rows):
                t0, t1 = r / rows, (r + 1) / rows + (0.1 if r < rows - 1 else 0.0)
                def edge(t, z_front, lift):
                    x = dx + sd * half * t
                    y = ridge_y - half * math.tan(pitch) * t + lift
                    z_b = max(0.02, (APEX - (y - lift) + 0.05) / SLOPE)
                    return (x, y, z_front), (x, y, z_b)
                (f0, k0), (f1, k1) = edge(t0, zf + 0.12, 0.012), edge(min(t1, 1.0), zf + 0.12, 0.04)
                pts = [f1, k1, k0, f0] if sd > 0 else [k1, f1, f0, k0]
                b.quad(pts, "shingle", b.jit(0.06), b.rng.randrange(4), ulen=zf + 0.12 - k0[2])
            # barge board on the front edge
            b.beam((dx, ridge_y + 0.0, zf + 0.13), (dx + sd * half, ridge_y - half * math.tan(pitch), zf + 0.13), 0.04, 0.09, dark(b), up=(0, 0, 1), caps=False, chamfer=0.01)
        b.beam((dx, ridge_y + 0.03, zf + 0.16), (dx, ridge_y + 0.03, 0.05), 0.07, 0.07, lin("#4b3220") / lin("#4d3221"), caps=True, chamfer=0.02)
        if lod < 2:  # moss in the valleys beside the dormer
            for sd in (-1, 1):
                for zz in (0.62, 0.92):
                    b.blob((dx + sd * (wd / 2 + 0.1), roof_y(zz) + 0.035, zz + b.rand(-0.05, 0.05)), b.rand(0.045, 0.07), paint("#5f6c34") * 0.82 * b.jit(0.12), (1.2, 0.3, 1.5))


def build_tower(b):
    lod = b.lod
    ring_r, ch = TR - 0.12, 0.2
    ops = [(0.0, 1.0, 1.72, 0.17), (2.35, 3.4, 3.95, 0.15), (1.75, 4.05, 4.55, 0.14), (4.4, 2.95, 3.55, 0.15), (5.5, 1.0, 1.7, 0.15)]
    segs = 28 if lod == 0 else 20 if lod == 1 else 12

    def opening_at(a, y):
        for o in ops:
            d = math.atan2(math.sin(a - o[0]), math.cos(a - o[0]))
            if abs(d) < o[3] and o[1] - 0.03 < y < o[2] + 0.03:
                return True
        return False

    course_step = ch if lod < 2 else ch * 2
    y = 0.0
    index = 0
    while y < TH - 0.01:
        y1 = min(y + course_step, TH)
        yc = (y + y1) / 2
        band = ("roof", "3+") if yc > 2.9 else ("roof", "1+") if yc > WT + 0.15 else ("body", "1+")
        b.at(*band)
        wobble = b.rand(-0.012, 0.012) if lod == 0 else 0.0
        offset = (index % 2) * math.pi / segs

        def skip(a, yc=yc):
            x, z = TX + math.cos(a) * ring_r, TZ + math.sin(a) * ring_r
            if in_hall(x, z, 0.02) and yc < roof_y(z) - 0.06:
                return True
            return opening_at(a, yc)

        # openings need their own cuts: add segment edges at the jambs
        edges = sorted(set([offset + 2 * math.pi * k / segs for k in range(segs)] + [o[0] + sgn * o[3] + (2 * math.pi if o[0] + sgn * o[3] < offset else 0) for o in ops if o[1] - 0.03 < yc < o[2] + 0.03 for sgn in (-1, 1)]))
        edges.append(edges[0] + 2 * math.pi)
        u_off = b.rand()
        tint = b.jit(0.05)
        sub = index % 3
        for ea, eb in zip(edges[:-1], edges[1:]):
            if eb - ea < 1e-4 or skip((ea + eb) / 2):
                continue
            foot = DAMP_TINT * tint if y < 0.01 else (1 + DAMP_TINT) / 2 * tint if y < course_step + 0.01 else None
            b.ring(TX, TZ, ring_r + 0.12 + wobble, ring_r + 0.12 + wobble, y, y1, "course", sub, tint, a0=ea, a1=eb, segs=1, u_off=u_off, tint_low=foot)
            if yc < 2.9 or lod == 0:  # the inside is seen when the roof is lifted
                b.ring(TX, TZ, ring_r - 0.1, ring_r - 0.1, y, y1, "course", sub, tint * 0.8, a0=ea, a1=eb, segs=1, inward=True, u_off=u_off)
        y = y1
        index += 1
    # top of the stub (tiers 1-2 see it under the canvas), and the cut where the roof lifts
    b.at("roof", "1+")
    b.ring(TX, TZ, ring_r + 0.12, ring_r - 0.1, 2.9, 2.9001, "course", 1, 0.8, segs=segs, v0=0.2, v1=0.6)
    # window dressings: sill, lintel, mullions, glass, reveals
    frame = lin("#3a281b") / lin("#4d3221")
    for a, y0, y1, half in ops:
        up = (y0 + y1) / 2 > WT
        b.at("roof", "3+") if up else b.at("body", "1+")
        r_out = ring_r + 0.14
        w = 2 * math.sin(half) * ring_r
        ca, sa = math.cos(a), math.sin(a)
        tangent = np.array([-sa, 0.0, ca])
        centre = np.array([TX + ca * (ring_r + 0.02), 0.0, TZ + sa * (ring_r + 0.02)])
        l, r = centre + tangent * w / 2, centre - tangent * w / 2
        b.quad([l + (0, y0, 0), r + (0, y0, 0), r + (0, y1, 0), l + (0, y1, 0)], "glass", 1.0, ulen=w * 2.2)
        out = np.array([ca, 0.0, sa])
        b.beam(centre + out * 0.09 - tangent * (w / 2 + 0.09) + (0, y1 + 0.08, 0), centre + out * 0.09 + tangent * (w / 2 + 0.09) + (0, y1 + 0.08, 0), 0.2, 0.14, 1.12, strip="course", chamfer=0.03, sub=0)
        b.beam(centre + out * 0.1 - tangent * (w / 2 + 0.07) + (0, y0 - 0.05, 0), centre + out * 0.1 + tangent * (w / 2 + 0.07) + (0, y0 - 0.05, 0), 0.24, 0.09, 1.12, strip="course", chamfer=0.025, sub=2)
        if lod < 2:
            b.beam(centre + out * 0.02 + (0, y0, 0), centre + out * 0.02 + (0, y1, 0), 0.03, 0.04, frame, up=out, caps=False, chamfer=0)
            b.beam(centre + out * 0.02 - tangent * w / 2 + (0, (y0 + y1) / 2 + 0.06, 0), centre + out * 0.02 + tangent * w / 2 + (0, (y0 + y1) / 2 + 0.06, 0), 0.04, 0.03, frame, caps=False, chamfer=0)
            for sgn in (-1, 1):  # jambs
                p_in = centre + tangent * sgn * w / 2
                p_out = np.array([TX + math.cos(a + sgn * half) * (r_out - 0.02), 0.0, TZ + math.sin(a + sgn * half) * (r_out - 0.02)])
                pts = [p_out + (0, y0, 0), p_in + (0, y0, 0), p_in + (0, y1, 0), p_out + (0, y1, 0)]
                if sgn > 0:
                    pts = pts[::-1]
                b.quad(pts, "course", 0.8, sub=1)
    # ceiling ring of the lower room
    b.at("roof", "1+")
    b.disc(TX, WT + 0.11, TZ, ring_r - 0.1, "plank", lin("#6b4a30") / lin("#a0704c"), segs=segs, up=True)
    b.disc(TX, WT + 0.05, TZ, ring_r - 0.1, "plank", lin("#6b4a30") / lin("#a0704c") * 0.8, segs=segs, up=False)
    # ---- tier 3: eave ring, the bent slate cone, a crescent on top
    b.at("roof", "3+")
    cb, chh, br = TH, 2.75, TR + 0.3
    b.ring(TX, TZ, ring_r + 0.1, br, cb - 0.12, cb - 0.02, "timber", segs=segs, tint=1.0)
    b.ring(TX, TZ, br, br, cb - 0.02, cb + 0.05, "timber", segs=segs, tint=0.9)
    b.disc(TX, cb - 0.121, TZ, br, "plank", lin("#3e2a1b") / lin("#a0704c") * 1.2, segs=segs, up=False)
    if lod == 0:  # brackets under the eave
        for k in range(12):
            a = 2 * math.pi * k / 12
            b.beam((TX + math.cos(a) * (ring_r + 0.13), cb - 0.42, TZ + math.sin(a) * (ring_r + 0.13)), (TX + math.cos(a) * (br - 0.05), cb - 0.13, TZ + math.sin(a) * (br - 0.05)), 0.07, 0.08, dark(b), chamfer=0.012)

    def axis(t):
        return TX + 0.38 * t ** 3, cb + chh * t, TZ - 0.06 * t * t

    rows = 17 if lod == 0 else 9 if lod == 1 else 5
    for r in range(rows):
        t0, t1 = r / rows, (r + 1) / rows
        t1o = min(1.0, t1 + 0.012)
        rad0 = br * (1 - t0) * (1 - 0.08 * t0) + 0.045 + (0.02 if r == 0 else 0.0)
        rad1 = br * (1 - t1o) * (1 - 0.08 * t1o) + 0.012
        (x0, y0, z0), (x1, y1, z1) = axis(t0), axis(t1o)
        n = max(6, round(2 * math.pi * rad0 / 0.2)) if lod < 2 else 8
        u_off = b.rand()
        sub = r % 3
        tint = b.jit(0.07)
        for k in range(n):
            a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
            pts, normals = [], []
            for ang, rad, (cx, cy, cz) in ((a1, rad0, (x0, y0, z0)), (a0, rad0, (x0, y0, z0)), (a0, rad1, (x1, y1, z1)), (a1, rad1, (x1, y1, z1))):
                pts.append((cx + math.cos(ang) * rad, cy, cz + math.sin(ang) * rad))
                nn = np.array([math.cos(ang), 0.45, math.sin(ang)])
                normals.append(nn / np.linalg.norm(nn))
            rm = (rad0 + rad1) / 2
            ua, ub = u_off + a0 * rm / UNITS, u_off + a1 * rm / UNITS
            va, vb = b.vmap("slate", sub, 0.0), b.vmap("slate", sub, 1.0)
            b.poly(pts, [(ub, va), (ua, va), (ua, vb), (ub, vb)], tint, normals)
    fx, fy, fz = axis(1.0)
    b.beam((fx, fy - 0.05, fz), (fx, fy + 0.5, fz), 0.03, 0.03, 1.0, strip="iron", chamfer=0, caps=False)
    gold = paint("#d8a63c")
    arcs = 9 if lod == 0 else 5
    for k in range(arcs):  # crescent
        a0, a1 = 0.9 + 4.2 * k / arcs, 0.9 + 4.2 * (k + 1) / arcs
        thick = 0.014 + 0.05 * math.sin(math.pi * (k + 0.5) / arcs)  # widest in the middle of the arc, in the plane of the moon
        b.beam((fx + math.cos(a0) * 0.11, fy + 0.6 + math.sin(a0) * 0.11, fz), (fx + math.cos(a1) * 0.11, fy + 0.6 + math.sin(a1) * 0.11, fz), thick, 0.035, gold, strip="paint", up=(0, 0, 1), chamfer=0, caps=k in (0, arcs - 1))
    b.blob((fx + 0.02, fy + 0.84, fz), 0.03, gold)
    # ---- tiers 1-2: canvas over the stub, tied down with ropes and stones
    b.at("roof", "1-3")
    rr, base = TR + 0.14, 2.65
    n = 14 if lod == 0 else 10 if lod == 1 else 7
    canvas = paint("#8a8f7a") * 1.05
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        d0, d1 = (b.rand(-0.05, 0.05), b.rand(-0.05, 0.05)) if lod < 2 else (0, 0)
        sag0 = 0.06 * math.sin(k * 2.1)
        p0 = (TX + math.cos(a0) * rr, base + d0, TZ + math.sin(a0) * rr)
        p1 = (TX + math.cos(a1) * rr, base + d1 if k < n - 1 else base, TZ + math.sin(a1) * rr)
        mid0 = (TX + math.cos(a0) * rr * 0.5, base + 0.3 + sag0 * 0.3, TZ + math.sin(a0) * rr * 0.5)
        mid1 = (TX + math.cos(a1) * rr * 0.5, base + 0.3 + 0.06 * math.sin((k + 1) * 2.1) * 0.3, TZ + math.sin(a1) * rr * 0.5)
        apex = (TX, base + 0.58, TZ)
        tint = canvas * (0.9 + 0.12 * (k % 2)) * b.jit(0.04)
        b.quad([p1, p0, mid0, mid1], "canvas", tint)
        b.poly([mid1, mid0, apex], [(0.1, b.vmap("canvas", 0, 0.1)), (0.2, b.vmap("canvas", 0, 0.1)), (0.15, b.vmap("canvas", 0, 0.9))], tint)
    if lod < 2:
        for k in range(4):
            a = 2 * math.pi * k / 4 + 0.4
            edge = (TX + math.cos(a) * rr, base, TZ + math.sin(a) * rr)
            stone = (TX + math.cos(a) * (rr + 0.07), 2.9, TZ + math.sin(a) * (rr + 0.07))
            b.beam((TX, base + 0.58, TZ), edge, 0.014, 0.014, 0.9, strip="iron", chamfer=0, caps=False)
            b.beam(edge, stone, 0.014, 0.014, 0.9, strip="iron", chamfer=0, caps=False)
            b.box((stone[0], 2.93, stone[2]), (0.16, 0.11, 0.14), b.jit(0.1), strip="rubble", ry=a, chamfer=0.035)


def build_porch(b):
    lod = b.lod
    pz0, pz1, pw = HZ, PORCH, 1.55

    def py(z):
        return 1.98 - 0.36 * (z - pz0) / 1.05

    b.at("body", "2+")
    for x in (-1.48, -0.62, 0.62, 1.48):
        tp = py(pz1 - 0.06)
        b.beam((x, FLO, pz1 - 0.06), (x, tp, pz1 - 0.06), 0.1, 0.1, dark(b), up=(0, 0, 1), caps=False, chamfer=0.018)
        b.box((x, tp - 0.03, pz1 - 0.06), (0.15, 0.06, 0.15), dark(b), chamfer=0.012)
        if lod < 2:  # carved brace
            sx = 1 if x < 0 else -1
            b.beam((x, tp - 0.36, pz1 - 0.06), (x + sx * 0.24, tp - 0.06, pz1 - 0.06), 0.06, 0.07, dark(b), up=(0, 0, 1), chamfer=0.014)
            b.beam((x, tp - 0.3, pz1 - 0.06), (x, tp - 0.06, pz1 - 0.3), 0.06, 0.07, dark(b), up=(1, 0, 0), chamfer=0.014)
    b.beam((-pw - 0.08, py(pz1 - 0.06) + 0.03, pz1 - 0.06), (pw + 0.08, py(pz1 - 0.06) + 0.03, pz1 - 0.06), 0.1, 0.09, dark(b), chamfer=0.018)
    for a, c in ((-1.48, -0.62), (0.62, 1.48)):
        b.beam((a, FLO + 0.55, pz1 - 0.06), (c, FLO + 0.55, pz1 - 0.06), 0.06, 0.05, dark(b), caps=False)
        b.beam((a, FLO + 0.1, pz1 - 0.06), (c, FLO + 0.1, pz1 - 0.06), 0.05, 0.04, dark(b), caps=False)
        if lod < 2:
            n = 7 if lod == 0 else 4
            for k in range(n):
                x = a + 0.1 + (c - a - 0.2) * k / (n - 1)
                b.beam((x, FLO + 0.12, pz1 - 0.06), (x, FLO + 0.53, pz1 - 0.06), 0.035, 0.035, 1.0, strip="plank", up=(0, 0, 1), caps=False, chamfer=0.006)
        else:
            b.quad([(a, FLO + 0.1, pz1 - 0.06), (c, FLO + 0.1, pz1 - 0.06), (c, FLO + 0.55, pz1 - 0.06), (a, FLO + 0.55, pz1 - 0.06)], "plank", 0.9)
    run = pz1 + 0.22 - pz0

    def porch_y(z):
        return 1.98 - 0.36 * (z - pz0) / 1.05 * 1.0

    roof_rows(b, 1, (-pw - 0.15, pw + 0.15), pz0 + 0.0, pz0 + run, 5 if lod < 2 else 2, lambda z: porch_y(z) + 0.0, segs=6 if lod == 0 else 3 if lod == 1 else 1)
    b.quad([(-pw - 0.15, porch_y(pz0) - 0.03, pz0), (pw + 0.15, porch_y(pz0) - 0.03, pz0), (pw + 0.15, porch_y(pz0 + run) - 0.03, pz0 + run), (-pw - 0.15, porch_y(pz0 + run) - 0.03, pz0 + run)], "plank", lin("#3e2a1b") / lin("#a0704c") * 1.3)
    b.beam((-pw - 0.17, porch_y(pz0 + run) - 0.03, pz0 + run + 0.01), (pw + 0.17, porch_y(pz0 + run) - 0.03, pz0 + run + 0.01), 0.035, 0.11, dark(b), chamfer=0.01)
    if lod < 2:
        for x in (-pw - 0.15, pw + 0.15):
            b.beam((x, porch_y(pz0) - 0.01, pz0), (x, porch_y(pz0 + run) - 0.01, pz0 + run), 0.05, 0.12, dark(b), chamfer=0.012)
        for x in (-1.48, -0.62, 0.62, 1.48):  # rafters
            b.beam((x, porch_y(pz0) - 0.07, pz0 + 0.02), (x, porch_y(pz0 + run - 0.05) - 0.07, pz0 + run - 0.05), 0.05, 0.07, dark(b), caps=False)
    # bench against the wall
    b.box((-1.0, FLO + 0.27, 2.12), (0.82, 0.05, 0.3), 1.0, strip="plank", chamfer=0.01)
    b.box((-1.0, FLO + 0.5, 1.97), (0.82, 0.2, 0.04), 1.0, strip="plank", chamfer=0.01)
    for x in (-1.36, -0.64):
        b.box((x, FLO + 0.135, 2.12), (0.05, 0.27, 0.26), dark(b), chamfer=0.008)
    # iron arm and cage of the lantern (the lamp itself is the page's)
    if lod < 2:
        b.beam((-0.74, 1.62, HZ + 0.02), (-0.74, 1.62, HZ + 0.32), 0.03, 0.03, 1.0, strip="iron", chamfer=0)
        b.lathe(-0.74, HZ + 0.3, [(0.085, 1.53), (0.02, 1.6)], "iron", 1.0, segs=4)
        for ox, oz in ((-0.05, -0.05), (0.05, -0.05), (-0.05, 0.05), (0.05, 0.05)):
            b.beam((-0.74 + ox, 1.36, HZ + 0.3 + oz), (-0.74 + ox, 1.52, HZ + 0.3 + oz), 0.008, 0.008, 1.0, strip="iron", chamfer=0, caps=False)
    # eave brackets on the front posts of the hall
    b.at("body", "1+")
    if lod < 2:
        for x in (-2.6, -1.3, 1.3, 2.6):
            for sd, eave in ((1, EF), (-1, EB)):
                if sd < 0 and in_tower(x, -HZ, 0.5):
                    continue
                z = sd * (HZ + 0.07)
                b.beam((x, WT - 0.42, z), (x, WT - 0.1, sd * (eave - 0.08)), 0.07, 0.08, dark(b), up=(1, 0, 0), chamfer=0.014)
                b.beam((x, WT - 0.1, z), (x, WT - 0.12, sd * (eave - 0.05)), 0.07, 0.07, dark(b), up=(1, 0, 0), chamfer=0.014)
    # ---- tiers 1-2: stool, bucket and the sign post
    b.at("body", "1-2")
    b.box((-1.0, FLO + 0.275, 2.12), (0.34, 0.04, 0.34), 1.0, strip="plank", chamfer=0.01)
    for ox, oz in ((-0.13, -0.11), (0.13, -0.11), (0, 0.13)):
        b.beam((-1.0 + ox * 1.15, FLO, 2.12 + oz * 1.15), (-1.0 + ox, FLO + 0.26, 2.12 + oz), 0.036, 0.036, dark(b), chamfer=0, caps=False)
    b.lathe(-0.5, 2.16, [(0.09, 0.01), (0.11, 0.23)], "paint", paint("#8a8f8a"), segs=10 if lod == 0 else 6)
    b.box((1.05, 0.8, 2.55), (0.09, 1.6, 0.09), dark(b), chamfer=0.014)
    b.box((1.05, 1.52, 2.67), (0.06, 0.06, 0.26), dark(b), chamfer=0.01)


def build_lean_to(b):
    lod = b.lod
    b.at("body", "4+")
    x0, x1, z0, z1 = HX, HX + 0.7, 0.0, 1.8
    brown = lin("#6b4a30") / lin("#4d3221")
    for z in (z0, z1):
        b.beam((x1, 0, z), (x1, 1.35, z), 0.07, 0.07, dark(b), up=(0, 0, 1), caps=False)
        b.beam((x0 + 0.03, 2.0, z), (x1, 1.35, z), 0.05, 0.06, brown, up=(0, 0, 1), caps=False)
    for y in (1.35, 0.38):
        b.beam((x1, y, z0), (x1, y, z1), 0.06, 0.06, dark(b), caps=False)
    b.beam((x0 + 0.03, 2.0, z0), (x0 + 0.03, 2.0, z1), 0.05, 0.06, brown, caps=False)
    if lod < 2:  # glazing bars
        for k in range(1, 4):
            z = z0 + (z1 - z0) * k / 4
            b.beam((x0 + 0.03, 2.0, z), (x1, 1.35, z), 0.03, 0.035, brown, up=(0, 0, 1), caps=False, chamfer=0)
            b.beam((x1, 0.38, z), (x1, 1.35, z), 0.03, 0.035, brown, up=(0, 0, 1), caps=False, chamfer=0)
        b.beam((x1, 0.86, z0), (x1, 0.86, z1), 0.03, 0.03, brown, caps=False, chamfer=0)
        b.beam((x0, 0.86, z1), (x1, 0.86, z1), 0.03, 0.03, brown, caps=False, chamfer=0)
        b.beam((x0 + 0.36, 1.68, z0), (x0 + 0.36, 1.68, z1), 0.03, 0.03, brown, caps=False, chamfer=0)
    # knee walls
    b.quad([(x1 + 0.03, 0, z1 + 0.03), (x1 + 0.03, 0, z0), (x1 + 0.03, 0.36, z0), (x1 + 0.03, 0.36, z1 + 0.03)], "plaster", 0.98)
    b.quad([(x0, 0, z1 + 0.03), (x1 + 0.03, 0, z1 + 0.03), (x1 + 0.03, 0.36, z1 + 0.03), (x0, 0.36, z1 + 0.03)], "plaster", 0.98)
    b.quad([(x1 - 0.03, 0, z0), (x1 - 0.03, 0, z1 - 0.03), (x1 - 0.03, 0.36, z1 - 0.03), (x1 - 0.03, 0.36, z0)], "plaster", 0.9)
    # shelves with potted herbs
    for y in (0.55, 0.95):
        b.box((x0 + 0.35, y, 0.9), (0.5, 0.03, 1.4), 1.0, strip="plank", chamfer=0.006)
        if lod < 2:
            for i in range(4):
                z = 0.25 + i * 0.43
                b.lathe(x0 + 0.35, z, [(0.045, y + 0.03), (0.06, y + 0.15), (0.05, y + 0.15)], "paint", paint("#b0603a"), segs=8 if lod == 0 else 5)
                b.blob((x0 + 0.35, y + 0.22, z), 0.075, paint(LEAVES[i % 3]), (0.8, 1.3, 0.8))
    for z in (0.4, 0.9, 1.4):
        b.blob((x1 - 0.1, 1.33, z), 0.085, paint(LEAVES[1]), (0.9, 1.3, 0.9))
        if lod < 2:
            b.beam((x1 - 0.1, 1.4, z), (x1 - 0.1, 1.58, z), 0.008, 0.008, 1.0, strip="iron", chamfer=0, caps=False)


def build_balcony(b):
    lod = b.lod
    b.at("roof", "4+")
    rr = TR + 0.25
    boards = 32 if lod == 0 else 16 if lod == 1 else 8
    for k in range(boards):
        a0, a1 = 2 * math.pi * k / boards, 2 * math.pi * (k + 1) / boards
        am = (a0 + a1) / 2
        if in_hall(TX + math.cos(am) * (rr + 0.1), TZ + math.sin(am) * (rr + 0.1), -0.1) and 3.0 < roof_y(TZ + math.sin(am) * (rr + 0.1)) - 0.05:
            continue
        r0, r1 = rr - 0.15, rr + 0.15
        gap = 0.012 if lod == 0 else 0.0
        pts = [(TX + math.cos(a0 + gap) * r1, 3.02, TZ + math.sin(a0 + gap) * r1), (TX + math.cos(a0 + gap) * r0, 3.02, TZ + math.sin(a0 + gap) * r0),
               (TX + math.cos(a1 - gap) * r0, 3.02, TZ + math.sin(a1 - gap) * r0), (TX + math.cos(a1 - gap) * r1, 3.02, TZ + math.sin(a1 - gap) * r1)]
        b.quad(pts, "plank", b.jit(0.08), sub=k % 3)
        b.quad(pts[::-1], "plank", 0.6, sub=k % 3)
        outer = [(TX + math.cos(a0) * r1, 2.975, TZ + math.sin(a0) * r1), (TX + math.cos(a1) * r1, 2.975, TZ + math.sin(a1) * r1), (TX + math.cos(a1) * r1, 3.02, TZ + math.sin(a1) * r1), (TX + math.cos(a0) * r1, 3.02, TZ + math.sin(a0) * r1)]
        b.quad([outer[1], outer[0], outer[3], outer[2]], "timber", dark(b))
    if lod < 2:
        for k in range(16):
            a = 2 * math.pi * k / 16
            b.beam((TX + math.cos(a) * (TR - 0.02), 2.72, TZ + math.sin(a) * (TR - 0.02)), (TX + math.cos(a) * (rr + 0.1), 2.97, TZ + math.sin(a) * (rr + 0.1)), 0.06, 0.07, dark(b), chamfer=0.012)
    posts = []
    for k in range(28 if lod < 2 else 14):
        a = 2 * math.pi * k / (28 if lod < 2 else 14)
        x, z = TX + math.cos(a) * (TR + 0.38), TZ + math.sin(a) * (TR + 0.38)
        if in_hall(x, z, -0.2):
            continue
        posts.append((x, z))
    for x, z in posts:
        b.beam((x, 3.02, z), (x, 3.5, z), 0.05, 0.05, dark(b), caps=False, chamfer=0.008)
    limit = 0.5 if lod < 2 else 0.95
    for i, a in enumerate(posts):
        c = posts[(i + 1) % len(posts)]
        if math.hypot(c[0] - a[0], c[1] - a[1]) > limit:
            continue
        b.beam((a[0], 3.5, a[1]), (c[0], 3.5, c[1]), 0.06, 0.05, dark(b), caps=False, chamfer=0.01)
        if lod == 0:
            b.beam((a[0], 3.2, a[1]), (c[0], 3.2, c[1]), 0.03, 0.03, dark(b), caps=False, chamfer=0)


def build_witch(b):
    lod = b.lod
    b.at("body", "5+")
    v = b.vmap("paint", 0, 0.5)
    for i in range(12):  # bunting under the porch eave
        t = i / 11
        x, y, z = -1.4 + 2.8 * t, 1.6 - 0.13 * math.sin(math.pi * t), 2.66
        colour = paint(["#d84a33", "#e9c23f", "#5d8a3c", "#7a5ea8"][i % 4])
        for pts in ([(x - 0.05, y, z), (x + 0.05, y, z), (x, y - 0.1, z)], [(x + 0.05, y, z), (x - 0.05, y, z), (x, y - 0.1, z)]):
            b.poly(pts, [(0.1, v), (0.12, v), (0.11, v)], colour)
    if lod < 2:
        for i in range(11):
            ta, tb = i / 11, (i + 1) / 11
            b.beam((-1.45 + 2.9 * ta, 1.6 - 0.13 * math.sin(math.pi * ta), 2.66), (-1.45 + 2.9 * tb, 1.6 - 0.13 * math.sin(math.pi * tb), 2.66), 0.008, 0.008, 0.9, strip="iron", chamfer=0, caps=False)
    b.at("roof", "5+", sag=True)
    b.beam((-1.5, APEX, 0), (-1.5, APEX + 0.5, 0), 0.03, 0.03, 1.0, strip="iron", chamfer=0, caps=False)
    b.beam((-1.65, APEX + 0.56, 0), (-1.35, APEX + 0.56, 0), 0.012, 0.012, 1.0, strip="iron", chamfer=0)
    b.beam((-1.5, APEX + 0.56, -0.12), (-1.5, APEX + 0.56, 0.12), 0.012, 0.012, 1.0, strip="iron", chamfer=0)
    blossoms = ["#f4a6c2", "#ffffff", "#ffe9a8"]
    for x, z in ((-2.1, 0.85), (0.25, 0.7), (1.95, 0.8), (-0.45, 1.35), (2.15, 1.15)):
        for i in range(6 if lod == 0 else 3 if lod == 1 else 1):
            zz = z + b.rand(-0.12, 0.12)
            flower(b, (x + b.rand(-0.12, 0.12), roof_y(zz) + 0.055, zz), b.rand(0.036, 0.05) * (1.0 if lod == 0 else 1.4), paint(blossoms[i % 3]) * 1.05)
        if lod < 2:
            b.blob((x, roof_y(z) + 0.05, z), 0.07, paint("#5f6c34"), (1.6, 0.5, 1.4))


def build_proxy(b):
    """Closed, slightly inset volumes that stand in for the house in the shadow map."""
    def slab(points_xz, y0, y1, strip="paint"):
        n = len(points_xz)
        for i in range(n):
            (xa, za), (xb, zb) = points_xz[i], points_xz[(i + 1) % n]
            b.quad([(xb, y0, zb), (xa, y0, za), (xa, y1, za), (xb, y1, zb)], strip)
    m = 0.04
    b.at("body", "1+")
    hall = [(-HX + m, -HZ + m), (HX - m, -HZ + m), (HX - m, HZ - m), (-HX + m, HZ - m)]
    slab(hall, 0.0, WT)
    for x in (-HX + m, HX - m):  # gables
        pts = [(x, WT, -HZ + m), (x, WT, HZ - m), (x, APEX - 0.08, 0.0)]
        b.poly(pts if x > 0 else pts[::-1], [(0, 0.92), (0.1, 0.92), (0.05, 0.93)], 1.0)
    cx, cz = -HX - 0.27, -0.5
    slab([(cx - 0.24, cz - 0.42), (cx + 0.24, cz - 0.42), (cx + 0.24, cz + 0.42), (cx - 0.24, cz + 0.42)], 0.0, 2.5)
    slab([(cx - 0.14, cz - 0.2), (cx + 0.14, cz - 0.2), (cx + 0.14, cz + 0.2), (cx - 0.14, cz + 0.2)], 2.5, 3.96)
    b.ring(TX, TZ, TR - 0.03, TR - 0.03, 0.0, WT + 0.15, "paint", segs=12)
    b.box((2.25, 0.3, 2.2), (0.36, 0.56, 0.36), 1.0, strip="paint", chamfer=0)
    b.at("body", "2+")
    slab([(cx - 0.14, cz - 0.2), (cx + 0.14, cz - 0.2), (cx + 0.14, cz + 0.2), (cx - 0.14, cz + 0.2)], 3.96, 4.7)
    for x in (-1.48, -0.62, 0.62, 1.48):
        b.box((x, 1.1, PORCH - 0.06), (0.08, 1.6, 0.08), 1.0, strip="paint", chamfer=0)
    b.quad([(-1.7, 1.98, HZ), (-1.7, 1.63, PORCH + 0.2), (1.7, 1.63, PORCH + 0.2), (1.7, 1.98, HZ)], "paint")
    b.quad([(-1.7, 1.98, HZ), (1.7, 1.98, HZ), (1.7, 1.63, PORCH + 0.2), (-1.7, 1.63, PORCH + 0.2)], "paint")
    b.at("body", "4+")
    b.quad([(HX, 2.0, 0.0), (HX + 0.7, 1.35, 0.0), (HX + 0.7, 1.35, 1.8), (HX, 2.0, 1.8)], "paint")
    b.quad([(HX + 0.7, 0, 0.0), (HX + 0.7, 0, 1.8), (HX + 0.7, 1.35, 1.8), (HX + 0.7, 1.35, 0.0)], "paint")
    b.at("roof", "1+", sag=True)
    for sd, run in ((1, EF), (-1, EB)):  # under the boards, and cut along the ridge so it sags with the roof
        for k in range(6):
            xa, xb = -RL + 2 * RL * k / 6, -RL + 2 * RL * (k + 1) / 6
            pts = [(xa, roof_y(run) - 0.07, sd * (run - 0.03)), (xb, roof_y(run) - 0.07, sd * (run - 0.03)), (xb, APEX - 0.09, 0.0), (xa, APEX - 0.09, 0.0)]
            b.quad(pts, "paint")
    b.at("roof", "1+")
    b.ring(TX, TZ, TR - 0.03, TR - 0.03, WT + 0.15, 2.9, "paint", segs=12)
    b.at("roof", "1-3")
    b.ring(TX, TZ, TR + 0.1, 0.02, 2.66, 3.2, "paint", segs=10)
    b.at("roof", "2+", sag=True)
    for dx in (-1.3, 1.3):
        yb = roof_y(1.12)
        b.box((dx, yb + 0.25, 0.8), (0.8, 0.6, 0.64), 1.0, strip="paint", chamfer=0)
        for sd in (-1, 1):
            pts = [(dx, yb + 0.56 + 0.38, 1.24), (dx + sd * 0.54, yb + 0.54, 1.24), (dx + sd * 0.54, yb + 0.54, 0.45), (dx, yb + 0.56 + 0.38, 0.05)]
            b.quad(pts if sd > 0 else pts[::-1], "paint")
            b.quad(pts[::-1] if sd > 0 else pts, "paint")
    b.at("roof", "3+")
    b.ring(TX, TZ, TR - 0.03, TR - 0.03, 2.9, TH, "paint", segs=12)
    for t0, t1 in ((0.0, 0.34), (0.34, 0.67), (0.67, 1.0)):
        r0, r1 = (TR + 0.28) * (1 - t0) * (1 - 0.08 * t0), (TR + 0.28) * (1 - t1) * (1 - 0.08 * t1) + 0.005
        b.ring(TX + 0.38 * ((t0 + t1) / 2) ** 3, TZ, r0, r1, TH + 2.75 * t0, TH + 2.75 * t1, "paint", segs=12)
    b.disc(TX, TH - 0.03, TZ, TR + 0.28, "paint", segs=12, up=False)
    b.at("roof", "4+")
    b.ring(TX, TZ, TR + 0.38, TR + 0.38, 2.98, 3.03, "paint", segs=14)
    b.disc(TX, 3.0, TZ, TR + 0.38, "paint", segs=14, up=True)
    b.disc(TX, 2.99, TZ, TR + 0.38, "paint", segs=14, up=False)


def build_house(lod, layout):
    b = Builder(lod, layout)
    build_walls(b)
    build_base(b)
    build_roof(b)
    build_tower(b)
    build_porch(b)
    build_lean_to(b)
    build_balcony(b)
    build_witch(b)
    return b


# ------------------------------------------------------------------------------------------------ finishing
def finish(b, occlusion=True):
    """Sag the ridge, bake occlusion into the vertex colour, and return per-group arrays with band ranges."""
    for store in b.parts.values():
        store["P"] = np.array(store["p"], dtype=np.float64).reshape(-1, 3)
        store["N"] = np.array(store["n"], dtype=np.float64).reshape(-1, 3)
        store["C"] = np.array(store["c"], dtype=np.float64).reshape(-1, 3)
        store["UV"] = np.array(store["uv"], dtype=np.float64).reshape(-1, 2)
        flags = np.array(store["sag"], dtype=bool)
        if len(flags) and flags.any():
            P = store["P"]
            w = np.clip((P[:, 1] - (WT - 0.2)) / (APEX - WT + 0.2), 0, 1)
            w = w * w * (3 - 2 * w)
            drop = SAG * (1 - np.clip(np.abs(P[:, 0]) / RL, 0, 1) ** 2) * w
            P[flags, 1] -= drop[flags]
    if occlusion:
        def tree(bands):
            verts, tris = [], []
            for (group, band), store in b.parts.items():
                if band not in bands or not len(store["P"]):
                    continue
                base = len(verts)
                verts.extend(Vector(p) for p in store["P"])
                tris.extend((base + t[0], base + t[1], base + t[2]) for t in store["tri"])
            verts.append(Vector((-9, -0.02, -9)))
            verts.append(Vector((9, -0.02, -9)))
            verts.append(Vector((9, -0.02, 9)))
            verts.append(Vector((-9, -0.02, 9)))
            n = len(verts)
            tris.extend([(n - 4, n - 2, n - 3), (n - 4, n - 1, n - 2)])
            return BVHTree.FromPolygons(verts, tris)
        late = tree({"1+", "2+", "3+", "4+", "5+"})
        early = tree({"1-2", "1-3", "1+"})
        rng = np.random.default_rng(5)
        rays = []
        while len(rays) < 18:
            v = rng.normal(size=3)
            v /= np.linalg.norm(v)
            if v[2] > 0.15:
                rays.append(v)
        rays = np.array(rays)
        weight_total = rays[:, 2].sum()
        for (group, band), store in b.parts.items():
            bvh = early if band in ("1-2", "1-3") else late
            P, N, C = store["P"], store["N"], store["C"]
            for i in range(len(P)):
                n = N[i]
                helper = np.array([0.0, 1.0, 0.0]) if abs(n[1]) < 0.9 else np.array([1.0, 0.0, 0.0])
                t1 = np.cross(n, helper)
                t1 /= np.linalg.norm(t1)
                t2 = np.cross(n, t1)
                origin = Vector(P[i] + n * 0.025)
                blocked = 0.0
                for ray in rays:
                    d = t1 * ray[0] + t2 * ray[1] + n * ray[2]
                    hit = bvh.ray_cast(origin, Vector(d), 0.8)
                    if hit[0] is not None:
                        blocked += ray[2] * (1.0 - hit[3] / 0.8) ** 0.5
                ao = 1.0 - blocked / weight_total
                C[i] *= 1.0 - 0.5 * store["ao"][i] * (1.0 - ao)
    out = {}
    for group in GROUPS:
        positions, normals, uvs, colours, indices, ranges = [], [], [], [], [], []
        base = 0
        start = 0
        for band in BANDS:
            store = b.parts[(group, band)]
            count = len(store["P"])
            if count:
                positions.append(store["P"])
                normals.append(store["N"])
                uvs.append(store["UV"])
                colours.append(store["C"])
                indices.append(np.array(store["tri"], dtype=np.int64).reshape(-1, 3) + base)
            tri_count = len(store["tri"])
            ranges.append([start * 3, tri_count * 3])
            start += tri_count
            base += count
        out[group] = {
            "P": np.concatenate(positions) if positions else np.zeros((0, 3)),
            "N": np.concatenate(normals) if normals else np.zeros((0, 3)),
            "UV": np.concatenate(uvs) if uvs else np.zeros((0, 2)),
            "C": np.concatenate(colours) if colours else np.zeros((0, 3)),
            "I": np.concatenate(indices) if indices else np.zeros((0, 3), dtype=np.int64),
            "ranges": ranges,
        }
    return out


def to_blender_objects(name, data, material, collection):
    """A mesh object in Blender axes (x, -z, y) for previews; one object per group."""
    objects = []
    for group, arrays in data.items():
        mesh = bpy.data.meshes.new(f"{name}.{group}")
        P, I = arrays["P"], arrays["I"]
        coords = np.stack([P[:, 0], -P[:, 2], P[:, 1]], axis=1)
        mesh.vertices.add(len(P))
        mesh.vertices.foreach_set("co", coords.astype(np.float32).ravel())
        mesh.loops.add(I.size)
        mesh.loops.foreach_set("vertex_index", I.astype(np.int32).ravel())
        mesh.polygons.add(len(I))
        mesh.polygons.foreach_set("loop_start", np.arange(0, I.size, 3, dtype=np.int32))
        mesh.polygons.foreach_set("loop_total", np.full(len(I), 3, dtype=np.int32))
        mesh.update()
        uv_layer = mesh.uv_layers.new(name="UVMap")
        uv_layer.data.foreach_set("uv", arrays["UV"][I.ravel()].astype(np.float32).ravel())
        colour = mesh.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
        rgba = np.ones((len(P), 4), dtype=np.float32)
        rgba[:, :3] = arrays["C"]
        colour.data.foreach_set("color", rgba.ravel())
        N = arrays["N"]
        loop_normals = np.stack([N[:, 0], -N[:, 2], N[:, 1]], axis=1)[I.ravel()]
        mesh.normals_split_custom_set(loop_normals.astype(np.float32).tolist())
        mesh.materials.append(material)
        tier_from = mesh.attributes.new("tier_from", "INT", "FACE")
        tier_to = mesh.attributes.new("tier_to", "INT", "FACE")
        values_from, values_to = [], []
        for band, (start, count) in zip(BANDS, arrays["ranges"]):
            lo = int(band[0])
            hi = 99 if band.endswith("+") else int(band.split("-")[1])
            values_from.extend([lo] * (count // 3))
            values_to.extend([hi] * (count // 3))
        tier_from.data.foreach_set("value", values_from)
        tier_to.data.foreach_set("value", values_to)
        obj = bpy.data.objects.new(f"{name}.{group}", mesh)
        collection.objects.link(obj)
        objects.append(obj)
    return objects


def preview_material(out_dir):
    mat = bpy.data.materials.get("HouseTrim") or bpy.data.materials.new("HouseTrim")
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.88
    albedo = nodes.new("ShaderNodeTexImage")
    albedo.image = bpy.data.images.load(os.path.join(out_dir, "trim_albedo.png"), check_existing=True)
    albedo.image.reload()
    normal_image = nodes.new("ShaderNodeTexImage")
    normal_image.image = bpy.data.images.load(os.path.join(out_dir, "trim_normal.png"), check_existing=True)
    normal_image.image.reload()
    normal_image.image.colorspace_settings.name = "Non-Color"
    normal_map = nodes.new("ShaderNodeNormalMap")
    normal_map.inputs["Strength"].default_value = 1.0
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


def pack(meshes, out_dir):
    """house.bin + house.json: Int16 positions (1/2048), Int8 normals, Uint16 uv (1/32768), Uint8 colour (1/170), Uint32 index."""
    blob = bytearray()
    header = {"bands": BANDS, "meshes": {}, "posScale": 2048, "uvScale": 32768, "colScale": 170}

    def push(array):
        while len(blob) % 4:
            blob.append(0)
        offset = len(blob)
        blob.extend(array.tobytes())
        return offset

    for name, arrays in meshes.items():
        P = np.clip(np.round(arrays["P"] * 2048), -32767, 32767).astype("<i2")
        N = np.clip(np.round(arrays["N"] * 127), -127, 127).astype("i1")
        UV = np.clip(np.round(arrays["UV"] * 32768), 0, 65535).astype("<u2")
        C = np.clip(np.round(arrays["C"] * 170), 0, 255).astype("u1")
        I = arrays["I"].astype("<u4")
        header["meshes"][name] = {
            "verts": int(len(P)), "tris": int(len(I)), "ranges": arrays["ranges"],
            "p": push(P), "n": push(N), "uv": push(UV), "c": push(C), "i": push(I),
        }
    with open(os.path.join(out_dir, "house.bin"), "wb") as handle:
        handle.write(blob)
    with open(os.path.join(out_dir, "house.json"), "w", encoding="utf-8") as handle:
        json.dump(header, handle)
    return header


def main(out_dir, occlusion=True):
    with open(os.path.join(out_dir, "trim_layout.json"), encoding="utf-8") as handle:
        layout = json.load(handle)
    scene = bpy.data.scenes.get("House") or bpy.data.scenes.new("House")
    for obj in list(scene.objects):
        if obj.name.startswith("House"):
            bpy.data.objects.remove(obj, do_unlink=True)
    material = preview_material(out_dir)
    meshes, report = {}, {}
    for lod in (0, 1, 2):
        data = finish(build_house(lod, layout), occlusion)
        collection = bpy.data.collections.get(f"HouseL{lod}") or bpy.data.collections.new(f"HouseL{lod}")
        if collection.name not in [c.name for c in scene.collection.children]:
            scene.collection.children.link(collection)
        to_blender_objects(f"HouseL{lod}", data, material, collection)
        for group in GROUPS:
            meshes[f"{group}{lod}"] = data[group]
            report[f"{group}{lod}"] = {"tris": int(len(data[group]["I"])), "verts": int(len(data[group]["P"])),
                                       "t5": int(sum(c for band, (s, c) in zip(BANDS, data[group]["ranges"]) if band.endswith("+")) // 3)}
    proxy = Builder(2, layout)
    build_proxy(proxy)
    data = finish(proxy, occlusion=False)
    collection = bpy.data.collections.get("HouseProxy") or bpy.data.collections.new("HouseProxy")
    if collection.name not in [c.name for c in scene.collection.children]:
        scene.collection.children.link(collection)
    to_blender_objects("HouseProxy", data, material, collection)
    for group in GROUPS:
        meshes[f"{group}Shadow"] = data[group]
        report[f"{group}Shadow"] = {"tris": int(len(data[group]["I"])), "verts": int(len(data[group]["P"]))}
    pack(meshes, out_dir)
    return report
