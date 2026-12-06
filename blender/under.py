"""The underside of the island for Dao Coi Nuoc: an upside-down cliff of soil and bedded rock on its own trim sheet
(under_sheet.py).

Run inside Blender (after under_sheet.py):
    import runpy
    runpy.run_path(r"...\\blender\\under.py")["main"](r"...\\blender\\out\\under")

Axes and units are the page's (x, y up, z; the rim is the circle of radius 13 at y = 0). From the turf down: topsoil
and subsoil with stones, roots and rootlets; then eight beds, warm stone standing proud and slate set back. The beds
dip across the island, pinch and slip at the fissures, and turn into the other rock for a stretch, so none is a level
ring; buttresses (columns of proud blocks) stand across two or three of them. Every block is a stone with a body: a
face that bulges a little, a chamfer all round, a corner broken off now and then. Six fissures split the beds and show
a seam of pale violet crystal on the core behind them; shards of rock hang under the ledges in clusters of unlike
pieces, and the lowest ones close like a claw around the heart stone. Roots grip the wall and then hang free; vines
with folded leaves hang from the rim and lie over whatever stands out below it.

One mesh holds three levels of detail (the last one also casts the shadow). Vertex colour is a tint times the baked
occlusion. Bands: the four tiers frame four separate rock pockets; "3+" also includes the vine blossoms.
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
BANDS = ["0+", "1+", "2+", "3+"]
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
MIN_BED = 0.45  # a bed may pinch to this, never to nothing
# azimuths of the buttresses: columns of proud blocks that stand across two or three beds, away from the fissures and
# from the page's falls (the stream leaves the rim at 59 degrees, the two thin falls at 41 and 79)
PILLARS = [122, 140, 180, 197, 238, 255, 293, 311, 352]
LOW_PILLARS = [48, 80, 133, 172, 204, 262, 300, 345]  # more of them on the lower beds, which lie well inside the falls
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
        self.dip_towards = math.radians(140)  # the strike faces the page's first view, so the beds run slanting across it
        self.memo = {}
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
        amp = 0.012 + 0.105 * smooth(depth / 10.0)
        return self.base(depth) * (1 + amp * self.lobes(theta, depth) + 0.012 * smooth(depth / 3.0) * self.fine(theta))

    def fault(self, theta):
        theta %= TAU
        return sum(f["fault"] for f in self.fissures if f["theta"] <= theta)

    def boundary(self, k, theta):
        if k == 0:
            return 0.0
        key = (k, round(theta % TAU, 6))
        if key in self.memo:
            return self.memo[key]
        wave = self.bed_waves[k](theta)
        if k == 1:
            depth = DEPTHS[1] + 0.07 * wave
        elif k == 2:
            depth = DEPTHS[2] + 0.2 * self.soil_hem(theta) + 0.1 * wave
        elif k == len(DEPTHS) - 1:
            depth = max(DEPTHS[k] + 0.2 * wave, self.boundary(k - 1, theta) + MIN_BED)
        else:
            # the beds dip across the island, swell and pinch out, and slip at the fissures: so no bed is a level ring.
            # All of it grows below the first bed (the turf's hem stays level) and fades towards the narrow bottom
            grow = smooth((k - 2) / 2.5)
            fade = 1.0 - 0.75 * smooth((k - 6) / 3.0)
            dip = 0.085 * self.base(DEPTHS[k]) * math.sin(theta - self.dip_towards) * grow * fade
            depth = DEPTHS[k] + (0.3 + 0.14 * grow * fade) * wave + dip + self.fault(theta) * (1.0 + 0.9 * grow) * fade
            depth = max(depth, self.boundary(k - 1, theta) + MIN_BED)
        self.memo[key] = depth
        return depth

    def point(self, theta, radius, depth):
        cx, cz = self.centre(depth)
        return np.array([cx + radius * math.cos(theta), -depth, cz + radius * math.sin(theta)])

    def out(self, theta):
        return np.array([math.cos(theta), 0.0, math.sin(theta)])



# (minimum tier, azimuth from +x toward +z, bed, target span in world units).
# All four are on the side visible below the house, not the waterfall side.
POCKETS = ((0, 113, 4, 3.15), (1, 141, 5, 4.6),
           (2, 99, 6, 4.15), (3, 163, 3, 4.25))

# Stations along the strike: fraction along, roof top, roof soffit, sill top,
# sill toe (depth in local beds), outward step of roof and sill (world units).
# None of these are horizontal bars. T0: broken hinge and feathered end.
# T1: undercut canopy and a deep return at one jamb. T2: a rising talus wedge.
# T3: a keyhole high in the shoulder with a short tooth and a fallen toe.
JOINT_SECTIONS = (
    ((0,-.06,.42,.73,1.04,.22,.47), (.15,-.15,.38,.92,1.12,.78,.69),
     (.24,-.12,.16,.92,1.10,.55,.78), (.66,-.13,.24,.76,1.07,.84,.58),
     (1,.06,.25,.62,.81,.29,.23)),
    ((0,-.30,.20,1.09,1.35,.75,.42), (.25,-.43,-.06,1.09,1.48,1.37,.92),
     (.69,-.32,.02,1.04,1.29,1.43,.74), (.87,-.23,.31,.95,1.16,1.02,.56),
     (1,-.08,.64,.81,1.06,.49,.31)),
    ((0,-.02,.29,.98,1.34,.49,.76), (.29,-.24,.10,.85,1.40,.91,1.32),
     (.56,-.08,.18,.59,1.17,.73,1.44), (.82,.01,.24,.36,.87,.54,1.06),
     (1,.10,.23,.30,.49,.21,.37)),
    ((0,-.11,.62,.78,1.26,.43,.55), (.22,-.34,.36,1.07,1.49,1.10,.87),
     (.48,-.38,-.04,1.12,1.40,1.26,.66), (.76,-.25,.04,1.07,1.26,.96,.44),
     (1,.03,.48,.73,.97,.56,.31)),
)


def set_pockets(plan):
    """Cut four bed joints; spend existing buttress stones on tilted brows and sills.

    A cumulative drawRange cannot remove a plug. Reveal a fracture surface inside
    the two new forward planes without cutting a hole in the permanent host wall.
    Keep the closed core, the roots, the trim-sheet UV scale and the crystal counts.
    """
    shape = plan['shape']
    for tier, deg, k, width in POCKETS:
        az = math.radians(deg)
        mid = (DEPTHS[k] + DEPTHS[k + 1]) * 0.5
        radius = shape.base(mid)
        bed = plan['beds'][k - 2]
        blocks = bed['blocks']
        first = min(range(len(blocks)), key=lambda i: abs((blocks[i]['a'] + blocks[i]['b']) * .5 - az))
        left = blocks[first]
        right = blocks[(first + 1) % len(blocks)]
        selected = [left]
        if (left['b'] - left['a']) * radius < width * .82 and abs(left['b'] - right['a']) < .025:
            selected.append(right)
        a, z = left['a'], selected[-1]['b']
        for block in selected:
            block.update(kind=('slate' if tier == 0 else KINDS[k]), off=-.58,
                         lean=.02, tone=.84 if tier == 0 else 1., rise=0., drop=0., parts=None)
        for key in ('cheek_a', 'cheek_b'):
            blocks[(first - 1) % len(blocks)][key] = True
            blocks[(first + len(selected)) % len(blocks)][key] = True
        # Retreat any overlay hiding the new wall. The two shelf stones are recycled
        # from this bed or its neighbour, not two new decorative rows around the island.
        donors = [(owner, q) for owner in plan['beds'] for q in owner['over']
                  if 'min_tier' not in q]
        # The upper shoulder shares a buttress with an existing crystal socket.
        # Do not take a donor supporting a ledge cluster or move its world anchor.
        if tier == 3:
            donors = [(owner, q) for owner, q in donors if not any(
                gem['where'] == 'ledge' and abs(owner['k'] - gem['bed']) <= 1
                and q['a'] <= gem['theta'] <= q['b'] for gem in plan['crystals'])]
        donors.sort(key=lambda pair: abs((pair[1]['a'] + pair[1]['b'] - a - z) * .5) * radius
                    + abs(pair[0]['k'] - k) * 1.8)
        for slab, (owner, q) in enumerate(donors[:2]):
            owner['over'].remove(q)
            q.update(bed=k, min_tier=tier, parts=None, proud=True, rise=0., drop=0.,
                     cheek_a=True, cheek_b=True, pocket=True, open_a=False, open_b=False,
                     kind='warm' if slab == 0 else 'slate',
                     tone=.86 if slab == 0 else 1.04, off=.55 if slab == 0 else .76,
                     lean=.08, a=a - .18/radius, b=z + .18/radius, joint_half=slab)
            bed['over'].append(q)
        # Other overlay blocks in front of the recess would fill it again.
        bed['over'][:] = [q for q in bed['over'] if q.get('pocket') or q['b'] < a or q['a'] > z]


def design(seed=41):
    """Everything random is decided here, once, so the three levels of detail are the same island."""
    rng = random.Random(seed)
    extra = random.Random(seed * 977 + 5)  # what the second pass added draws from here
    S = Shape(rng)
    plan = {"shape": S, "beds": [], "shards": [], "roots": [], "rootlets": [], "vines": [], "moss": [], "stones": [], "seams": [], "crystals": []}
    other = {"warm": "slate", "slate": "warm"}

    # ---- the beds of rock: rings of blocks, split by the fissures
    for k in range(2, len(KINDS)):
        bed_kind = KINDS[k]
        lens = Wave(extra, [1, 2, 3, 5])  # where the bed turns into the other rock for a stretch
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
                kind = other[bed_kind] if lens((a + b) / 2) > (0.48 if k < 6 else 0.3) else bed_kind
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
                # a tall block now and then is two stones, one set back from the other
                parts = None
                if not proud and DEPTHS[k + 1] - DEPTHS[k] > 1.2 and (b - a) * r_mid > 1.1 and extra.random() < 0.26:
                    at, step = extra.uniform(0.38, 0.62), extra.uniform(0.09, 0.2) * extra.choice([-1, 1])
                    parts = [(0.0, at, step), (at, 1.0, -step)]
                blocks.append({
                    "parts": parts,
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
        # a cheek shows only where a block stands proud of its neighbour, or beside an open fissure
        for i, block in enumerate(blocks):
            for key, near, is_open in (("cheek_a", blocks[i - 1], block["open_a"]), ("cheek_b", blocks[(i + 1) % len(blocks)], block["open_b"])):
                block[key] = bool(is_open or near["off"] < block["off"] - 0.04 or block["drop"] or block["rise"] or block["parts"] or near["parts"])
        plan["beds"].append({"k": k, "kind": bed_kind, "blocks": blocks, "over": []})
    # ---- buttresses: a column of proud blocks, one to a bed, each a little narrower and less proud than the one above;
    #      they break the beds' rings from top to bottom and give the outline its lumps
    for number, degrees in enumerate(PILLARS + LOW_PILLARS):
        theta = math.radians(degrees + extra.uniform(-4, 4))
        low = number >= len(PILLARS)
        first = extra.choice([6, 6, 7]) if low else extra.choice([2, 3, 3, 4, 5])
        last = min(first + extra.choice([1, 1, 2]), 9 if low else 8)
        width, proud_by = (extra.uniform(1.3, 2.2), extra.uniform(0.5, 0.8)) if low else (extra.uniform(1.7, 3.0), extra.uniform(0.6, 0.95))
        kind = "warm" if extra.random() < 0.7 else "slate"
        for index, k in enumerate(range(first, last + 1)):
            r_mid = S.base((DEPTHS[k] + DEPTHS[k + 1]) / 2)
            span = width * (1 - 0.2 * index) * extra.uniform(0.9, 1.1) / r_mid
            centre = theta + extra.uniform(-0.15, 0.15) * index / r_mid
            taper = extra.uniform(0.04, 0.14) / r_mid
            next(bed for bed in plan["beds"] if bed["k"] == k)["over"].append({
                "parts": None, "cheek_a": True, "cheek_b": True, "pillar": True,
                "a": centre - span / 2, "b": centre + span / 2, "off": proud_by - 0.1 * index + extra.uniform(-0.08, 0.08), "proud": True, "kind": kind, "bed": k,
                "skew_a": -taper, "skew_b": taper, "drop": extra.uniform(0.35, 0.7) if k == last else 0.05, "rise": extra.uniform(0.1, 0.3) if index == 0 else 0.0,
                "open_a": False, "open_b": False, "jit": [extra.uniform(-0.05, 0.05) for _ in range(4)], "u": extra.random(), "v": extra.random(),
                "tone": extra.uniform(0.8, 1.1), "kink": extra.uniform(0.06, 0.14), "seed": extra.randrange(1 << 30), "lean": extra.uniform(-0.04, 0.2),
            })
    # a lip of rock under each of the page's two thin falls
    for azimuth, depth in SPOUTS:
        k = max(i for i in range(2, len(KINDS)) if DEPTHS[i] <= depth)
        bed = next(b for b in plan["beds"] if b["k"] == k)
        block = min(bed["blocks"], key=lambda q: abs(((q["a"] + q["b"]) / 2 - azimuth + math.pi) % TAU - math.pi))
        block["off"] = max(block["off"], 0.62)
        block["proud"] = True

    # ---- shards hanging under the ledges, and the claw at the bottom. They come in clusters, one large piece with a
    #      few small ones beside it, and stretches of ledge are bare; size, rock and tint differ from piece to piece
    hues = {"warm": [(1.0, 1.0, 1.0)] * 5 + [(1.14, 0.98, 0.8)] * 2 + [(0.9, 0.97, 1.1)] * 2 + [(0.6, 0.6, 0.64)],
            "slate": [(1.0, 1.0, 1.0)] * 5 + [(0.86, 0.95, 1.12)] * 2 + [(1.25, 1.1, 0.95)] + [(0.62, 0.62, 0.66)] * 2}

    def shard(theta, bed, inset, length, width, kind, off, rank, mass=False):
        if extra.random() < 0.18:
            kind = other[kind]
        return {
            "theta": theta, "bed": bed, "inset": inset, "length": length, "width": width, "lean": (extra.uniform(-0.22, 0.22), extra.uniform(-0.22, 0.22)),
            "sides": extra.choice([4, 5, 5]), "turn": extra.uniform(0, TAU), "kink": extra.uniform(0.35, 0.65), "bend": (extra.uniform(-0.3, 0.3), extra.uniform(-0.3, 0.3)),
            "tone": extra.uniform(0.7, 1.16), "hue": extra.choice(hues[kind]), "blunt": extra.random() < 0.3, "rank": rank,
            "kind": kind, "off": off, "big": False, "mass": mass,
        }

    def cluster(theta, bed, inset, size, kind, off, radius, mass=False):
        width = min(0.8, max(0.14, size * extra.uniform(0.24, 0.4)))
        plan["shards"].append(shard(theta, bed, inset, size, width, kind, off, 0, mass))
        for index in range(extra.choice([0, 1, 1, 2, 2, 3, 4]) if size > 0.5 else extra.choice([0, 0, 1])):
            length = size * extra.uniform(0.22, 0.6)
            plan["shards"].append(shard(theta + extra.choice([-1, 1]) * width * extra.uniform(0.8, 2.0) / radius, bed, max(0.08, inset + extra.uniform(-0.25, 0.25)),
                                        length, max(0.1, length * extra.uniform(0.28, 0.45)), kind, off, 1 + index, mass))

    for bed in plan["beds"]:
        radius = S.base(DEPTHS[bed["k"] + 1])
        for block in bed["blocks"] + bed["over"]:
            hangs = block.get("pillar") and block["drop"] > 0.2
            chance = 0.85 if block["proud"] else (0.30 if block["kind"] == "warm" else 0.10)
            if block.get("pillar") and not hangs:
                continue
            if extra.random() < chance:
                size = min(2.6, 0.45 * math.exp(extra.gauss(0.35, 0.55))) * (1.35 if block["proud"] else 1.0)
                cluster(block["a"] + (block["b"] - block["a"]) * extra.uniform(0.2, 0.8), bed["k"], extra.uniform(0.12, 0.5), size, block["kind"], block["off"], radius)
    for i in range(7):
        plan["shards"].append({
            "theta": i / 7 * TAU + rng.uniform(-0.25, 0.25), "bed": None, "radius": rng.uniform(1.3, 2.1), "top": rng.uniform(11.0, 11.5),
            "length": rng.uniform(2.6, 3.7) if i % 2 else rng.uniform(1.6, 2.5), "width": rng.uniform(0.7, 1.12),
            "lean": (0.0, 0.0), "sides": 5, "turn": rng.uniform(0, TAU), "kink": rng.uniform(0.4, 0.6), "bend": (rng.uniform(-0.2, 0.2), rng.uniform(-0.2, 0.2)),
            "tone": rng.uniform(0.82, 1.0), "kind": "slate" if i % 3 else "warm", "off": 0.0, "big": True, "curl": rng.uniform(0.25, 0.6),
            "hue": (1.0, 1.0, 1.0), "blunt": False, "rank": 0, "mass": False,
        })
    for i in range(8):  # masses of rock hanging under the middle beds: one long shard and a few beside it
        bed = rng.choice([4, 5, 6, 7])
        cluster(i / 8 * TAU + rng.uniform(-0.3, 0.3), bed, rng.uniform(0.45, 0.8), rng.uniform(1.9, 3.1), KINDS[bed], 0.0, S.base(DEPTHS[bed + 1]), mass=True)
    for _ in range(9):  # loose clusters on the lower half, where the beds are small
        bed = extra.choice([6, 7, 8, 9])
        cluster(extra.uniform(0, TAU), bed, extra.uniform(0.15, 0.6), extra.uniform(0.6, 1.7), extra.choice(["warm", "slate"]), 0.0, S.base(DEPTHS[bed + 1]))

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
    set_pockets(plan)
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

    def mesh(self, points, uvs, tints, tris, hint, flat=False):
        """A small patch given as triangles over its own points. Every triangle is wound to face along the hint;
        normals are smoothed inside the patch (flat: one normal for all of it)."""
        points = np.asarray(points, dtype=float)
        tints = np.asarray(tints, dtype=float)
        if tints.ndim == 1:
            tints = np.ones((len(points), 3)) * tints
        hint = np.asarray(hint, dtype=float)
        normals = np.zeros((len(points), 3))
        wound = []
        for i, j, k in tris:
            face = np.cross(points[j] - points[i], points[k] - points[i])
            if np.linalg.norm(face) < 1e-10:
                continue
            if face @ hint < 0:
                j, k, face = k, j, -face
            wound.append((i, j, k))
            for index in (i, j, k):
                normals[index] += face
        if flat:
            normals[:] = normals.sum(axis=0)
        normals = normals / np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-12)
        store = self.parts[self.band]
        base = len(store["p"])
        for index in range(len(points)):
            store["p"].append(points[index])
            store["n"].append(normals[index])
            store["uv"].append(np.asarray(uvs[index], dtype=float))
            store["c"].append(tints[index])
            store["ao"].append(self.ao)
        for i, j, k in wound:
            store["tri"].append((base + i, base + j, base + k))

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
    """Radius of the outer face at an azimuth and depth: the proudest block that stands there (a block may reach up
    into the bed above or hang into the one below, and a buttress stands in front of the bed's own blocks), else the
    soil's skin or the bare body."""
    S = plan["shape"]
    best = None
    for bed in plan["beds"]:
        k = bed["k"]
        if not S.boundary(k, theta) - 0.6 <= depth <= S.boundary(k + 1, theta) + 0.8:
            continue
        d_mid = (DEPTHS[k] + DEPTHS[k + 1]) / 2
        for block in bed["over"] + bed["blocks"]:
            if block.get('pocket'):
                continue  # roots, vines and anchors must touch the permanent wall even before unlock
            if (theta - block["a"]) % TAU > block["b"] - block["a"]:
                continue
            top, foot = S.boundary(k, theta) - block["rise"] - 0.05, S.boundary(k + 1, theta) + block["drop"] + 0.05
            if not top <= depth <= foot:
                continue
            ra = S.body(block["a"], d_mid) + block["off"]
            rb = S.body(block["b"], d_mid) + block["off"]
            t = ((theta - block["a"]) % TAU) / max(block["b"] - block["a"], 1e-6)
            # down the block: its face leans, and a block of two stones steps in or out
            s = min(1.0, max(0.0, (depth - top) / max(foot - top, 1e-6)))
            step = next((part[2] for part in block["parts"] if part[0] <= s <= part[1]), 0.0) if block["parts"] else 0.0
            radius = (ra + (rb - ra) * t) * S.body(theta, depth) / S.body(theta, d_mid) + block["lean"] * (1 - 2 * s) + step + 0.02
            best = radius if best is None else max(best, radius)
    if depth < S.boundary(2, theta):
        return max(soil_skin(S, theta, depth), best or 0.0)
    if best is not None:
        return best
    return S.body(theta, depth) - (0.4 if depth <= S.boundary(len(KINDS), theta) else 0.0)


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
        for block in bed["blocks"] + bed["over"]:
            b.band = BANDS[block.get('min_tier', 0)]
            emit_block(b, S, block, k, d_mid, tints, facet, lod)
    b.band = '0+' 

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
    # Spend the distant budget on the pockets' silhouettes, not the shortest free pendants.
    far_trim = set()
    if lod == 2:
        eligible = [(shard['length'], i) for i, shard in enumerate(plan['shards'])
                    if not shard['big'] and not shard['mass'] and shard['rank'] == 0 and shard['length'] >= 1.]
        far_trim.update(i for _, i in sorted(eligible)[:3])
    for index, shard in enumerate(plan["shards"]):
        if index in far_trim:
            continue
        # the middle level drops every other small piece of a cluster; the far one keeps the claw, the masses and the long pieces
        if lod == 1 and not shard["big"] and (shard["rank"] % 2 == 0 and shard["rank"] > 0 or shard["length"] < 0.4):
            continue
        if lod == 2 and not shard["big"] and (shard["rank"] > 0 or shard["length"] < (1.5 if shard["mass"] else 1.0)):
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
            if any((theta - block["a"]) % TAU <= block["b"] - block["a"] for bed in plan["beds"] if bed["k"] in (k - 1, k) for block in bed["over"]):
                continue
            depth = S.boundary(k, theta) + 0.02
            radius = S.body(theta, depth) + moss["off"] - 0.2 - moss["in"]
            blob(b, S.point(theta, radius, depth), moss["size"], (1.3, 0.3, 1.05), "leaf", moss_tint * moss["tone"], rings=3 if lod == 0 else 2, segs=6 if lod == 0 else 5, seed=index, lump=0.1)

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
        for twig in root["twigs"][: (4 if lod == 0 else 1)]:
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
            tube(b, pts[::2], radii[::2], 3, "bark", bark * rootlet["tone"] * 1.15, u0=index * 0.13)  # hair roots: two segments are enough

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
        pts, radii, hang = [], [], []
        for i in range(steps + 1):
            t = i / steps
            depth = 0.02 + vine["length"] * t
            hug = surface(theta, min(depth, 1.3)) + 0.05
            drift = 0.06 * vine["jit"][i % 16] * t
            radius = hug + 0.1 * t + (0.12 * (depth - 1.3) if depth > 1.3 else 0.0) * 0.3
            # the vine lies over whatever stands out below the soil; it never runs through a block
            hang.append((theta + drift / 12.0, max(radius, surface(theta + drift / 12.0, depth) + 0.07), depth))
            radii.append(0.024 * (1 - 0.6 * t))
        reach = [radius for _, radius, _ in hang]
        for i in range(len(reach) - 2, -1, -1):  # it leaves the wall before a ledge
            reach[i] = max(reach[i], reach[i + 1] - 0.12)
        for i in range(1, len(reach)):  # and swings back under it slowly
            reach[i] = max(reach[i], reach[i - 1] - 0.16)
        pts = [S.point(angle, reach[i], depth) for i, (angle, _, depth) in enumerate(hang)]
        tube(b, pts, radii, 3, "leaf", stem_tint, u0=index * 0.31)
        leaf_count = len(vine["leaves"]) if lod == 0 else 12
        down = np.array([0.0, -1.0, 0.0])
        for n in range(leaf_count):
            turn, size, tilt, shade = vine["leaves"][n]
            # leaves stand in pairs at the nodes, one to each side; towards the growing end they are smaller and paler,
            # and now and then one is an old big leaf
            t = (n // 2 + 0.7) / (leaf_count / 2)
            turn += math.pi * (n % 2)
            size *= (0.66 + 0.5 * (1 - t)) * (1.5 if n % 7 == 3 else 1.0)
            at = min(t, 0.999) * (len(pts) - 1)
            i = min(int(at), len(pts) - 2)
            origin = pts[i] + (pts[i + 1] - pts[i]) * (at - i)
            out = S.out(theta)
            tangent = np.cross(out, np.array([0.0, 1.0, 0.0]))
            direction = out * (0.55 + 0.3 * math.cos(turn)) + tangent * math.sin(turn) * 0.9 + np.array([0.0, -0.75 + tilt * 0.4, 0.0])
            direction = direction / np.linalg.norm(direction)
            length = (0.2 if lod == 0 else 0.28) * size
            across = np.cross(direction, out)
            across = across / max(np.linalg.norm(across), 1e-9)
            normal = np.cross(across, direction)
            if normal @ out < 0:
                normal = -normal
            half = length * 0.36
            # a heart: the midrib stands up as a ridge, the two halves fall away from it, and the point droops
            rib = origin + direction * length * 0.45 + normal * length * 0.07
            tip = origin + direction * length + down * length * 0.24 - normal * length * 0.04
            left = origin + direction * length * 0.32 - across * half - normal * half * 0.45
            right = origin + direction * length * 0.32 + across * half - normal * half * 0.45
            young = np.array([1.0 + 0.16 * t, 1.0 + 0.12 * t, 1.0 - 0.1 * t])
            dark, mid, light = (leaf_tint * shade * young * gain for gain in (0.7, 1.0, 1.28))
            u = n * 0.173
            low, centre, high = b.vmap("leaf", 0.1), b.vmap("leaf", 0.5), b.vmap("leaf", 0.9)
            if lod == 0:
                b.grid([[origin, left], [rib, tip]], [[(u, low), (u + 0.02, centre)], [(u + 0.02, centre), (u + 0.04, high)]], [[dark, mid], [mid, light]], hint=normal - across * 0.5)
                b.grid([[origin, rib], [right, tip]], [[(u, low), (u + 0.02, centre)], [(u + 0.02, centre), (u + 0.04, high)]], [[dark, mid], [mid * 0.86, light * 0.86]], hint=normal + across * 0.5)
            else:
                b.grid([[origin, left], [right, tip]], [[(u, low), (u + 0.02, centre)], [(u + 0.02, centre), (u + 0.04, high)]], [[dark, mid], [mid, light]], hint=normal)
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


def emit_joint(b, S, block, k, tints, facet, d_mid):
    """Spend facets on the silhouette, not tessellation. Keep every fracture station
    through L2 so the shadow proxy and distant shape cannot straighten the broken lip.
    The dark sloping fracture plane arrives *with* its lip, in front of an intact host.
    Its colour is geological/AO, not a light painted on the whole island.
    """
    half = block['joint_half']
    tier = block['min_tier']
    kind = 'warm' if half == 0 or tier == 2 else 'slate'
    stations = JOINT_SECTIONS[tier]
    a, z = block['a'], block['b']
    cols = []
    for s, roof, soffit, sill, toe, eave, step in stations:
        theta = a + s * (z - a)
        top = S.boundary(k, theta)
        height = S.boundary(k + 1, theta) - top

        def point(depth_fraction, offset, split=0.):
            th = theta + split / S.base(d_mid)
            d = top + depth_fraction * height
            return S.point(th, S.body(th, d) + offset, d)

        upper, lower, nose = (roof, soffit, eave) if half == 0 else (sill, toe, step)
        bevel = min(.09, (lower - upper) * .21)
        # Slide the toe sideways relative to its crown: the end exposes a diagonal
        # cleavage face. Rear rows penetrate the host, never wrapping an empty shell.
        skew = (.24 - .37 * s) if half == 0 else (-.18 + .33 * s)
        cols.append([point(upper, -.65), point(upper, nose - .14),
                     point(upper + bevel, nose), point(lower, nose - .07, skew),
                     point(lower, -.65, skew),
                     point(soffit - .07, .03, skew), point(sill + .08, .19)])

    shade = depth_shade(d_mid)
    front = tints[kind] * shade * block['tone']
    side = facet[kind] * shade * block['tone']
    inward_face = tints['slate'] * shade * (.59 if tier != 2 else .72)
    u = block['u'] * .65
    b.ao = 1.
    for i, (l, r) in enumerate(zip(cols, cols[1:])):
        t0, t1 = stations[i][0], stations[i+1][0]
        out = S.out(a + (t0 + t1) * .5 * (z - a))
        width = (t1 - t0) * (z - a) * S.base(d_mid)
        u0 = u + t0 * (z - a) * S.base(d_mid) / TILE
        for row, strip, colour, hint in ((0, 'facet', side, (0,1,0)),
                                          (1, kind, front, out), (2, kind, front, out),
                                          (3, 'facet', side * .8, (0,-1,0))):
            # Sample only the physical height on the atlas. Share vertical origin
            # across stations to avoid discontinuous bedding at section boundaries.
            upper_v = .25 + (.05 if row == 1 else 0.)
            span_v = .05 if row == 1 else (.21 if row == 2 else .46)
            b.quad([l[row+1], r[row+1], r[row], l[row]], strip, colour, hint,
                   u0=u0, ulen=width, v0=upper_v, v1=upper_v + span_v)
        if half == 0:
            b.quad([l[6], r[6], r[5], l[5]], 'slate', inward_face, out,
                   u0=u0, ulen=width, v0=.29, v1=.73)
    for col, theta, sign in ((cols[0], a, -1.), (cols[-1], z, 1.)):
        hint = np.array([-math.sin(theta), 0., math.cos(theta)]) * sign
        b.mesh(col[:5], [(u, b.vmap('facet', .58)), (u+.1, b.vmap('facet',.58)),
                         (u+.13, b.vmap('facet',.53)), (u+.12, b.vmap('facet',.23)),
                         (u, b.vmap('facet',.23))], side, [(0,1,2),(0,2,3),(0,3,4)], hint)


def emit_block(b, S, block, k, d_mid, tints, facet, lod):
    """A block of a bed as a stone with a body: a face that bulges a little towards one or two high points, a
    chamfer all round it, corners broken off now and then, and the sides that show (underside, top, cheeks)."""
    if block.get('pocket'):
        emit_joint(b, S, block, k, tints, facet, d_mid)
        return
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
    full_height = DEPTHS[k + 1] - DEPTHS[k] + block["drop"] + block["rise"]
    v_span = min(0.96, full_height / STRIP_HEIGHT[kind])
    v0 = block["v"] * (1.0 - v_span)
    u0 = a / TAU * 8 + block["u"] * 0.2
    tint = tints[kind] * block["tone"] * shade
    out = S.out((a + c) / 2)
    soil_wash = np.array([0.74, 0.64, 0.54])
    side_tint = facet[kind] * block["tone"] * shade
    mossy = tone("facet", "#4b4a2a", 0.8)
    fu = block["u"] * 0.7

    def stain(s):
        """Soil washes down the face of the first bed under it."""
        if k != 2:
            return np.ones(3)
        return soil_wash + (1 - soil_wash) * smooth(s * 1.25)

    b.ao = 1.0
    if lod == 2:
        a_uv, c_uv = u0, u0 + arc / TILE
        low, high = b.vmap(kind, v0), b.vmap(kind, v0 + v_span)
        b.grid([[corner(0, True), corner(1, True)], [corner(0, False), corner(1, False)]], [[(a_uv, low), (c_uv, low)], [(a_uv, high), (c_uv, high)]], [[tint * stain(1.0)] * 2, [tint * stain(0.0)] * 2], hint=out)
        for bottom in (True, False):
            if not bottom and not block["proud"]:
                continue
            ledge_tint = side_tint * 0.86 if bottom else (mossy * block["tone"] if k == 2 else side_tint * 1.05)
            b.quad([corner(0, bottom, reach_in), corner(1, bottom, reach_in), corner(1, bottom), corner(0, bottom)], "facet",
                   ledge_tint, (0.0, -1.0, 0.0) if bottom else (0.0, 1.0, 0.0), u0=fu, v0=0.05, v1=min(0.95, 0.05 + reach_in / STRIP_HEIGHT["facet"]))
        for side, is_open, sign in ((0, block["open_a"], -1), (1, block["open_b"], 1)):
            if not is_open:
                continue
            theta = c if side else a
            tangent = np.array([-math.sin(theta), 0.0, math.cos(theta)]) * sign
            b.ao = 0.7
            outer, inner = b.vmap("glow", 0.02), b.vmap("glow", 0.4)
            deep_in, mouth = np.array([0.6, 0.6, 0.6]), np.array([0.07, 0.07, 0.07])
            b.grid([[corner(side, True, reach_in), corner(side, True)], [corner(side, False, reach_in), corner(side, False)]],
                   [[(fu, inner), (fu, outer)], [(fu + full_height / TILE, inner), (fu + full_height / TILE, outer)]], [[deep_in, mouth], [deep_in, mouth]], hint=tangent, flat=True)
            b.ao = 1.0
        return

    corners = {(side, bottom): corner(side, bottom) for side in (0, 1) for bottom in (False, True)}
    rng = random.Random(block["seed"])
    parts = block["parts"] or [(0.0, 1.0, 0.0)]
    for index, (s_low, s_high, step) in enumerate(parts):
        height = full_height * (s_high - s_low)
        small = min(arc, height)

        def at(t, s, w=0.0):
            """A point of the stone: t across it, s down it, w out of its face."""
            s = s_low + (s_high - s_low) * s
            top = corners[0, False] * (1 - t) + corners[1, False] * t
            foot = corners[0, True] * (1 - t) + corners[1, True] * t
            return top * (1 - s) + foot * s + S.out(a + (c - a) * t) * (w + step)

        def face_uv(t, s):
            return (u0 + t * arc / TILE, b.vmap(kind, v0 + v_span * (1 - (s_low + (s_high - s_low) * s))))

        # everything random is drawn the same way at every level
        bevel = min(0.19, 0.2 * small) * rng.uniform(0.8, 1.25)
        depth = bevel * rng.uniform(0.75, 1.05)
        broken = [(rng.uniform(0.2, 0.45), rng.uniform(0.2, 0.45)) if rng.random() < 0.3 and small > 0.85 else None for _ in range(4)]
        crease = rng.uniform(0.34, 0.66)  # the high points of a wide face lie on a line that slants a little across it
        peaks = [(rng.uniform(0.24, 0.42), crease), (rng.uniform(0.58, 0.76), crease + rng.uniform(-0.14, 0.14))] if arc > 1.25 else [(rng.uniform(0.38, 0.62), crease)]
        bulge = (0.08 + 1.3 * abs(block["kink"])) * min(1.0, small / 1.1)
        shades = [rng.uniform(0.93, 1.07) for _ in range(8)]
        if lod == 1:
            broken, peaks = [None] * 4, []
        # the outline of the stone's sides, round from the top left: (t, s) and the side each edge belongs to
        ring = []
        for number, (t, s) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
            cut = broken[number]
            if cut is None:
                ring.append((float(t), float(s)))
                continue
            dt, ds = cut[0] * min(arc, 1.7) / arc, cut[1] * min(height, 1.7) / height
            first, second = (t, s + (ds if s == 0 else -ds)), (t + (dt if t == 0 else -dt), s)
            ring.extend([first, second] if number in (0, 2) else [second, first])
        ti, si = bevel / arc, bevel / height
        front = []
        for t, s in ring:
            on_cut_t, on_cut_s = 0 < t < 1, 0 < s < 1
            front.append((min(max(t + (0.4 * ti * (1 if t < 0.5 else -1) if on_cut_t else 0.0), ti), 1 - ti), min(max(s + (0.4 * si * (1 if s < 0.5 else -1) if on_cut_s else 0.0), si), 1 - si)))
        count = len(ring)
        back_points = [at(t, s, -depth) for t, s in ring]
        front_points = [at(t, s) for t, s in front]
        middle = at(0.5, 0.5, -0.4)
        # the face
        face_points = front_points + [at(t, s, bulge) for t, s in peaks]
        face_uvs = [face_uv(t, s) for t, s in front] + [face_uv(t, s) for t, s in peaks]
        face_tints = [tint * stain(s_low + (s_high - s_low) * s) for _, s in front] + [tint * stain(s_low + (s_high - s_low) * s) * 1.05 for _, s in peaks]
        if not peaks:
            triangles = [(0, 1, 2), (0, 2, 3)]
        else:
            owner = [0 if len(peaks) == 1 or (front[i][0] + front[(i + 1) % count][0]) / 2 < 0.5 else 1 for i in range(count)]
            triangles = [(i, (i + 1) % count, count + owner[i]) for i in range(count)]
            triangles += [(i, count + owner[i], count + owner[i - 1]) for i in range(count) if owner[i] != owner[i - 1]]
        b.mesh(face_points, face_uvs, face_tints, triangles, out)
        # the chamfer: lit along the top, worn pale at the sides, dark underneath
        for i in range(count):
            j = (i + 1) % count
            (t0, s0), (t1, s1) = ring[i], ring[j]
            edge = "top" if s0 == 0 and s1 == 0 else "bottom" if s0 == 1 and s1 == 1 else "left" if t0 == 0 and t1 == 0 else "right" if t0 == 1 and t1 == 1 else "cut"
            gain = {"top": 1.24, "bottom": 0.78, "left": 1.08, "right": 1.08, "cut": 1.12}[edge] * shades[i]
            shown = edge not in ("left", "right") or (block["cheek_a"] if edge == "left" else block["cheek_b"])
            quad_points = [back_points[i], back_points[j], front_points[j], front_points[i]]
            quad_uvs = [face_uv(*ring[i]), face_uv(*ring[j]), face_uv(*front[j]), face_uv(*front[i])]
            wash = [stain(s_low + (s_high - s_low) * s) for s in (s0, s1, front[j][1], front[i][1])]
            away = (back_points[i] + back_points[j]) / 2 - middle
            if lod == 0 or shown:  # at the middle level a chamfer against a neighbour that stands as proud is left out
                b.mesh(quad_points, quad_uvs, [tint * gain * w for w in wash], [(0, 1, 2), (0, 2, 3)], away + out * np.linalg.norm(away), flat=True)
            # the side behind this edge
            if edge in ("left", "right"):
                is_open = block["open_a"] if edge == "left" else block["open_b"]
                if not shown:
                    continue
                if is_open:
                    b.ao = 0.7
                    outer, inner = b.vmap("glow", 0.02), b.vmap("glow", 0.4)
                    deep_in, mouth = np.array([0.6, 0.6, 0.6]), np.array([0.07, 0.07, 0.07])
                    b.grid([[at(t0, s0, -reach_in), back_points[i]], [at(t1, s1, -reach_in), back_points[j]]],
                           [[(fu, inner), (fu, outer)], [(fu + height / TILE, inner), (fu + height / TILE, outer)]], [[deep_in, mouth], [deep_in, mouth]], hint=away, flat=True)
                    b.ao = 1.0
                    continue
            if lod == 1 and edge == "top" and block["off"] + step < 0.0 and not block["rise"]:
                continue  # a block set back under the bed above shows no top at this distance
            inward = reach_in if edge != "cut" else min(reach_in, 0.7)
            side_gain = {"top": 1.05, "bottom": 0.86, "left": 0.92, "right": 0.92, "cut": 0.98}[edge]
            colour = mossy * block["tone"] if edge == "top" and k == 2 and index == 0 else side_tint * side_gain
            b.quad([at(t0, s0, -inward), at(t1, s1, -inward), back_points[j], back_points[i]], "facet", colour, away, u0=fu + 0.11 * i, v0=0.05, v1=min(0.95, 0.05 + inward / STRIP_HEIGHT["facet"]))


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
    length, width = shard["length"], shard["width"]
    sides = shard["sides"] if lod == 0 else (4 if lod == 1 and (length >= 0.8 or shard["big"]) else 3)
    middle = top + axis * length * shard["kink"] + (side * shard["bend"][0] + other * shard["bend"][1]) * width + curl * length * 0.25
    tip = top + axis * length + (side * shard["bend"][0] + other * shard["bend"][1]) * width * 1.8 + curl * length
    if lod == 2 or (lod == 1 and length < 0.8 and not shard["big"]):
        levels = [(top - axis * 0.2, width), (middle, width * 0.62), (tip, 0.012)]
    elif shard["blunt"] and lod == 0:
        # a piece that has broken off short: a slanting stump instead of a point
        stump = top + (tip - top) * 0.8
        levels = [(top - axis * 0.25, width * 1.08), (top + axis * 0.02, width), (middle, width * 0.7), (stump, width * 0.42), (stump + axis * length * 0.07 + side * width * 0.12, 0.02)]
    else:
        levels = [(top - axis * 0.25, width * 1.08), (top + axis * 0.02, width), (middle, width * 0.62), (tip, 0.012)]
    rng = random.Random(int(shard["turn"] * 1e6))
    u0 = rng.random()
    tint = np.minimum(facet[shard["kind"]] * shard["tone"] * 1.12 * depth_shade(-top[1]) * np.asarray(shard["hue"]), TINT_MAX)
    # dark where it hangs from the ledge, paler towards its end
    fade = [0.8 + 0.42 * i / (len(levels) - 1) for i in range(len(levels))]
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
        gain = 0.86 + 0.28 * ((j * 7) % 3) / 2
        b.grid(strip_points, strip_uvs, [[np.minimum(tint * gain * f, TINT_MAX)] * 2 for f in fade], hint=("from", centre_line))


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
    # Bake a band against what exists at its own unlock, never against later ledges.
    points, faces = [], []
    for band in BANDS:
        store = stores[band]
        base = len(points)
        points.extend(Vector(p) for p in store['P'])
        faces.extend(tuple(int(i) + base for i in tri) for tri in store['T'])
        bvh = BVHTree.FromPolygons(points, faces, all_triangles=True)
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


if __name__ == '__main__':
    from pathlib import Path
    import sys
    folder = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else Path(__file__).resolve().parent / 'out' / 'under'
    print(json.dumps(main(str(folder)), indent=2))
