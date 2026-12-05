"""Paint the texture atlas of Tomori's outfit (round C1): one 1024 x 1024 sheet per season, packed into a 2048 x 2048 atlas.

    python prototypes/c1-tomori/tools/paint_atlas.py

Reads blender/atlas_layout.json (the rectangles tomori_outfit.py maps the geometry into) and writes into build/:
    atlas-spring.png ... atlas-winter.png   one season each
    atlas-preview.png                       spring again, for the Blender preview material
    atlas.png                               the four seasons in quadrants: spring top-left, summer top-right, autumn bottom-left, winter bottom-right

Everything is drawn here, by hand-written rules: there is no photo or downloaded texture in it.
Inside a rectangle u runs left to right and v bottom to top, the way the geometry's UVs do.
"""
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
LAYOUT = json.loads((ROOT / "blender" / "atlas_layout.json").read_text(encoding="utf-8"))
SIZE = LAYOUT["size"]
SS = 2  # painted at twice the size, then reduced, so that lines are smooth
SEASON_ORDER = ("spring", "summer", "autumn", "winter")

CREAM = "#efe3c8"
THREAD = "#fbf3df"

SEASONS = {
    "spring": {
        "hat": "straw", "hat_base": "#dcb569", "hat_dark": "#b3873f", "hat_light": "#f1d993",
        "dress": "#6c55a6", "dress_light": "#8a74c2", "dress_dark": "#4d3a82", "trim": "#f6ecd6", "trim2": "#f0a9b9",
        "blouse": "#e2d3b3", "blouse_shade": "#cfbf9c", "apron": "#aebfa3", "apron_shade": "#86987b", "stitch": "#5f7054", "tie": "#74865f",
        "pouch": "#a0664d", "pouch_dark": "#74432f", "pouch_light": "#dcb98f", "band": "#b9755c", "band_light": "#d79a80", "band_dark": "#8a5140",
        "kerchief": "#e9899f", "kerchief2": "#fbf1e4", "boots": "#70503a", "boots_dark": "#4a3122", "sock": "#f3ead6", "sock2": "#e9899f",
        "motif": "sprout", "skirt_pattern": "plain", "kerchief_pattern": "dots",
    },
    "summer": {
        "hat": "straw", "hat_base": "#e3c178", "hat_dark": "#bb9248", "hat_light": "#f6e3a4",
        "dress": "#4f7bb0", "dress_light": "#7a9fcb", "dress_dark": "#375c8e", "trim": "#fbf4e2", "trim2": "#f4d35e",
        "blouse": "#e6d8b9", "blouse_shade": "#d3c4a3", "apron": "#abbda5", "apron_shade": "#83967d", "stitch": "#5d6e55", "tie": "#728462",
        "pouch": "#9d644b", "pouch_dark": "#70412f", "pouch_light": "#dcb98f", "band": "#a76b4e", "band_light": "#cb9173", "band_dark": "#7c4a35",
        "kerchief": "#d9564c", "kerchief2": "#fbf1e4", "boots": "#6b7a3d", "boots_dark": "#464f27", "sock": "#f6efdc", "sock2": "#d9564c",
        "motif": "sunflower", "skirt_pattern": "gingham", "kerchief_pattern": "gingham",
    },
    "autumn": {
        "hat": "felt", "hat_base": "#49405a", "hat_dark": "#322b40", "hat_light": "#655b79",
        "dress": "#5e3f78", "dress_light": "#7d5d99", "dress_dark": "#422a58", "trim": "#e0aa42", "trim2": "#c4552d",
        "blouse": "#d9c7a5", "blouse_shade": "#c5b28d", "apron": "#a6b89f", "apron_shade": "#7e9079", "stitch": "#5a6a50", "tie": "#70805f",
        "pouch": "#98604a", "pouch_dark": "#6c3f2f", "pouch_light": "#d8b48a", "band": "#a76b4e", "band_light": "#c98e70", "band_dark": "#7c4a35",
        "kerchief": "#dca43c", "kerchief2": "#b0502a", "boots": "#674936", "boots_dark": "#432c1f", "sock": "#e8dcc0", "sock2": "#c4552d",
        "motif": "pumpkin", "skirt_pattern": "tartan", "kerchief_pattern": "dots",
    },
    "winter": {
        "hat": "felt", "hat_base": "#453c56", "hat_dark": "#2f283c", "hat_light": "#605674",
        "dress": "#7a3552", "dress_light": "#9d5774", "dress_dark": "#55233a", "trim": "#f6efe2", "trim2": "#c9a6b4",
        "blouse": "#dfd1b4", "blouse_shade": "#cbbd9f", "apron": "#a3b3a0", "apron_shade": "#7c8d7b", "stitch": "#586850", "tie": "#6c7c5f",
        "pouch": "#935c47", "pouch_dark": "#683c2d", "pouch_light": "#d8b48a", "band": "#9c5f4a", "band_light": "#c08a72", "band_dark": "#734333",
        "kerchief": "#7d3f57", "kerchief2": "#f6efe2", "boots": "#5f4332", "boots_dark": "#3d291d", "sock": "#f7f2e8", "sock2": "#e6dccb",
        "motif": "snowflake", "skirt_pattern": "fairisle", "kerchief_pattern": "none",
    },
}


def rgb(color):
    color = color.lstrip("#")
    return np.array([int(color[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])


def rgba255(color, alpha=255):
    color = color.lstrip("#")
    return tuple(int(color[i:i + 2], 16) for i in (0, 2, 4)) + (alpha,)


def mix(a, b, t):
    return rgb(a) * (1 - t) + rgb(b) * t if isinstance(a, str) else a * (1 - t) + b * t


def mix_hex(a, b, t):
    value = rgb(a) * (1 - t) + rgb(b) * t
    return "#" + "".join(f"{int(round(channel * 255)):02x}" for channel in value)


class Patch:
    """One rectangle of the sheet while it is being painted."""

    def __init__(self, name, seed):
        x0, y0, x1, y1 = LAYOUT["regions"][name]
        self.name = name
        self.rect = (x0, y0, x1, y1)
        self.w = (x1 - x0) * SS
        self.h = (y1 - y0) * SS
        columns = (np.arange(self.w) + 0.5) / self.w
        rows = 1.0 - (np.arange(self.h) + 0.5) / self.h
        self.U, self.V = np.meshgrid(columns, rows)
        self.rng = np.random.default_rng(seed)
        self.color = np.zeros((self.h, self.w, 3))
        self.alpha = np.ones((self.h, self.w))

    def noise(self, cells_u, cells_v=None, smooth=True):
        """Soft random values in 0..1 with about cells_u blobs across."""
        cells_v = cells_v or max(2, int(round(cells_u * self.h / self.w)))
        small = self.rng.random((max(2, cells_v), max(2, int(cells_u))))
        image = Image.fromarray((small * 255).astype(np.uint8))
        image = image.resize((self.w, self.h), Image.BICUBIC if smooth else Image.NEAREST)
        return np.asarray(image, dtype=np.float64) / 255.0

    def grain(self):
        """Fine soft grain, a few pixels wide (white noise would triple the size of the PNG and shimmer when small)."""
        return self.noise(self.w // (4 * SS), self.h // (4 * SS))

    def fill(self, color):
        self.color[:] = rgb(color)

    def shade(self, factor):
        """Multiply the colour by a per-pixel factor."""
        self.color *= np.clip(factor, 0.0, 2.0)[..., None]

    def blend(self, color, amount):
        amount = np.clip(amount, 0.0, 1.0)[..., None]
        self.color = self.color * (1 - amount) + rgb(color) * amount

    def cloth(self, color, weave=0.035, grain=0.03, blotch=0.03, thread=3.0):
        """A woven cloth: a fine crosshatch, a little grain, slow changes of tone."""
        self.fill(color)
        x = self.U * self.w
        y = self.V * self.h
        hatch = np.sin(x * math.pi / thread) * np.sin(y * math.pi / thread)
        self.shade(1.0 + weave * hatch + grain * (self.grain() - 0.5) + blotch * (self.noise(7) - 0.5) * 2)

    def image(self):
        data = np.dstack([np.clip(self.color, 0, 1), np.clip(self.alpha, 0, 1)])
        return Image.fromarray((data * 255 + 0.5).astype(np.uint8), "RGBA")

    def load(self, image):
        data = np.asarray(image.convert("RGBA"), dtype=np.float64) / 255.0
        self.color = data[..., :3]
        self.alpha = data[..., 3]

    def draw(self, painter):
        """Run painter(draw, P) with a PIL drawing surface; P(u, v) gives pixel coordinates."""
        image = self.image()
        overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
        painter(ImageDraw.Draw(overlay), lambda u, v: (u * self.w, (1.0 - v) * self.h))
        self.load(Image.alpha_composite(image, overlay))

    def px(self, length):
        """A length given in final-sheet pixels, in painting pixels."""
        return length * SS


def dashes(draw, start, end, dash, gap, width, color):
    """A line of stitches from start to end (pixel coordinates)."""
    length = math.dist(start, end)
    if length < 1e-6:
        return
    direction = ((end[0] - start[0]) / length, (end[1] - start[1]) / length)
    position = 0.0
    while position < length:
        stop = min(length, position + dash)
        draw.line([(start[0] + direction[0] * position, start[1] + direction[1] * position),
                   (start[0] + direction[0] * stop, start[1] + direction[1] * stop)], fill=color, width=int(round(width)))
        position += dash + gap


def stitched_frame(patch, inset_u, inset_v, color, sides="lrtb", dash=5, gap=4, width=1.6):
    def painter(draw, P):
        corners = {"bl": P(inset_u, inset_v), "br": P(1 - inset_u, inset_v), "tl": P(inset_u, 1 - inset_v), "tr": P(1 - inset_u, 1 - inset_v)}
        lines = {"l": ("bl", "tl"), "r": ("br", "tr"), "t": ("tl", "tr"), "b": ("bl", "br")}
        for side in sides:
            a, c = lines[side]
            dashes(draw, corners[a], corners[c], patch.px(dash), patch.px(gap), patch.px(width), rgba255(color))
    patch.draw(painter)


def flower(draw, center, radius, petals, color, heart, turn=0.0, petal_width=0.62):
    for k in range(petals):
        angle = turn + math.tau * k / petals
        cx = center[0] + math.cos(angle) * radius * 0.55
        cy = center[1] + math.sin(angle) * radius * 0.55
        r = radius * petal_width * 0.75
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    r = radius * 0.3
    draw.ellipse([center[0] - r, center[1] - r, center[0] + r, center[1] + r], fill=heart)


def leaf(draw, base, angle, length, width, color, vein=None):
    """A pointed leaf from base, along angle (radians, screen space with y down)."""
    forward = (math.cos(angle), math.sin(angle))
    side = (-forward[1], forward[0])
    points = []
    for t in np.linspace(0, 1, 9):
        half = width * math.sin(math.pi * t) ** 0.8 * (1 - 0.35 * t)
        points.append((base[0] + forward[0] * length * t + side[0] * half, base[1] + forward[1] * length * t + side[1] * half))
    for t in np.linspace(1, 0, 9):
        half = width * math.sin(math.pi * t) ** 0.8 * (1 - 0.35 * t)
        points.append((base[0] + forward[0] * length * t - side[0] * half, base[1] + forward[1] * length * t - side[1] * half))
    draw.polygon(points, fill=color)
    if vein:
        draw.line([base, (base[0] + forward[0] * length * 0.9, base[1] + forward[1] * length * 0.9)], fill=vein, width=max(1, int(width * 0.14)))


def crescent(draw, center, radius, color, clear):
    draw.ellipse([center[0] - radius, center[1] - radius, center[0] + radius, center[1] + radius], fill=color)
    shift = radius * 0.42
    inner = radius * 0.82
    draw.ellipse([center[0] - inner + shift, center[1] - inner - shift * 0.25, center[0] + inner + shift, center[1] + inner - shift * 0.25], fill=clear)


def star(draw, center, radius, color, points=4, pinch=0.42, turn=0.0):
    shape = []
    for k in range(points * 2):
        r = radius if k % 2 == 0 else radius * pinch
        angle = turn + math.pi * k / points - math.pi / 2
        shape.append((center[0] + math.cos(angle) * r, center[1] + math.sin(angle) * r))
    draw.polygon(shape, fill=color)


# ----------------------------------------------------------------------------------------------------------------------
# materials
# ----------------------------------------------------------------------------------------------------------------------
def straw(patch, S, coils, around, darker=1.0):
    """Plaited straw: coils along u (one beside the next in v), each a row of slanted plaits."""
    patch.fill(S["hat_base"])
    v = patch.V * coils
    row = np.floor(v)
    within = v - row
    slant = np.where(row % 2 == 0, 1.0, -1.0)
    plait = np.sin((patch.U * around + slant * within * 0.9 + row * 0.37) * math.tau)
    tone = 0.5 + 0.5 * plait
    patch.blend(S["hat_light"], 0.55 * tone * np.sin(within * math.pi) ** 0.7)
    patch.blend(S["hat_dark"], 0.75 * (1 - np.sin(within * math.pi) ** 0.35))
    patch.blend(S["hat_dark"], 0.22 * (1 - tone) ** 2)
    patch.shade(1.0 + 0.07 * (patch.noise(9) - 0.5) * 2 + 0.05 * (patch.grain() - 0.5))
    patch.shade(np.full(patch.U.shape, darker))


def felt(patch, S, darker=1.0):
    """Old wool felt: mottled, a little worn, with short fibres."""
    patch.fill(S["hat_base"])
    patch.blend(S["hat_light"], 0.45 * patch.noise(6) ** 2)
    patch.blend(S["hat_dark"], 0.5 * patch.noise(11) ** 2.2)
    fibres = patch.noise(patch.w // 5, patch.h // 2)
    patch.shade(1.0 + 0.09 * (fibres - 0.5) + 0.05 * (patch.grain() - 0.5))
    patch.shade(np.full(patch.U.shape, darker))


def hat_material(patch, S, coils, around, darker=1.0):
    if S["hat"] == "straw":
        straw(patch, S, coils, around, darker)
    else:
        felt(patch, S, darker)


def knit(patch, color, light, ribs, rows, cable=False):
    """Knitted wool: columns of little V stitches; cable=True twists every third column pair."""
    patch.fill(color)
    x = patch.U * ribs
    y = patch.V * rows
    column = np.floor(x)
    fx = x - column
    vee = np.abs(fx - 0.5) * 2.0
    stitch = np.sin((y + vee * 0.55) * math.tau)
    patch.blend(light, 0.30 * (0.5 + 0.5 * stitch) * (1 - vee ** 2))
    patch.shade(1.0 - 0.16 * vee ** 3)
    if cable:
        band = (column % 4 == 1) | (column % 4 == 2)
        twist = np.sin((patch.V * rows / 5.0 + np.where(column % 4 == 1, 0.0, 0.5)) * math.tau)
        patch.shade(1.0 + np.where(band, 0.10 * twist, -0.05))
    patch.shade(1.0 + 0.05 * (patch.grain() - 0.5) + 0.04 * (patch.noise(6) - 0.5) * 2)


# ----------------------------------------------------------------------------------------------------------------------
# the rectangles
# ----------------------------------------------------------------------------------------------------------------------
def paint_hat_brim_top(S, seed):
    patch = Patch("hat_brim_top", seed)
    hat_material(patch, S, coils=13, around=110)
    # in the crown's shade near the head, lighter and worn towards the edge
    patch.shade(0.80 + 0.24 * np.clip(patch.V / 0.32, 0, 1) ** 0.8)
    patch.blend(S["hat_light"], (0.25 if S["hat"] == "straw" else 0.12) * np.clip((patch.V - 0.86) / 0.14, 0, 1))
    if S["hat"] == "felt":
        stitched_frame(patch, 0.0, 0.055, mix_hex(S["hat_light"], THREAD, 0.35), sides="t", dash=6, gap=5, width=1.4)
    return patch


def paint_hat_brim_under(S, seed):
    patch = Patch("hat_brim_under", seed)
    hat_material(patch, S, coils=13, around=66, darker=0.80)
    patch.shade(0.82 + 0.2 * np.clip(patch.V / 0.5, 0, 1))
    patch.blend("#3a2f52", np.full(patch.U.shape, 0.10))
    return patch


def paint_hat_crown(S, seed):
    patch = Patch("hat_crown", seed)
    hat_material(patch, S, coils=17, around=64)
    patch.shade(0.86 + 0.16 * np.clip(patch.V / 0.14, 0, 1))
    # creases where the felt or straw has slumped
    crease = np.sin((patch.U * 3 + patch.V * 0.9) * math.tau) * np.clip(patch.V * 2, 0, 1)
    patch.shade(1.0 + 0.05 * crease)
    patch.blend(S["hat_light"], 0.18 * np.clip((patch.V - 0.6) / 0.4, 0, 1))
    return patch


def paint_hat_patch(S, seed):
    """The sewn patch on her first hat: a square of the season's cloth with long pale stitches, cut out of its rectangle."""
    patch = Patch("hat_patch", seed)
    cloth = mix_hex(S["dress"], S["hat_base"], 0.2) if S["hat"] == "felt" else S["dress"]
    patch.cloth(cloth, weave=0.06, thread=2.5)
    if S["skirt_pattern"] in ("gingham", "tartan"):
        column = (np.floor(patch.U * 6) % 2 == 0).astype(float)
        row = (np.floor(patch.V * 8) % 2 == 0).astype(float)
        patch.blend(S["dress_light"], 0.3 * column + 0.3 * row)
    inside = (np.abs(patch.U - 0.5) < 0.36) & (np.abs(patch.V - 0.5) < 0.38)
    patch.alpha = inside.astype(float)

    def painter(draw, P):
        thread = rgba255(THREAD)
        width = int(patch.px(2.2))
        reach = 0.09
        for k in range(5):
            u = 0.2 + 0.15 * k
            for v in (0.12, 0.88):
                draw.line([P(u, v - reach), P(u + 0.03, v + reach)], fill=thread, width=width)
            v = 0.2 + 0.15 * k
            for u in (0.14, 0.86):
                draw.line([P(u - reach, v), P(u + reach, v + 0.03)], fill=thread, width=width)
    patch.draw(painter)
    return patch


def paint_hat_band(S, seed):
    patch = Patch("hat_band", seed)
    patch.cloth(S["band"], weave=0.07, thread=2.5)
    patch.shade(0.88 + 0.2 * np.sin(patch.V * math.pi) ** 0.6)
    patch.blend(S["band_light"], 0.55 * (np.abs(patch.V - 0.5) > 0.4))
    stitched_frame(patch, 0.0, 0.2, THREAD, sides="tb", dash=4, gap=4, width=1.2)
    return patch


def paint_hat_cord(S, seed):
    patch = Patch("hat_cord", seed)
    patch.fill("#a47c48")
    strand = np.where(patch.V > 0.5, 1.0, -1.0)
    within = np.where(patch.V > 0.5, (patch.V - 0.5) * 2, patch.V * 2)
    twist = np.sin((patch.U * 80 + strand * within * 0.9) * math.tau)
    patch.blend("#d8b77c", 0.5 * (0.5 + 0.5 * twist))
    patch.blend("#6d4d2a", 0.6 * (0.5 - 0.5 * twist) ** 2)
    patch.shade(0.62 + 0.5 * np.sin(within * math.pi) ** 0.7)
    return patch


def paint_hat_bow(S, seed):
    patch = Patch("hat_bow", seed)
    patch.cloth(S["band"], weave=0.07, thread=2.5)
    # folds run from the knot out into each loop
    side = np.where(patch.U < 0.4, patch.U / 0.4, np.where(patch.U > 0.6, (patch.U - 0.6) / 0.4, 0.5))
    patch.shade(0.9 + 0.12 * np.sin(side * math.tau * 3) * np.sin(patch.V * math.pi))
    patch.blend(S["band_light"], 0.3 * np.sin(patch.V * math.pi) ** 3)
    patch.blend(S["band_dark"], 0.55 * ((patch.U > 0.4) & (patch.U < 0.6)))
    return patch


def paint_hat_sprig(S, seed, name):
    patch = Patch("hat_sprig", seed)
    patch.fill({"spring": "#f4b6c6", "summer": "#f2d36b", "autumn": "#d8742c", "winter": "#3d6b45"}[name])
    patch.alpha[:] = 0.0

    def painter(draw, P):
        w, h = patch.w, patch.h
        stem = rgba255("#5f7a3a")
        base = P(0.5, 0.02)
        if name == "spring":  # a twig of cherry blossom
            twig = rgba255("#6b4a35")
            draw.line([base, P(0.46, 0.4), P(0.36, 0.78)], fill=twig, width=int(patch.px(3)), joint="curve")
            draw.line([P(0.46, 0.4), P(0.7, 0.72)], fill=twig, width=int(patch.px(2.4)))
            for u, v, r, turn in ((0.34, 0.8, 0.15, 0.2), (0.7, 0.74, 0.14, 0.9), (0.52, 0.56, 0.13, 0.5), (0.24, 0.52, 0.10, 0.1), (0.8, 0.44, 0.09, 0.7), (0.5, 0.9, 0.08, 0.3)):
                flower(draw, P(u, v), r * w, 5, rgba255("#f7bfd0"), rgba255("#e0607e"), turn)
                flower(draw, P(u, v), r * w * 0.62, 5, rgba255("#fde6ec"), rgba255("#e0607e"), turn + 0.3)
            for u, v, angle in ((0.6, 0.3, -0.5), (0.36, 0.28, -2.6)):
                leaf(draw, P(u, v), angle, 0.2 * w, 0.06 * w, rgba255("#8fbf62"), rgba255("#5f8f3f"))
        elif name == "summer":  # a little sunflower with lavender
            for u in (0.2, 0.32):
                draw.line([base, P(u, 0.9)], fill=stem, width=int(patch.px(2)))
                for k in range(7):
                    cx, cy = P(u + 0.01 * math.sin(k), 0.5 + k * 0.06)
                    r = 0.035 * w
                    draw.ellipse([cx - r, cy - r * 1.3, cx + r, cy + r * 1.3], fill=rgba255("#8f78d6"))
            draw.line([base, P(0.6, 0.5)], fill=stem, width=int(patch.px(3)))
            leaf(draw, P(0.56, 0.22), -0.3, 0.24 * w, 0.08 * w, rgba255("#6f9c45"), rgba255("#4d7430"))
            center = P(0.62, 0.58)
            for k in range(14):
                angle = math.tau * k / 14
                leaf(draw, (center[0] + math.cos(angle) * 0.07 * w, center[1] + math.sin(angle) * 0.07 * w), angle, 0.19 * w, 0.045 * w, rgba255("#f6c93a"))
            r = 0.1 * w
            draw.ellipse([center[0] - r, center[1] - r, center[0] + r, center[1] + r], fill=rgba255("#6b4424"))
            r = 0.06 * w
            draw.ellipse([center[0] - r, center[1] - r, center[0] + r, center[1] + r], fill=rgba255("#8a5a2e"))
        elif name == "autumn":  # maple leaves and an acorn
            for (u, v), size, turn, color in (((0.36, 0.62), 0.3, -0.25, "#d9642a"), ((0.68, 0.56), 0.26, 0.45, "#e9a633"), ((0.52, 0.3), 0.2, 0.1, "#b8432a")):
                center = P(u, v)
                for k in range(5):
                    angle = -math.pi / 2 + turn + (k - 2) * 0.62
                    leaf(draw, center, angle, size * w * (1.0 if k == 2 else 0.82 if k in (1, 3) else 0.6), size * w * 0.2, rgba255(color), rgba255(mix_hex(color, "#5a2a1a", 0.45)))
                draw.line([center, (center[0] - math.sin(turn) * size * w * 0.5, center[1] + math.cos(turn) * size * w * 0.5)], fill=rgba255("#6b4a35"), width=int(patch.px(2)))
            cx, cy = P(0.2, 0.2)
            r = 0.07 * w
            draw.ellipse([cx - r, cy - r * 1.25, cx + r, cy + r * 1.25], fill=rgba255("#b98545"))
            draw.pieslice([cx - r * 1.15, cy - r * 1.6, cx + r * 1.15, cy - r * 0.1], 180, 360, fill=rgba255("#6d4a2a"))
        else:  # holly and berries with a pine twig
            draw.line([base, P(0.3, 0.86)], fill=rgba255("#5a4030"), width=int(patch.px(2.4)))
            for k in range(9):
                u, v = 0.5 + (0.3 - 0.5) * (0.2 + k * 0.09), 0.02 + 0.84 * (0.2 + k * 0.09)
                for sign in (-1, 1):
                    leaf(draw, P(u, v), -math.pi / 2 + sign * 1.0, 0.16 * w, 0.014 * w, rgba255("#3f7250"))
            for (u, v), angle in (((0.62, 0.36), -0.5), ((0.58, 0.4), -1.5), ((0.6, 0.36), 0.55)):
                tip = P(u, v)
                points = []
                length, width = 0.34 * w, 0.1 * w
                forward = (math.cos(angle), math.sin(angle))
                side = (-forward[1], forward[0])
                for t in np.linspace(0, 1, 13):
                    half = width * math.sin(math.pi * t) ** 0.6 * (1.0 + 0.3 * math.cos(t * math.pi * 6))
                    points.append((tip[0] + forward[0] * length * t + side[0] * half, tip[1] + forward[1] * length * t + side[1] * half))
                for t in np.linspace(1, 0, 13):
                    half = width * math.sin(math.pi * t) ** 0.6 * (1.0 + 0.3 * math.cos(t * math.pi * 6))
                    points.append((tip[0] + forward[0] * length * t - side[0] * half, tip[1] + forward[1] * length * t - side[1] * half))
                draw.polygon(points, fill=rgba255("#2f6b45"))
                draw.line([tip, (tip[0] + forward[0] * length * 0.9, tip[1] + forward[1] * length * 0.9)], fill=rgba255("#57966a"), width=int(patch.px(1.6)))
            for u, v in ((0.56, 0.34), (0.66, 0.3), (0.6, 0.24)):
                cx, cy = P(u, v)
                r = 0.06 * w
                draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba255("#c8322e"))
                draw.ellipse([cx - r * 0.5, cy - r * 0.6, cx - r * 0.05, cy - r * 0.15], fill=rgba255("#f0908a"))
    patch.draw(painter)
    return patch


def paint_feather(S, seed):
    patch = Patch("feather", seed)
    patch.fill("#dccbff")
    patch.alpha[:] = 0.0

    def painter(draw, P):
        w = patch.w
        outline = []
        for t in np.linspace(0.06, 1.0, 24):
            half = 0.42 * math.sin(math.pi * t ** 0.75) ** 0.8 * (1 - 0.25 * t)
            outline.append(P(0.5 - half, 0.04 + 0.92 * t))
        for t in np.linspace(1.0, 0.06, 24):
            half = 0.36 * math.sin(math.pi * t ** 0.75) ** 0.8 * (1 - 0.25 * t)
            outline.append(P(0.5 + half, 0.04 + 0.92 * t))
        draw.polygon(outline, fill=rgba255("#d9c6ff"))
        for k in range(16):
            t = 0.1 + k * 0.055
            for sign in (-1, 1):
                draw.line([P(0.5, 0.04 + 0.92 * t), P(0.5 + sign * 0.36 * math.sin(math.pi * t ** 0.75), 0.04 + 0.92 * t + 0.08)], fill=rgba255("#f4ecff", 200), width=int(patch.px(1.2)))
        draw.line([P(0.5, 0.0), P(0.5, 0.95)], fill=rgba255("#fbf7ff"), width=int(patch.px(2)))
    patch.draw(painter)
    patch.blend("#a887f0", 0.35 * np.clip(1 - patch.V * 1.4, 0, 1))
    return patch


def cloth_pattern(patch, S, pattern, scale_u, scale_v):
    """The season's print over a cloth already painted: dots, gingham, tartan."""
    if pattern == "dots":
        x = patch.U * scale_u
        y = patch.V * scale_v
        offset = (np.floor(y) % 2) * 0.5
        distance = np.hypot((x + offset) % 1.0 - 0.5, y % 1.0 - 0.5)
        patch.blend(S["kerchief2"], 1.0 * (distance < 0.2))
    elif pattern == "gingham":
        column = (np.floor(patch.U * scale_u) % 2 == 0).astype(float)
        row = (np.floor(patch.V * scale_v) % 2 == 0).astype(float)
        patch.blend(S["kerchief2"], 0.42 * column + 0.42 * row)


def paint_kerchief(S, seed, name):
    patch = Patch("kerchief", seed)
    patch.cloth(S["kerchief"], weave=0.04)
    if name == "winter":  # the scarf takes its place
        patch.alpha[:] = 0.0
        return patch
    roll = patch.V > 0.5
    cloth_pattern(patch, S, S["kerchief_pattern"], 22, 6.6)
    # the roll is round: light on top, dark underneath; the knot and ends are flat cloth with a hem
    around = np.where(roll, (patch.V - 0.5) / 0.5, 0.5)
    patch.shade(np.where(roll, 0.93 + 0.12 * np.sin(around * math.tau - 0.6), 1.0))
    patch.shade(np.where(roll, 1.0, 0.94 + 0.08 * patch.V / 0.5))
    return patch


# how far the autumn hem's ribbon, rickrack and leaves are mixed into the skirt (0 = the trim's own colour)
HEM_CALM = {"autumn": (0.50, 0.55, 0.45)}
# the waistband, bow, straps and the bib's binding: the season's "tie" sage taken this far towards a deep moss, so that the
# band is a line of its own between the blouse and the pale apron
TIE_DEEP = ("#2f3a26", 0.22)


FAR_SKIRT_DEEP = 0.70   # the far copy's plain skirt: the dress colour taken this far towards its dark


def tie_color(S):
    return mix_hex(S["tie"], TIE_DEEP[0], TIE_DEEP[1])


def paint_skirt_far(S, seed):
    """The far copy's skirt: the dress colour, plain and a step deeper, with nothing drawn on it."""
    patch = Patch("skirt_far", seed)
    patch.fill(mix_hex(S["dress"], S["dress_dark"], FAR_SKIRT_DEEP))
    patch.shade(0.95 + 0.08 * patch.V)
    return patch


def paint_skirt(S, seed, name):
    patch = Patch("skirt", seed)
    patch.cloth(S["dress"], weave=0.04, blotch=0.04)
    theta = patch.U * math.tau
    drop = 1.0 - patch.V
    flare = 1.0 - (1.0 - drop) ** 1.8
    pattern = S["skirt_pattern"]
    if pattern == "gingham":
        column = (np.floor(patch.U * 56) % 2 == 0).astype(float)
        row = (np.floor(patch.V * 28) % 2 == 0).astype(float)
        patch.blend(S["dress_light"], 0.20 * column + 0.20 * row)
    elif pattern == "tartan":
        for count, width, color, amount in ((16, 0.16, S["dress_dark"], 0.5), (16, 0.03, S["trim"], 0.55), (32, 0.022, S["trim2"], 0.4)):
            for coordinate, n in ((patch.U, count), (patch.V, count // 2)):
                band = np.abs((coordinate * n) % 1.0 - 0.5) < width / 2
                patch.blend(color, amount * band)
    # the folds: bright ridges, shaded valleys, stronger towards the hem
    wave = np.cos(8 * theta + 0.4) + 0.35 * np.cos(16 * theta + 1.3)
    patch.shade(1.0 + 0.11 * wave * flare ** 1.2)
    patch.blend(S["dress_dark"], 0.30 * np.clip(-wave, 0, 1) * flare ** 1.5)
    # shaded under the waistband and the apron, a little lighter towards the hem
    patch.shade(0.86 + 0.14 * np.clip(drop / 0.12, 0, 1))
    patch.shade(0.97 + 0.07 * drop)

    def painter(draw, P):
        w, h = patch.w, patch.h
        trim = rgba255(S["trim"])
        second = rgba255(S["trim2"])
        if name == "winter":  # a knitted-in band of snowflakes between two rows of diamonds
            for v in (0.215, 0.075):
                draw.line([P(0, v), P(1, v)], fill=trim, width=int(patch.px(2)))
            for k in range(48):
                u = (k + 0.5) / 48
                star(draw, P(u, 0.145), 0.016 * h * 2.4 if k % 2 == 0 else 0.008 * h * 2.4, trim, points=4 if k % 2 else 6, pinch=0.3)
            for k in range(96):
                u = (k + 0.5) / 96
                for v in (0.24, 0.05):
                    star(draw, P(u, v), 0.012 * h, second, points=2, pinch=0.9, turn=math.pi / 4)
        else:
            # a ribbon near the hem with a row of rickrack above it. In autumn both were the brightest thing she wore (gold on violet) and read
            # before the apron did: there they are mixed well into the skirt's colour and drawn finer (HEM_CALM), a hem that is seen second
            calm = HEM_CALM.get(name)
            ribbon = rgba255(mix_hex(S["trim"], S["dress"], calm[0])) if calm else trim
            rickrack = rgba255(mix_hex(S["trim"], S["dress_light"], calm[1])) if calm else second
            draw.rectangle([*P(0, 0.135 if not calm else 0.128), *P(1, 0.095 if not calm else 0.102)], fill=ribbon)
            points = []
            for k in range(161):
                u = k / 160
                points.append(P(u, 0.19 + (0.022 if k % 2 == 0 else -0.022) * (0.75 if calm else 1.0)))
            draw.line(points, fill=rickrack, width=int(patch.px(1.9 if calm else 2.6)), joint="curve")
            if name == "spring":  # little embroidered flowers above the rickrack
                for k in range(16):
                    u = (k + 0.5) / 16
                    center = P(u, 0.3 + 0.02 * math.sin(k * 2.1))
                    leaf(draw, center, 2.4, 0.045 * h, 0.014 * h, rgba255("#9cc87a"))
                    leaf(draw, center, 0.7, 0.045 * h, 0.014 * h, rgba255("#9cc87a"))
                    flower(draw, center, 0.034 * h, 5, rgba255("#fbe9ef"), rgba255("#f1c453"), k * 0.5)
            elif name == "summer":
                draw.rectangle([*P(0, 0.07), *P(1, 0.055)], fill=trim)
            elif name == "autumn":
                for k in range(24):
                    u = (k + 0.5) / 24
                    leaf(draw, P(u, 0.265), -math.pi / 2 + (0.5 if k % 2 else -0.5), 0.05 * h, 0.017 * h,
                         rgba255(mix_hex(S["trim2"] if k % 2 else S["trim"], S["dress"], calm[2])))
    patch.draw(painter)
    patch.shade(1.0 + 0.05 * wave * flare ** 1.2)
    return patch


def paint_petticoat(S, seed):
    patch = Patch("petticoat", seed)
    patch.cloth("#fbf5e8", weave=0.03)
    patch.shade(0.84 + 0.16 * np.clip((1 - patch.V) / 0.5, 0, 1))
    # a scalloped lace edge with eyelets
    scallops = 40
    x = (patch.U * scallops) % 1.0 - 0.5
    edge = 0.20 * (1.0 - np.sqrt(np.clip(1.0 - (x * 2) ** 2, 0, 1))) + 0.03
    patch.alpha = (patch.V > edge).astype(float)
    eyelet = np.hypot(x * 1.0, (patch.V - 0.3) * (patch.h / patch.w) * scallops)
    patch.alpha *= (eyelet > 0.13).astype(float)
    patch.blend("#e3d8c2", 0.6 * ((patch.V > 0.42) & (patch.V < 0.47)))
    return patch


def embroider(draw, P, patch, center_uv, size, motif, S):
    """The season's little picture, stitched: a sprout, a sunflower, a pumpkin, a snowflake; always under a crescent moon."""
    cx, cy = P(*center_uv)
    crescent(draw, (cx, cy - size * 0.95), size * 0.42, rgba255("#7a5cc0"), rgba255(S["apron"]))
    if motif == "sprout":
        green = rgba255("#6f9f4a")
        draw.line([(cx, cy + size * 0.7), (cx, cy - size * 0.1)], fill=green, width=int(patch.px(2.2)))
        leaf(draw, (cx, cy - size * 0.05), -math.pi / 2 - 0.9, size * 0.75, size * 0.24, green)
        leaf(draw, (cx, cy - size * 0.05), -math.pi / 2 + 0.9, size * 0.75, size * 0.24, green)
        draw.arc([cx - size * 0.6, cy + size * 0.5, cx + size * 0.6, cy + size * 0.95], 180, 360, fill=rgba255("#a0704c"), width=int(patch.px(2)))
    elif motif == "sunflower":
        for k in range(12):
            angle = math.tau * k / 12
            leaf(draw, (cx + math.cos(angle) * size * 0.2, cy + size * 0.2 + math.sin(angle) * size * 0.2), angle, size * 0.5, size * 0.13, rgba255("#eeb93a"))
        r = size * 0.24
        draw.ellipse([cx - r, cy + size * 0.2 - r, cx + r, cy + size * 0.2 + r], fill=rgba255("#7a4e28"))
    elif motif == "pumpkin":
        orange = rgba255("#d9742a")
        for shift, wide in ((-0.34, 0.36), (0.34, 0.36), (0.0, 0.42)):
            draw.ellipse([cx + (shift - wide) * size, cy - size * 0.15, cx + (shift + wide) * size, cy + size * 0.75], fill=orange, outline=rgba255("#a8501c"), width=int(patch.px(1.2)))
        draw.line([(cx, cy - size * 0.12), (cx + size * 0.12, cy - size * 0.4)], fill=rgba255("#6f8a3a"), width=int(patch.px(2.4)))
    else:
        blue = rgba255("#8fb3d9")
        for k in range(6):
            angle = math.tau * k / 6
            tip = (cx + math.cos(angle) * size * 0.62, cy + size * 0.25 + math.sin(angle) * size * 0.62)
            draw.line([(cx, cy + size * 0.25), tip], fill=blue, width=int(patch.px(2)))
            for sign in (-1, 1):
                mid = (cx + math.cos(angle) * size * 0.38, cy + size * 0.25 + math.sin(angle) * size * 0.38)
                draw.line([mid, (mid[0] + math.cos(angle + sign * 0.9) * size * 0.2, mid[1] + math.sin(angle + sign * 0.9) * size * 0.2)], fill=blue, width=int(patch.px(1.6)))


def paint_apron_panel(S, seed):
    patch = Patch("apron_panel", seed)
    patch.cloth(S["apron"], weave=0.06, thread=3.5, blotch=0.05)
    # the tool pouch on her right hip (the left of this panel) casts a soft shade; the gathered top creases
    along = np.clip((0.78 - patch.V) / 0.35, 0, 1)
    du = np.clip((np.abs(patch.U - (0.27 + 0.05 * along)) - (0.135 - 0.03 * along)) / 0.04, 0, 1)
    dv = np.clip(np.maximum(patch.V - 0.80, 0.40 - patch.V) / 0.05, 0, 1)
    patch.blend(S["apron_shade"], 0.6 * (1 - np.clip(np.hypot(du, dv), 0, 1)))
    gathers = np.sin(patch.U * 30 * math.pi) * np.clip((patch.V - 0.80) / 0.20, 0, 1) * (np.abs(patch.U - 0.5) < 0.38)
    patch.shade(1.0 + 0.08 * gathers)
    patch.blend(S["apron_shade"], 0.30 * np.clip(-gathers, 0, 1))
    patch.shade(0.92 + 0.11 * np.clip((1 - patch.V) / 0.3, 0, 1))
    # long soft folds down the cloth
    patch.shade(1.0 + 0.035 * np.sin(patch.U * 9 * math.pi + 0.6) * np.clip((0.8 - patch.V) / 0.5, 0, 1))
    stitched_frame(patch, 0.03, 0.03, S["stitch"], sides="lrb", dash=6, gap=4, width=1.8)

    def painter(draw, P):
        embroider(draw, P, patch, (0.5, 0.15), patch.h * 0.06, S["motif"], S)
        # a hem band in the deeper sage of the ties, so that the apron's edge reads from afar
        draw.rectangle([*P(0.0, 0.105), *P(1.0, 0.045)], fill=rgba255(tie_color(S), 250))
    patch.draw(painter)
    # a few garden smudges near the hem
    smudge = np.clip(patch.noise(5) - 0.62, 0, 1) * 3 * np.clip((0.35 - patch.V) / 0.35, 0, 1)
    patch.blend("#6f5a3c", 0.35 * smudge)
    return patch


def paint_apron_bib(S, seed):
    patch = Patch("apron_bib", seed)
    patch.cloth(S["apron"], weave=0.06, thread=3.5)
    patch.shade(0.94 + 0.08 * patch.V)
    binding = (np.abs(patch.U - 0.5) > 0.5 - 0.085) | (patch.V > 1.0 - 0.07)
    patch.blend(tie_color(S), 0.96 * binding)
    stitched_frame(patch, 0.12, 0.10, S["stitch"], sides="lrt", dash=6, gap=4, width=1.8)

    def painter(draw, P):
        cx, cy = P(0.5, 0.56)
        size = patch.w * 0.17
        crescent(draw, (cx - size * 0.15, cy), size * 0.8, rgba255("#7a5cc0"), rgba255(S["apron"]))
        star(draw, (cx + size * 0.55, cy - size * 0.35), size * 0.34, rgba255("#e9b872"))
        star(draw, (cx + size * 0.75, cy + size * 0.45), size * 0.2, rgba255("#e9b872"))
    patch.draw(painter)
    return patch


def paint_pocket(S, seed):
    """The tool pouch: earth leather, a pale turned edge at its mouth, a closing strap with a brass stud."""
    patch = Patch("pocket", seed)
    patch.fill(S["pouch"])
    patch.blend(S["pouch_dark"], 0.45 * patch.noise(6) ** 2)
    patch.shade(1.0 + 0.09 * (patch.noise(18) - 0.5) + 0.04 * (patch.grain() - 0.5))
    patch.shade(0.84 + 0.22 * patch.V)
    # the sides turn away from the light
    patch.shade(1.0 - 0.16 * np.clip((np.abs(patch.U - 0.5) - 0.38) / 0.12, 0, 1))
    mouth = patch.V > 0.80
    patch.blend(S["pouch_light"], 0.94 * mouth)
    patch.blend(S["pouch_dark"], 0.55 * (np.abs(patch.V - 0.80) < 0.012))
    stitched_frame(patch, 0.085, 0.08, THREAD, sides="lrb", dash=5, gap=4, width=1.5)

    def painter(draw, P):
        dashes(draw, P(0.07, 0.90), P(0.93, 0.90), patch.px(5), patch.px(4), patch.px(1.5), rgba255(S["pouch_dark"]))
        # the strap comes over the mouth and is held by a stud
        x0, y0 = P(0.44, 1.0)
        x1, y1 = P(0.56, 0.50)
        draw.rounded_rectangle([x0, y0, x1, y1], radius=patch.px(3), fill=rgba255(S["pouch_dark"]))
        cx, cy = P(0.5, 0.58)
        r = patch.px(3.4)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba255("#d9b25a"), outline=rgba255("#8a6a2c"), width=int(patch.px(0.9)))
    patch.draw(painter)
    return patch


def paint_bodice(S, seed, name):
    patch = Patch("bodice", seed)
    if name == "winter":
        knit(patch, S["blouse"], "#fbf6ea", ribs=56, rows=42, cable=True)
    else:
        patch.cloth(S["blouse"], weave=0.035)
    body = patch.V < 0.9
    # under the arms and at the waist the cloth is in shade; soft vertical creases
    side = np.maximum(np.cos(patch.U * math.tau), 0) ** 3 + np.maximum(-np.cos(patch.U * math.tau), 0) ** 3
    patch.blend(S["blouse_shade"], 0.5 * side * np.clip((patch.V - 0.3) / 0.4, 0, 1) * body)
    patch.blend(S["blouse_shade"], 0.45 * np.clip((0.2 - patch.V) / 0.2, 0, 1))
    patch.shade(1.0 + 0.03 * np.sin(patch.U * 40 * math.pi) * np.clip((0.4 - patch.V) / 0.4, 0, 1))

    def painter(draw, P):
        if name != "winter":  # a button placket down the front (u = 0.75 is her front)
            for du in (-0.012, 0.012):
                dashes(draw, P(0.75 + du, 0.0), P(0.75 + du, 0.88), patch.px(4), patch.px(4), patch.px(1.2), rgba255(S["blouse_shade"]))
            for k in range(5):
                cx, cy = P(0.75, 0.12 + k * 0.17)
                r = patch.px(3.2)
                draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba255("#a0704c"), outline=rgba255("#6d4a2a"), width=int(patch.px(0.8)))
        # the collar band, with a line of the dress colour
        draw.rectangle([*P(0, 1.0), *P(1, 0.9)], fill=rgba255(mix_hex(S["blouse"], "#ffffff", 0.3)))
        draw.line([P(0, 0.925), P(1, 0.925)], fill=rgba255(S["dress"]), width=int(patch.px(2)))
    patch.draw(painter)
    return patch


def paint_sleeve(S, seed, name):
    patch = Patch("sleeve", seed)
    if name == "winter":
        knit(patch, S["blouse"], "#fbf6ea", ribs=30, rows=30)
    else:
        patch.cloth(S["blouse"], weave=0.035)
    puff = patch.V > 0.3
    along = np.clip((patch.V - 0.3) / 0.7, 0, 1)  # 0 at the gathering, 1 at the shoulder
    # gathers fan out from the cuff and from the shoulder seam
    gathers = np.sin(patch.U * 22 * math.pi + 0.7 * np.sin(patch.V * 9))
    strength = np.clip((0.3 - along) / 0.3, 0, 1) + 0.6 * np.clip((along - 0.8) / 0.2, 0, 1)
    patch.shade(np.where(puff, 1.0 + 0.085 * gathers * strength, 1.0))
    patch.blend(S["blouse_shade"], np.where(puff, 0.35 * np.clip(-gathers, 0, 1) * strength, 0.0))
    # underneath (phi = -90 degrees, u = 0.75) the puff is in its own shade
    under = np.maximum(-np.sin(patch.U * math.tau), 0) ** 2
    patch.blend(S["blouse_shade"], 0.38 * under)
    # the rolled cuff: a band of the dress cloth with a pale hem
    cuff = ~puff
    patch.blend(S["dress"], 0.95 * cuff)
    patch.shade(np.where(cuff, 0.85 + 0.25 * np.sin(np.clip(patch.V / 0.3, 0, 1) * math.pi), 1.0))
    patch.blend(S["trim"], 0.9 * (cuff & (patch.V > 0.235) & (patch.V < 0.27)))
    return patch


def paint_apron_band(S, seed):
    patch = Patch("apron_band", seed)
    # the bib's straps (left third), the waistband, the bow and its hanging ends: a deeper sage than the apron's pale linen
    patch.cloth(tie_color(S), weave=0.06, thread=3.5)
    patch.shade(0.88 + 0.16 * np.sin(patch.V * math.pi) ** 0.6)
    patch.blend(S["apron"], 0.75 * (np.abs(np.abs(patch.V - 0.5) - 0.34) < 0.03) * (np.sin(patch.U * 150) > -0.2))
    return patch


def leather(patch, S):
    patch.fill(S["boots"])
    patch.blend(S["boots_dark"], 0.5 * patch.noise(8) ** 2)
    patch.shade(1.0 + 0.10 * (patch.noise(22) - 0.5) + 0.04 * (patch.grain() - 0.5))


def paint_boot_shaft(S, seed, name):
    patch = Patch("boot_shaft", seed)
    leather(patch, S)
    patch.shade(0.82 + 0.22 * np.clip(patch.V / 0.5, 0, 1))
    # a turned-down top with a stitched edge, and a pull loop's seam at the back (u = 0.25)
    patch.blend(mix_hex(S["boots"], "#e8c79a", 0.35), 0.9 * (patch.V > 0.86))
    stitched_frame(patch, 0.0, 0.17, mix_hex(S["boots"], THREAD, 0.6), sides="t", dash=4, gap=4, width=1.3)
    seam = np.abs(patch.U - 0.25) < 0.006
    patch.blend(S["boots_dark"], 0.7 * seam)
    # creases at the ankle and mud at the bottom
    patch.shade(1.0 - 0.10 * (np.sin(patch.V * 60) > 0.6) * np.clip((0.3 - patch.V) / 0.3, 0, 1))
    mud = np.clip(patch.noise(14) - 0.45, 0, 1) * 2.2 * np.clip((0.3 - patch.V) / 0.3, 0, 1)
    patch.blend("#7a6248" if name != "winter" else "#f1f3f6", 0.6 * mud)
    return patch


def paint_boot_foot(S, seed, name):
    patch = Patch("boot_foot", seed)
    leather(patch, S)
    # v runs heel to toe, u round the foot: 0.25 is the top, 0.75 the bottom
    top = 0.5 + 0.5 * np.sin(patch.U * math.tau)
    patch.shade(0.80 + 0.26 * top)
    # a toe cap with a stitched seam
    cap = patch.V > 0.74
    patch.blend(mix_hex(S["boots"], S["boots_dark"], 0.55), 0.85 * cap)
    seam = np.abs(patch.V - 0.74) < 0.012
    patch.blend(mix_hex(S["boots"], THREAD, 0.55), 0.8 * seam * (np.sin(patch.U * 90) > 0))
    patch.blend("#fff1d8", 0.16 * cap * np.clip(top - 0.75, 0, 1) * 4)
    mud = np.clip(patch.noise(16) - 0.5, 0, 1) * 2.4 * np.clip(0.75 - top, 0, 1)
    patch.blend("#7a6248" if name != "winter" else "#f1f3f6", 0.55 * mud)
    return patch


def paint_sole(S, seed):
    patch = Patch("sole", seed)
    patch.fill("#2f2420")
    patch.shade(1.0 + 0.2 * (np.sin(patch.V * 34) > 0.2) * (patch.U > 0.5))
    patch.blend("#4a3a30", 0.5 * (np.abs(patch.U - 0.37) < 0.11))
    return patch


def paint_sock(S, seed, name):
    patch = Patch("sock", seed)
    if name == "winter":  # a fleece lining turned over the boot
        patch.fill("#f7f2e8")
        fluff = patch.noise(40, 12)
        patch.shade(0.88 + 0.2 * fluff)
        patch.blend("#d9cfbd", 0.5 * np.clip(patch.noise(26, 8) - 0.6, 0, 1) * 2)
        return patch
    knit(patch, S["sock"], "#ffffff", ribs=26, rows=8)
    patch.blend(S["sock2"], 0.85 * ((patch.V > 0.5) & (patch.V < 0.62)))
    patch.shade(0.88 + 0.14 * np.sin(np.clip(patch.V, 0, 1) * math.pi))
    return patch


def paint_props(S, seed, name):
    patch = Patch("props", seed)
    # right half: the trowel's handle, turned ash with a steel ferrule at the bottom
    patch.fill("#b07d4f")
    grain = np.sin(patch.V * 9 + np.sin(patch.U * 30) * 0.6 + patch.noise(5) * 5)
    patch.shade(1.0 + 0.09 * grain)
    patch.shade(0.82 + 0.3 * np.sin(np.clip((patch.U - 0.55) / 0.45, 0, 1) * math.pi))
    patch.blend("#9aa1a6", 0.95 * ((patch.U > 0.5) & (patch.V < 0.24)))
    patch.blend("#5d6468", 0.6 * ((patch.U > 0.5) & (np.abs(patch.V - 0.24) < 0.012)))
    # left half: a card with what she has picked, cut out
    left = patch.U < 0.5
    patch.alpha = np.where(left, 0.0, 1.0)
    patch.color[left] = rgb({"spring": "#9c86d8", "summer": "#9c86d8", "autumn": "#d9b25a", "winter": "#3f7250"}[name])

    def painter(draw, P):
        w, h = patch.w, patch.h
        base = P(0.25, 0.0)
        if name in ("spring", "summer"):  # lavender
            for lean, top in ((-0.14, 0.9), (-0.03, 0.98), (0.1, 0.86)):
                tip = P(0.25 + lean, top)
                draw.line([base, tip], fill=rgba255("#6f8f4a"), width=int(patch.px(1.8)))
                for k in range(8):
                    t = 0.5 + k * 0.065
                    cx = base[0] + (tip[0] - base[0]) * t
                    cy = base[1] + (tip[1] - base[1]) * t
                    r = 0.03 * w
                    draw.ellipse([cx - r, cy - r * 1.2, cx + r, cy + r * 1.2], fill=rgba255("#8f78d6" if k % 2 else "#a995e6"))
            leaf(draw, P(0.25, 0.1), -math.pi / 2 - 0.7, 0.28 * h, 0.022 * w, rgba255("#7fa257"))
        elif name == "autumn":  # ears of wheat
            for lean, top in ((-0.13, 0.9), (0.0, 0.97), (0.12, 0.88)):
                tip = P(0.25 + lean, top)
                draw.line([base, tip], fill=rgba255("#b9953f"), width=int(patch.px(1.8)))
                for k in range(7):
                    t = 0.55 + k * 0.065
                    cx = base[0] + (tip[0] - base[0]) * t
                    cy = base[1] + (tip[1] - base[1]) * t
                    for sign in (-1, 1):
                        leaf(draw, (cx, cy), -math.pi / 2 + sign * 0.55, 0.075 * h, 0.022 * w, rgba255("#e2bd58"))
        else:  # a pine twig
            tip = P(0.25, 0.95)
            draw.line([base, tip], fill=rgba255("#5a4030"), width=int(patch.px(2)))
            for k in range(12):
                t = 0.25 + k * 0.06
                cx = base[0] + (tip[0] - base[0]) * t
                cy = base[1] + (tip[1] - base[1]) * t
                for sign in (-1, 1):
                    leaf(draw, (cx, cy), -math.pi / 2 + sign * 0.95, 0.2 * h * (1 - t * 0.5), 0.012 * w, rgba255("#3f7250"))
    patch.draw(painter)
    return patch


def paint_scarf(S, seed):
    patch = Patch("scarf", seed)
    knit(patch, "#8a4660", "#b77f93", ribs=64, rows=20)
    stripes = (np.floor(patch.U * 9 + np.where(patch.V > 0.55, 0, 0.0)) % 3 == 0)
    tail = patch.V < 0.55
    tail_stripes = (np.floor(patch.V / 0.55 * 7) % 3 == 1)
    patch.blend("#f3ead9", 0.85 * np.where(tail, tail_stripes, stripes))
    around = np.where(tail, 0.5, (patch.V - 0.55) / 0.45)
    patch.shade(np.where(tail, 1.0, 0.82 + 0.24 * np.sin(around * math.tau - 0.6)))
    # the hanging end finishes in a fringe
    fringe = tail & (patch.V < 0.075) & (((patch.U / 0.45 * 16) % 1.0) > 0.62)
    patch.alpha = np.where(fringe, 0.0, 1.0)
    return patch


def paint_winter_sleeve(S, seed):
    patch = Patch("winter_sleeve", seed)
    knit(patch, "#eee5d3", "#fbf6ea", ribs=22, rows=30, cable=True)
    cuff = patch.V > 0.78
    patch.shade(np.where(cuff, 0.9 + 0.12 * np.sin(patch.U * 22 * math.tau), 1.0))
    patch.blend("#8a4660", 0.8 * (cuff & (patch.V > 0.84) & (patch.V < 0.9)))
    patch.blend("#cfc4ae", 0.4 * np.maximum(-np.sin(patch.U * math.tau), 0) ** 2)
    return patch


def paint_stocking(S, seed):
    patch = Patch("stocking", seed)
    knit(patch, "#5c4868", "#7a6488", ribs=24, rows=40)
    patch.shade(0.86 + 0.2 * (0.5 + 0.5 * np.sin(patch.U * math.tau + 2.2)))
    return patch


def paint_dark(S, seed):
    patch = Patch("dark", seed)
    patch.fill("#33262a")
    return patch


def paint_season(name):
    S = SEASONS[name]
    seed = 1000 * (SEASON_ORDER.index(name) + 1)
    sheet = Image.new("RGBA", (SIZE * SS, SIZE * SS), rgba255(S["blouse"]))
    patches = [
        paint_hat_brim_top(S, seed + 1), paint_hat_brim_under(S, seed + 2), paint_hat_crown(S, seed + 3), paint_hat_band(S, 4), paint_hat_cord(S, 5),
        paint_hat_bow(S, 6), paint_hat_sprig(S, seed + 7, name), paint_feather(S, 8), paint_kerchief(S, seed + 9, name), paint_skirt(S, seed + 10, name),
        paint_petticoat(S, 11), paint_apron_panel(S, seed + 12), paint_apron_bib(S, seed + 13), paint_pocket(S, seed + 14), paint_bodice(S, seed + 15, name),
        paint_sleeve(S, seed + 16, name), paint_apron_band(S, seed + 17), paint_boot_shaft(S, seed + 18, name), paint_boot_foot(S, seed + 19, name),
        paint_sole(S, 20), paint_sock(S, seed + 21, name), paint_props(S, seed + 22, name), paint_scarf(S, 23), paint_winter_sleeve(S, 24),
        paint_stocking(S, 25), paint_dark(S, 26), paint_hat_patch(S, seed + 27), paint_skirt_far(S, 28),
    ]
    for patch in patches:
        x0, _y0, _x1, y1 = patch.rect
        sheet.paste(patch.image(), (x0 * SS, (SIZE - y1) * SS))
    # cut-out pixels keep their own colour underneath, so the edges do not go grey when the picture is reduced
    return sheet.resize((SIZE, SIZE), Image.LANCZOS)


def main():
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    atlas = Image.new("RGBA", (SIZE * 2, SIZE * 2))
    for index, name in enumerate(SEASON_ORDER):
        sheet = paint_season(name)
        sheet.save(out / f"atlas-{name}.png")
        atlas.paste(sheet, ((index % 2) * SIZE, (index // 2) * SIZE))
        if index == 0:
            sheet.save(out / "atlas-preview.png")
    # six bits a channel: no step shows under the weave, and the PNG is a little over half the size
    data = np.asarray(atlas).copy()
    data[..., :3] = (data[..., :3] // 4) * 4 + 2
    data[..., 3] = np.where(data[..., 3] >= 128, 255, 0)
    atlas = Image.fromarray(data, "RGBA")
    atlas.save(out / "atlas.png", optimize=True)
    print("atlas", atlas.size, (out / "atlas.png").stat().st_size, "bytes")


if __name__ == "__main__":
    main()
