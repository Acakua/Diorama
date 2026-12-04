#!/usr/bin/env python3
"""Farm icon set for Dao Coi Nuoc (U1). This file is the source of the whole set.

    python assets/ui/icons/build_icons.py

Writes, next to this file:
    svg/<name>.svg    colour version (ink outline #392d24 + flat fills)
    line/<name>.svg   one-colour version (outline only, stroke = currentColor)
    sprite.svg        every colour icon as <symbol id="i-<name>">, for plain <use> in static pages
    icons.js          FARM_ICON (name -> inner markup) and farmIcon(name, classes): inline <svg> for the game page
    icons.json        name, Vietnamese label, group, default mode

The game page uses inline <svg> from icons.js, not <use>: the one-colour mode, the 16 px simplification and the
inner-stroke colour are plain CSS on classes inside the icon (k, d2, in), and Chrome does not reliably pass CSS
custom properties into <use> content that is created after the first paint (measured in U1, see notes.md).

Rules of the set (design/ux/farm-ui.md, section "Icon"):
    grid 24 x 24, drawing inside 2..22 (20 px live area)
    one outline weight: 1.8, round caps and joins, stroke = currentColor
    an icon reads by its outline alone; fills only add colour and never carry the meaning
    a stroke on top of a fill is an "inner" stroke (class "in"): on dark glass and on wood it takes the surface colour
    outlines never cross: a shape in front is drawn as its own closed outline
    at 16 px at most one inner stroke: further inner strokes carry class "d2" and are hidden there
"""
from __future__ import annotations

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
STROKE = 1.8
INK = "#392d24"

PALETTE = {
    "gold": "#f0b445", "goldD": "#c98522",
    "violet": "#a98cf0", "violetL": "#cdbcff", "violetD": "#7f62cc",
    "wood": "#b07a4a", "woodL": "#e6c08c", "woodD": "#8a5a34",
    "cream": "#fbf1d9", "creamD": "#ecd6a8",
    "orange": "#ec8a3a", "orangeD": "#c9662a",
    "red": "#d65f4a", "pink": "#f2a9b8",
    "green": "#86b854", "greenD": "#5c8f3e",
    "teal": "#63b8ae", "tealL": "#bfe5dc",
    "blue": "#7fb4d9", "blueD": "#4f86b5",
    "stone": "#b9b2a6", "stoneD": "#8f887d", "slate": "#69708c",
    "white": "#fffaf0", "dark": "#4a4258", "felt": "#6d5a8f",
    "straw": "#e8c66a", "clay": "#cf7a52", "skin": "#f3d2ae",
}


def num(value: float) -> str:
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    return text if text not in ("-0", "") else "0"


def circ(cx: float, cy: float, r: float) -> str:
    return f"M{num(cx - r)} {num(cy)}a{num(r)} {num(r)} 0 1 0 {num(2 * r)} 0a{num(r)} {num(r)} 0 1 0 {num(-2 * r)} 0z"


def ell(cx: float, cy: float, rx: float, ry: float) -> str:
    return f"M{num(cx - rx)} {num(cy)}a{num(rx)} {num(ry)} 0 1 0 {num(2 * rx)} 0a{num(rx)} {num(ry)} 0 1 0 {num(-2 * rx)} 0z"


def rrect(x: float, y: float, w: float, h: float, r: float) -> str:
    r = min(r, w / 2, h / 2)
    return (
        f"M{num(x + r)} {num(y)}h{num(w - 2 * r)}a{num(r)} {num(r)} 0 0 1 {num(r)} {num(r)}"
        f"v{num(h - 2 * r)}a{num(r)} {num(r)} 0 0 1 {num(-r)} {num(r)}"
        f"h{num(-(w - 2 * r))}a{num(r)} {num(r)} 0 0 1 {num(-r)} {num(-r)}"
        f"v{num(-(h - 2 * r))}a{num(r)} {num(r)} 0 0 1 {num(r)} {num(-r)}z"
    )


def poly(points: list[tuple[float, float]], closed: bool = True) -> str:
    head = "M" + " ".join(f"{num(x)} {num(y)}" for x, y in points)
    return head + ("z" if closed else "")


def gear(cx: float, cy: float, r_out: float, r_in: float, teeth: int = 8) -> str:
    points = []
    step = 2 * math.pi / teeth
    for index in range(teeth):
        base = index * step - math.pi / 2
        for offset, radius in ((-0.30, r_in), (-0.17, r_out), (0.17, r_out), (0.30, r_in)):
            angle = base + offset * step
            points.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
    return poly(points)


def star(cx: float, cy: float, r_out: float, r_in: float, points_n: int, turn: float = -90) -> str:
    points = []
    for index in range(points_n * 2):
        radius = r_out if index % 2 == 0 else r_in
        angle = math.radians(turn + index * 180 / points_n)
        points.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
    return poly(points)


def rosette(cx: float, cy: float, r_mid: float, r_petal: float, petals: int = 5) -> str:
    """A flower drawn as one outline: an arc per petal, meeting in the notches."""
    notch = []
    for index in range(petals):
        angle = math.radians(-90 + (index + 0.5) * 360 / petals)
        # the point where two neighbouring petal circles meet, on the side away from the centre
        half = math.pi / petals
        chord = r_mid * math.sin(half)
        reach = r_mid * math.cos(half) + math.sqrt(max(r_petal ** 2 - chord ** 2, 0))
        notch.append((cx + reach * math.cos(angle), cy + reach * math.sin(angle)))
    path = f"M{num(notch[-1][0])} {num(notch[-1][1])}"
    for x, y in notch:
        path += f"A{num(r_petal)} {num(r_petal)} 0 1 1 {num(x)} {num(y)}"
    return path + "z"


# ---- parts -----------------------------------------------------------------------------------

def F(colour: str, d: str) -> tuple:
    """A flat fill under the outline. Never the only carrier of a shape."""
    return ("fill", PALETTE[colour], d)


def L(d: str, level: int = 1) -> tuple:
    """An outline stroke. level 2 = an extra inner stroke, dropped at 16 px."""
    return ("line", level, d)


def FL(colour: str, d: str, level: int = 1) -> list[tuple]:
    """A closed shape: its fill and its outline."""
    return [F(colour, d), L(d, level)]


def I(d: str, level: int = 1) -> tuple:
    """A stroke drawn on top of a fill (a facet, a rib, a clock hand). On dark glass it takes the glass colour,
    so it stays readable on a light fill; in the one-colour version it is an ordinary stroke."""
    return ("inner", level, d)


def FLI(colour: str, d: str, level: int = 1) -> list[tuple]:
    """A closed shape that sits on another fill (a latch, an iris): its fill and an inner outline."""
    return [F(colour, d), I(d, level)]


def S(d: str) -> tuple:
    """A small solid mark in the outline colour (a dot, a paw)."""
    return ("solid", 0, d)


def SI(d: str, level: int = 1) -> tuple:
    """A small solid mark on top of a fill (an eye, a keyhole). level 2 = dropped at 16 px."""
    return ("solidin", level, d)


ICONS: dict[str, dict] = {}


def icon(name: str, label: str, group: str, *parts, mode: str = "color", turn: str = "") -> None:
    flat: list[tuple] = []
    for part in parts:
        if isinstance(part, list):
            flat.extend(part)
        else:
            flat.append(part)
    ICONS[name] = {"label": label, "group": group, "mode": mode, "parts": flat, "turn": turn}


# ---- kho: what the island makes and what Nao counts ---------------------------------------

icon("coin", "xu", "kho",
     FL("gold", circ(12, 12, 8.8)),
     F("goldD", rrect(9.9, 9.9, 4.2, 4.2, 0.7)),
     I(rrect(9.9, 9.9, 4.2, 4.2, 0.7)),
     I("M6.2 10.2A6.1 6.1 0 0 1 10.2 6.2", 2))

icon("crystal", "tinh thể", "kho",
     F("violet", "M12 2.4 18.2 8v7.4L12 21.6 5.8 15.4V8z"),
     F("violetL", "M12 2.4 18.2 8 12 11.4 5.8 8z"),
     F("violetD", "M18.2 8v7.4L12 21.6V11.4z"),
     L("M12 2.4 18.2 8v7.4L12 21.6 5.8 15.4V8z"),
     I("M5.8 8 12 11.4 18.2 8"),
     I("M12 11.4v10.2", 2))

icon("core", "lõi sương", "kho",
     # one open swirl from the rim inwards: the coin beside it is a closed ring with a punched hole
     F("tealL", "M20.6 12A8.6 8.6 0 1 1 12 3.4A6 6 0 0 1 18 9.4z"),
     L("M20.6 12A8.6 8.6 0 1 1 12 3.4"),
     # the curl lies on the pale fill: an inner stroke, so on glass and wood it takes the dark colour and stays visible
     I("M12 3.4A6 6 0 0 1 12 15.4A3.4 3.4 0 0 1 12 8.6"))

icon("shard", "mảnh tinh thể", "kho",
     F("violet", "M9.6 3.2 14 8l-1.8 9.2L7.6 19.6 4.4 12z"),
     F("violetL", "M9.6 3.2 14 8l-4.6 2.6L4.4 12z"),
     L("M9.6 3.2 14 8l-1.8 9.2L7.6 19.6 4.4 12z"),
     I("M4.4 12l5-1.4L14 8", 2),
     FL("teal", "M17.6 12.2l3 3.4-1.7 5-3.7-.9-.6-4.3z"))

icon("wood", "củi", "kho",
     FL("wood", rrect(6.3, 4.1, 15.3, 6.9, 3.45)),
     F("woodL", "M18.15 4.1a3.45 3.45 0 0 1 0 6.9c-1.35-.95-1.35-5.95 0-6.9z"),
     I("M18.2 4.4c-1.3 1-1.3 5.3 0 6.3"),
     FL("woodD", rrect(2.4, 13, 15.3, 6.9, 3.45)),
     F("woodL", "M5.85 13a3.45 3.45 0 0 0 0 6.9c1.35-.95 1.35-5.95 0-6.9z"),
     I("M5.8 13.3c1.3 1 1.3 5.3 0 6.3", 2))

icon("pumpkin", "bí", "kho",
     FL("orange", "M12 7.6c-1.5-1.6-4.3-1.9-6.3-.5C3.6 8.6 2.8 11 2.8 13.4c0 4 3.6 7.1 9.2 7.1s9.2-3.1 9.2-7.1c0-2.4-.8-4.8-2.9-6.3-2-1.4-4.8-1.1-6.3.5z"),
     L("M12 7.4V5.6c0-1.4 1-2.4 2.7-2.5"),
     I("M8.5 8.8c-1.2 3.2-1.2 7.2 0 10.4"),
     I("M15.5 8.8c1.2 3.2 1.2 7.2 0 10.4", 2))

icon("fish", "cá", "kho",
     FL("blue", "M2.6 12C5 8.2 8.4 6.4 11.8 6.4c2.4 0 4.4 1 6 2.7l3.8-2.7c.3 2 .1 3.8-.9 5.6 1 1.8 1.2 3.6.9 5.6l-3.8-2.7c-1.6 1.7-3.6 2.7-6 2.7-3.4 0-6.8-1.8-9.2-5.6z"),
     SI(circ(7.5, 10.9, 1.05)),
     I("M10.9 8.4c1 1.5 1 5.7 0 7.2", 2))

icon("egg", "trứng", "kho",
     FL("cream", "M12 2.7c3.7 0 7 5.1 7 10.1 0 4.7-3.1 8.5-7 8.5s-7-3.8-7-8.5c0-5 3.3-10.1 7-10.1z"),
     F("creamD", "M19 12.8c0 4.7-3.1 8.5-7 8.5-1.3 0-2.5-.4-3.5-1.1 4.6 0 7.9-3.4 8.3-8.4.2-2-.2-3.9-.9-5.6 1.9 1.7 3.1 4.1 3.1 6.6z"))

icon("potion", "thuốc", "kho",
     FL("wood", rrect(10, 2.4, 4, 2.9, 0.9)),
     F("cream", "M10.2 5.3h3.6v3.9c2.9 1 5 3.6 5 6.6 0 3.4-3 5.8-6.8 5.8s-6.8-2.4-6.8-5.8c0-3 2.1-5.6 5-6.6z"),
     F("violet", "M5.5 14h13c.2.6.3 1.2.3 1.8 0 3.4-3 5.8-6.8 5.8s-6.8-2.4-6.8-5.8c0-.6.1-1.2.3-1.8z"),
     L("M10.2 5.3h3.6v3.9c2.9 1 5 3.6 5 6.6 0 3.4-3 5.8-6.8 5.8s-6.8-2.4-6.8-5.8c0-3 2.1-5.6 5-6.6z"),
     I("M5.6 14h12.8"))

icon("seed", "hạt giống", "kho",
     FL("wood", "M12 21.6c-3.4 0-5.8-2.3-5.8-5.3 0-2.7 2.1-5.1 5.8-6.7 3.7 1.6 5.8 4 5.8 6.7 0 3-2.4 5.3-5.8 5.3z"),
     I("M12 9.8l-1.4 2.7 2.4 1.9-1.6 2.5"),
     L("M12 9.6V6.6"),
     FL("green", "M12 6.8c.2-2.3 2-3.9 4.7-4 .1 2.5-1.8 4.2-4.7 4z"),
     FL("green", "M12 8.2c-.2-1.7-1.6-2.9-3.7-3 0 1.9 1.5 3.2 3.7 3z", 2))

icon("dish", "món nấu", "kho",
     FL("clay", "M5.2 11.2h13.6c0 4.9-2.9 8.4-6.8 8.4s-6.8-3.5-6.8-8.4z"),
     L("M18.6 12.4c2.9-.3 3.3 3.5.3 4.1M5.4 12.4c-2.9-.3-3.3 3.5-.3 4.1"),
     L("M12 8c-1.1-1.5 1.1-2.4 0-3.9"),
     L("M8.4 8.2c-.8-1.1.8-1.8 0-2.9M15.6 8.2c-.8-1.1.8-1.8 0-2.9", 2))

icon("soup", "súp bí", "kho",
     FL("cream", "M3.4 11.6h17.2c0 4.9-3.6 8.4-8.6 8.4s-8.6-3.5-8.6-8.4z"),
     F("orange", "M3.4 11.6h17.2c0 .8-.1 1.5-.3 2.2H3.7c-.2-.7-.3-1.4-.3-2.2z"),
     L("M13.6 11.4 19.4 4.2"),
     I("M3.8 13.8h16.4", 2))

icon("pie", "bánh cá", "kho",
     FL("straw", "M3.2 14.6c0-4.3 3.9-7.8 8.8-7.8s8.8 3.5 8.8 7.8z"),
     FL("clay", "M4.4 14.6h15.2l-1.5 4.2c-.2.5-.6.8-1.1.8H7c-.5 0-.9-.3-1.1-.8z"),
     I("M9.6 10.4l1.5 1.6"),
     I("M13.8 9.8l1.5 1.6", 2))

icon("omelet", "trứng chiên thảo mộc", "kho",
     FL("slate", circ(9.8, 13.4, 6.9)),
     L("M14.9 8.7 20.8 3.4"),
     F("cream", "M9.6 9.3c2.3-.4 4.4 1.3 4.4 3.7 0 2.5-1.9 4.5-4.3 4.3-2.2-.2-4.1-1.7-4-4.1.1-2.2 1.8-3.5 3.9-3.9z"),
     FLI("gold", circ(10, 13.4, 2.1)))

icon("tea", "trà sương", "kho",
     FL("tealL", "M5 9.4h11.2v4.4a5.6 5.6 0 0 1-11.2 0z"),
     L("M16.2 10.7c3.3-.3 3.3 4.5-.4 4.5"),
     L("M3.4 20.6h14.4"),
     L("M10.6 6.6c-1-1.3 1-2.1 0-3.4", 2))

icon("basket", "giỏ chờ thu", "kho",
     FL("straw", "M4 10.6h16l-1.8 9.1c-.1.5-.5.8-1 .8H6.8c-.5 0-.9-.3-1-.8z"),
     L("M7.2 10.6c0-3.4 2-6 4.8-6s4.8 2.6 4.8 6"),
     I("M9.6 13.6v4M14.4 13.6v4", 2))

# ---- đảo: places, growth and the night ----------------------------------------------------------

icon("level", "cấp đảo", "dao",
     F("green", "M3 11.6c0-1.1 4-2.1 9-2.1s9 1 9 2.1c-.2.8-.5 1.6-.9 2.4H3.9c-.4-.8-.7-1.6-.9-2.4z"),
     F("wood", "M3.9 14h16.2c-1.7 3.5-4.6 6.5-8.1 7.6-3.5-1.1-6.4-4.1-8.1-7.6z"),
     L("M3 11.6c0-1.1 4-2.1 9-2.1s9 1 9 2.1c-1.3 4.3-4.7 8.6-9 10-4.3-1.4-7.7-5.7-9-10z"),
     I("M4 14h16", 2),
     L("M12 9.4V3.2"),
     FL("gold", "M12 3.2l4.7 1.7L12 6.6z"))

icon("ward", "vòm cổ ngữ", "dao",
     FL("violetL", "M3.6 18.4a8.4 8.4 0 0 1 16.8 0z"),
     L("M2.4 18.4h1.2M20.4 18.4h1.2"),
     I("M12 10.6v4.8M12 12.9l-2.2-2.4M12 12.9l2.2-2.4"))

icon("tower", "tháp phép", "dao",
     FL("slate", "M6.6 9.6 12 2.4l5.4 7.2z"),
     FL("stone", "M8.6 9.6h6.8v11H8.6z"),
     L("M6.4 20.6h2.2M15.4 20.6h2.2"),
     I("M12 12.6v3.4"))

icon("house", "nhà cối nước", "dao",
     FL("cream", "M5.2 11.8h13.6v8.8H5.2z"),
     FL("clay", "M2.8 11.8 12 3.6l9.2 8.2z"),
     I("M10.3 20.6v-4.6h3.4v4.6"))

icon("shield", "phòng thủ", "dao",
     FL("blue", "M12 2.6l7.6 2.8v6.2c0 4.8-3.2 8.2-7.6 9.8-4.4-1.6-7.6-5-7.6-9.8V5.4z"),
     I("M12 7.8v7.8M8.8 11 12 7.8l3.2 3.2"))

icon("hammer", "xây đảo", "dao",
     FL("stone", rrect(6, 4.4, 12, 5.6, 1.5)),
     FL("wood", rrect(10.5, 10, 3, 10.4, 1.5)),
     turn="rotate(-40 12 12)")

icon("leaf", "sản lượng", "dao",
     FL("green", "M20 4C11 4 5 8.2 5 14.6c0 2 .7 3.7 1.9 4.9C13.6 19.6 20 14 20 4z"),
     L("M4 20.5c1.1-2 2.3-3.7 3.6-5.2"),
     I("M7.6 15.3C9.8 12.8 12.4 10.7 15.5 9", 2))

icon("crate", "kho và chỗ", "dao",
     FL("wood", rrect(3.5, 5.6, 17, 14, 1.6)),
     F("woodL", "M3.5 7.2c0-.9.7-1.6 1.6-1.6h13.8c.9 0 1.6.7 1.6 1.6v2.6h-17z"),
     I("M9.2 5.6v14M14.8 5.6v14"),
     I("M3.5 9.8h17", 2))

icon("cauldron", "vạc thuốc", "dao",
     FL("slate", "M5 10.5h14c1 1.6 1.4 3.2 1.4 4.6 0 3-3.3 5.4-8.4 5.4s-8.4-2.4-8.4-5.4c0-1.4.4-3 1.4-4.6z"),
     L("M3.6 10.5H5M19 10.5h1.4"),
     FL("violet", circ(9.4, 6.4, 1.6)),
     FL("violetL", circ(14.4, 4.4, 1.1), 2))

icon("hen", "gà lửa", "dao",
     FL("woodD", "M4.6 15c0-2.5 1.5-4.6 3.7-5.6V8.2c0-2.1 1.7-3.8 3.8-3.8s3.8 1.7 3.8 3.8v1.6c2.1 1 3.5 2.9 3.5 5.2 0 3.2-3 5.5-7.4 5.5s-7.4-2.3-7.4-5.5z"),
     FL("orange", "M10.7 4.7c-.4-1.2.2-2.1 1.2-2.6.3.9 1.2 1.3 1.4 2.5z"),
     FL("gold", "M15.9 8.3l2.9 1-2.9 1.2z"),
     SI(circ(13.2, 8.2, 0.9)),
     L("M9.6 20.4v1.4M14.4 20.4v1.4", 2))

icon("rod", "bến câu", "dao",
     L("M3.8 20.4 17.4 4.4"),
     L("M17.4 4.4c2.7 1.5 2.9 4.8 2.3 8.2"),
     L("M19.7 12.6v3.2a2.1 2.1 0 0 1-4.2 0"),
     FL("wood", circ(7.6, 15.9, 1.7), 2))

icon("ghost", "ma sương", "dao",
     FL("tealL", "M5.5 20.5V11a6.5 6.5 0 0 1 13 0v9.5l-2.2-1.8-2.1 1.8-2.2-1.8-2.2 1.8-2.1-1.8z"),
     SI(circ(9.6, 11.4, 1.15)),
     SI(circ(14.4, 11.4, 1.15)))

icon("fire", "cầu lửa", "dao",
     FL("orange", "M12 2.8c.6 3.4 5.6 5.6 5.6 11.2a5.6 6.6 0 0 1-11.2 0c0-2.4 1.1-3.9 2.3-5.2.5 1.3 1.1 2 2 2.3-.3-2.9.3-5.9 1.3-8.3z"),
     FLI("gold", "M12 13.2c.9 1.1 2.2 2 2.2 3.8a2.2 2.4 0 0 1-4.4 0c0-1.8 1.3-2.7 2.2-3.8z", 2))

icon("starfall", "mưa sao", "dao",
     FL("gold", star(15, 9, 6.2, 2.5, 4)),
     L("M3.8 20.2l5-5"),
     L("M4.4 14.2l2.2-2.2M10 20.6l2.2-2.2", 2))

icon("frost", "sương giá", "dao",
     FL("tealL", poly([(12, 2.8), (20, 7.4), (20, 16.6), (12, 21.2), (4, 16.6), (4, 7.4)])),
     I("M12 7.2v9.6M7.8 9.6l8.4 4.8M16.2 9.6l-8.4 4.8"))

# ---- khách: who and what comes to the island's edge ---------------------------------------------

icon("boat", "lái buôn thuyền mây", "khach",
     L("M10.2 3v12.4"),
     FL("cream", "M12.4 4.3 19.6 13.4h-7.2z"),
     FL("wood", "M3 15.4h18c-.9 3.1-3.3 5.1-6.4 5.1H9.4c-3.1 0-5.5-2-6.4-5.1z"))

icon("crane", "hạc giấy", "khach",
     F("white", "M2.6 13.4 8.2 12.6 7.4 2.8l6.8 9.6 6-7.2L22 8.6l-2.4-.4-4 7.6-4.6 3.6z"),
     F("creamD", "M8.2 12.6 7.4 2.8l6.8 9.6z"),
     L("M2.6 13.4 8.2 12.6 7.4 2.8l6.8 9.6 6-7.2L22 8.6l-2.4-.4-4 7.6-4.6 3.6z"),
     I("M8.2 12.6l6-.2"))

icon("chest", "rương lạ", "khach",
     FL("woodD", "M3.6 11V9.6C3.6 6.5 6 4 9 4h6c3 0 5.4 2.5 5.4 5.6V11z"),
     FL("wood", "M3.6 11h16.8v8c0 .8-.7 1.5-1.5 1.5H5.1c-.8 0-1.5-.7-1.5-1.5z"),
     FLI("gold", rrect(10.4, 9.3, 3.2, 4.4, 0.8)))

icon("guest", "khách", "khach",
     FL("teal", "M5 21c0-3.7 3-6.2 7-6.2s7 2.5 7 6.2z"),
     FL("skin", "M8 9.9h8c0 2.7-1.6 4.8-4 4.8s-4-2.1-4-4.8z"),
     FL("straw", "M3.4 9.9 12 3l8.6 6.9z"))

icon("order", "đơn hàng", "khach",
     FL("cream", "M6 3h8.6L19 7.4V21H6z"),
     F("creamD", "M14.6 3 19 7.4h-4.4z"),
     I("M14.6 3v4.4H19"),
     I("M9 12h7", 2),
     I("M9 15.6h4.4", 2))

icon("gift", "quà", "khach",
     FL("red", rrect(4.2, 10.4, 15.6, 10.2, 1.4)),
     FL("pink", rrect(3, 6.8, 18, 3.6, 1)),
     I("M12 10.4v10.2"),
     L("M12 6.8c-1.2-2.8-4.7-3.5-4.9-1.5-.2 1.6 2.7 1.8 4.9 1.5zM12 6.8c1.2-2.8 4.7-3.5 4.9-1.5.2 1.6-2.7 1.8-4.9 1.5z", 2))

icon("compass", "la bàn mây", "khach",
     FL("cream", circ(12, 12, 8.8)),
     FLI("red", "M12 6.4l2.3 5.6-2.3 5.6-2.3-5.6z"))

icon("feather", "lông vũ xanh", "khach",
     FL("blue", "M20 3.6c-5 .2-8.8 2.3-10.6 6l2.1.4-3.1 2.5c-.3.9-.5 1.8-.5 2.8 5.6-.3 9.8-2.8 11.2-7.4.4-1.4.7-2.8.9-4.3z"),
     L("M3.6 20.4l4.9-5.3"),
     I("M9.2 14.6 16.4 7.2", 2))

icon("chime", "chuông gió bạc", "khach",
     L("M4.8 5h14.4M12 5V2.6"),
     FL("stone", rrect(6.6, 7.6, 2.8, 7, 1.4)),
     FL("stone", rrect(10.6, 7.6, 2.8, 12, 1.4)),
     FL("stone", rrect(14.6, 7.6, 2.8, 9, 1.4)),
     L("M8 5v2.6M12 5.2v2.4M16 5v2.6", 2))

icon("shelf", "kệ đồ lạ", "khach",
     L("M3.6 3v18M20.4 3v18"),
     L("M3.6 11.6h16.8M3.6 20.4h16.8"),
     FL("violet", circ(9, 8.2, 2.3)),
     FL("teal", rrect(12.6, 14, 4.4, 5.5, 1), 2))

# ---- nhân vật ---------------------------------------------------------------------------------

icon("tomori", "Tomori", "nhanvat",
     FL("felt", "M2.6 17.6c0-1.2 1.9-2.1 4.7-2.6L11.2 4.7c.4-1.2 1.8-1.5 2.7-.6l2.2 2.1-2.4.7 3 8.1c2.8.5 4.7 1.4 4.7 2.6 0 1.6-4.2 2.9-9.4 2.9s-9.4-1.3-9.4-2.9z"),
     F("clay", "M8.1 12.8l-.7 2c2.9 1 6.3 1 9.2 0l-.7-2c-2.5.9-5.3.9-7.8 0z"),
     I("M7.4 14.8c2.9 1.1 6.3 1.1 9.2 0"))

icon("nao", "Nao", "nhanvat",
     FL("dark", "M4.5 4.3 8.7 7.5c2.1-.8 4.5-.8 6.6 0l4.2-3.2v7.9c0 4.7-3.2 8.3-7.5 8.3s-7.5-3.6-7.5-8.3z"),
     F("gold", circ(9.1, 12.6, 1.5)), F("gold", circ(14.9, 12.6, 1.5)),
     SI(circ(9.1, 12.6, 0.95)), SI(circ(14.9, 12.6, 0.95)),
     I("M11 16.4l1 .8 1-.8", 2))

icon("paw", "dấu chân Nao", "nhanvat",
     S("M12 11.4c-3 0-5.4 2.9-5.4 5.4 0 1.8 1.3 2.8 3 2.8 1.1 0 1.6-.5 2.4-.5s1.3.5 2.4.5c1.7 0 3-1 3-2.8 0-2.5-2.4-5.4-5.4-5.4z"),
     S(ell(5.8, 10.3, 2, 2.5)), S(ell(9.6, 6, 2, 2.6)), S(ell(14.4, 6, 2, 2.6)), S(ell(18.2, 10.3, 2, 2.5)),
     mode="mono")

icon("heart", "tâm trạng", "nhanvat",
     FL("pink", "M12 20.4C6.5 16.3 3.3 13.3 3.3 9.4 3.3 6.7 5.4 4.6 8 4.6c1.6 0 3.1.8 4 2.1.9-1.3 2.4-2.1 4-2.1 2.6 0 4.7 2.1 4.7 4.8 0 3.9-3.2 6.9-8.7 11z"))

# ---- sổ: Nao's papers -------------------------------------------------------------------------

icon("ledger", "Sổ của Nao", "so",
     FL("clay", rrect(5, 3, 14.4, 18, 1.8)),
     F("woodD", "M5 4.8C5 3.8 5.8 3 6.8 3h1.8v18H6.8c-1 0-1.8-.8-1.8-1.8z"),
     I("M8.6 3v18"),
     SI(circ(14, 13.2, 1.8)), SI(circ(11.7, 10.3, 0.9), 2), SI(circ(14, 9.4, 0.9), 2), SI(circ(16.3, 10.3, 0.9), 2))

icon("journal", "Nhật ký của Tomori", "so",
     FL("cream", "M12 6.6C9.6 5.1 6.6 4.7 3.4 5.3v12.9c3.2-.6 6.2-.2 8.6 1.3 2.4-1.5 5.4-1.9 8.6-1.3V5.3c-3.2-.6-6.2-.2-8.6 1.3z"),
     F("red", "M14.3 5.5c1.2-.3 2.3-.4 3.5-.4v6.5l-1.75-1.4-1.75 1.4z"),
     I("M12 6.6v12.9", 2),
     I("M14.3 5.6v6l1.75-1.4 1.75 1.4V5.2"))

icon("news", "bản tin sáng", "so",
     FL("cream", rrect(4, 3.4, 16, 17.2, 1.6)),
     FLI("gold", "M8.4 11.2a3.6 3.6 0 0 1 7.2 0z"),
     I("M6.8 11.2h1.6M15.6 11.2h1.6", 2),
     I("M7.4 14.6h9.2M7.4 17.6h6", 2))

icon("today", "hôm nay", "so",
     FL("cream", rrect(4, 5, 16, 15.6, 2)),
     F("red", "M4 7c0-1.1.9-2 2-2h12c1.1 0 2 .9 2 2v2.8H4z"),
     I("M4 9.8h16"),
     L("M8.2 2.8v2.2M15.8 2.8v2.2"),
     SI(circ(12, 15.2, 1.7), 2))

icon("stall", "buôn bán", "so",
     F("cream", "M5.6 12h12.8v8.4H5.6z"),
     FL("red", "M3.4 9.4 5.6 4.4h12.8l2.2 5a2.87 2.87 0 0 1-5.73 0 2.87 2.87 0 0 1-5.74 0 2.87 2.87 0 0 1-5.73 0z"),
     L("M5.6 12.6v7.8M18.4 12.6v7.8M3.6 20.4h16.8"))

icon("pot", "bếp", "so",
     FL("slate", "M4.6 10.6h14.8v5.8a4 4 0 0 1-4 4H8.6a4 4 0 0 1-4-4z"),
     FL("stone", "M7 10.6c0-2.6 2.2-4.5 5-4.5s5 1.9 5 4.5z"),
     L("M3.2 10.6h1.4M19.4 10.6h1.4M12 6.1V4.2"),
     L("M4.6 13.6H2.9M19.4 13.6h1.7", 2))

icon("flag", "mục tiêu", "so",
     L("M6 21V3.4"),
     FL("gold", "M6 4.6h11.6l-2.7 3.7 2.7 3.7H6z"))

# ---- trời: time, season, weather ----------------------------------------------------------------

icon("sun", "nắng · mùa hạ", "troi",
     FL("gold", circ(12, 12, 4.3)),
     L("M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2"),
     L("M5.4 5.4l1.5 1.5M17.1 17.1l1.5 1.5M5.4 18.6l1.5-1.5M17.1 6.9l1.5-1.5", 2))

icon("moon", "đêm", "troi",
     FL("cream", "M19.6 14.6A8.3 8.3 0 0 1 9.4 4.4a8.3 8.3 0 1 0 10.2 10.2z"))

CLOUD = "M7 18.4a4.2 4.2 0 0 1-.6-8.36 5.6 5.6 0 0 1 10.9 1.1 3.7 3.7 0 0 1-.5 7.26z"
CLOUD_UP = "M7 14.4a4.2 4.2 0 0 1-.6-8.36 5.6 5.6 0 0 1 10.9 1.1 3.7 3.7 0 0 1-.5 7.26z"

icon("cloud", "nhiều mây", "troi", FL("white", CLOUD))

icon("rain", "mưa", "troi",
     FL("white", CLOUD_UP),
     L("M8.4 17.4l-1 3M12.4 17.4l-1 3"),
     L("M16.4 17.4l-1 3", 2))

icon("storm", "giông", "troi",
     FL("stone", CLOUD_UP),
     FL("gold", "M12.6 15.4l-2.8 3.6h2.6l-1.2 3 3.8-4.2h-2.6l1.4-2.4z"))

icon("snow", "tuyết · mùa đông", "troi",
     L("M12 2.8v18.4M4 7.4l16 9.2M4 16.6l16-9.2"),
     L("M9.8 4.6 12 6.8l2.2-2.2M9.8 19.4l2.2-2.2 2.2 2.2", 2),
     mode="mono")

icon("fog", "sương mù", "troi",
     L("M3.6 8h10.8M17.6 8h2.8M3.6 12.4h3.2M10 12.4h10.4M3.6 16.8h12.8"),
     mode="mono")

icon("spring", "mùa xuân", "troi",
     FL("pink", rosette(12, 12, 4.6, 3.5, 5)),
     FL("gold", circ(12, 12, 2)))

icon("autumn", "mùa thu", "troi",
     FL("orange", "M12 2.8l2.2 4.2 3.8-1.4-.9 4 4.1 1.6-3.4 2.6 1.3 3.9-4.6-.8-2.5 2.1-2.5-2.1-4.6.8 1.3-3.9-3.4-2.6 4.1-1.6-.9-4 3.8 1.4z"),
     L("M12 19v2.4"),
     L("M12 9.6V17", 2))

icon("clock", "thời gian chờ", "troi",
     FL("cream", circ(12, 12, 8.8)),
     I("M12 7v5l3.2 2"))

# ---- lệnh: controls (one colour) ----------------------------------------------------------------

icon("camera", "góc phim", "lenh",
     FL("slate", rrect(2.8, 9, 12.4, 10.2, 2)),
     FL("stone", "M15.2 12.4l5.8-3v9.4l-5.8-3z"),
     L(circ(6.3, 5.4, 2.2)),
     L(circ(11.7, 5.4, 2.2)),
     mode="mono")

icon("overview", "về toàn đảo", "lenh",
     L("M4 8.2V5.6C4 4.7 4.7 4 5.6 4h2.6M15.8 4h2.6c.9 0 1.6.7 1.6 1.6v2.6M20 15.8v2.6c0 .9-.7 1.6-1.6 1.6h-2.6M8.2 20H5.6C4.7 20 4 19.3 4 18.4v-2.6"),
     FL("green", "M7.4 11.2h9.2c-.6 2.8-2.4 4.8-4.6 5.5-2.2-.7-4-2.7-4.6-5.5z"),
     mode="mono")

icon("settings", "cài đặt", "lenh",
     FL("stone", gear(12, 12, 9.3, 7.1, 8)),
     F("cream", circ(12, 12, 3)),
     I(circ(12, 12, 3)),
     mode="mono")

icon("help", "trợ giúp", "lenh",
     FL("cream", circ(12, 12, 8.8)),
     I("M9.3 9.6a2.8 2.8 0 1 1 4.1 2.4c-.9.5-1.4 1.1-1.4 2.1M12 17.1v.01"),
     mode="mono")

icon("info", "ghi chú", "lenh",
     FL("cream", circ(12, 12, 8.8)),
     I("M12 11.2v5.4M12 7.7v.01"),
     mode="mono")

icon("warn", "lưu ý", "lenh",
     FL("gold", "M12 3.4 21.2 19.6H2.8z"),
     I("M12 9.6v4.6M12 17v.01"),
     mode="mono")

icon("close", "đóng", "lenh", L("M6 6l12 12M18 6 6 18"), mode="mono")
icon("check", "xong", "lenh", L("M4.8 12.6l4.6 4.6L19.2 7.2"), mode="mono")
icon("plus", "thêm", "lenh", L("M12 5v14M5 12h14"), mode="mono")
icon("minus", "bớt", "lenh", L("M5 12h14"), mode="mono")
icon("arrow", "tới", "lenh", L("M4.6 12h14.8M13.4 6l6 6-6 6"), mode="mono")
icon("chevron", "mở ra", "lenh", L("M6 9l6 6 6-6"), mode="mono")
icon("more", "thêm lệnh", "lenh", S(circ(5.4, 12, 1.7)), S(circ(12, 12, 1.7)), S(circ(18.6, 12, 1.7)), mode="mono")

icon("pause", "dừng", "lenh",
     FL("cream", rrect(6.2, 5, 4, 14, 1.3)),
     FL("cream", rrect(13.8, 5, 4, 14, 1.3)),
     mode="mono")

icon("play", "chạy 1×", "lenh",
     FL("cream", "M8 5.4v13.2c0 .7.8 1.1 1.4.7l9.4-6.6c.5-.3.5-1.1 0-1.4L9.4 4.7c-.6-.4-1.4 0-1.4.7z"),
     mode="mono")

icon("fast", "chạy nhanh", "lenh",
     FL("cream", "M3.6 6.6v10.8c0 .6.7 1 1.2.6l7-5.4c.4-.3.4-.9 0-1.2l-7-5.4c-.5-.4-1.2 0-1.2.6z"),
     FL("cream", "M12.8 6.6v10.8c0 .6.7 1 1.2.6l7-5.4c.4-.3.4-.9 0-1.2l-7-5.4c-.5-.4-1.2 0-1.2.6z"),
     mode="mono")

icon("lock", "chưa mở", "lenh",
     FL("stone", rrect(5.4, 10.6, 13.2, 10, 2)),
     L("M8.4 10.6V8.2a3.6 3.6 0 0 1 7.2 0v2.4"),
     SI(circ(12, 15.6, 1.2)),
     mode="mono")

icon("bell", "thông báo", "lenh",
     FL("gold", "M6 15.6V10a6 6 0 0 1 12 0v5.6l1.6 2.2H4.4z"),
     L("M10 19.8a2 2 0 0 0 4 0"),
     mode="mono")

icon("sound", "âm thanh", "lenh",
     FL("stone", "M3.8 9.6h3.6L12 5.4v13.2l-4.6-4.2H3.8z"),
     L("M15.4 9a4.3 4.3 0 0 1 0 6"),
     L("M17.9 6.4a8 8 0 0 1 0 11.2", 2),
     mode="mono")

icon("roof", "mở mái nhà", "lenh",
     FL("cream", "M5.4 13.4h13.2v7.2H5.4z"),
     L("M3 9.8 12 3.2l9 6.6"),
     I("M12 9.4v1.6", 2),
     mode="mono")

icon("eye", "chế độ ngắm", "lenh",
     FL("cream", "M2.6 12c2.4-4 5.6-6 9.4-6s7 2 9.4 6c-2.4 4-5.6 6-9.4 6s-7-2-9.4-6z"),
     FLI("teal", circ(12, 12, 2.9)),
     mode="mono")

icon("gauge", "hiệu năng", "lenh",
     F("cream", "M5.9 19.1A8.6 8.6 0 1 1 18.1 19.1z"),
     L("M5.9 19.1A8.6 8.6 0 1 1 18.1 19.1"),
     I("M12 13l4.2-4.4"),
     L("M9.6 19.1h4.8", 2),
     mode="mono")

icon("weather", "mùa và thời tiết", "lenh",
     FL("gold", circ(8.4, 8.4, 3.2)),
     L("M8.4 2.4v1.4M2.4 8.4h1.4M4.2 4.2l1 1", 2),
     FL("white", "M9.6 19.8a3.6 3.6 0 0 1-.5-7.17 4.8 4.8 0 0 1 9.35.94 3.17 3.17 0 0 1-.45 6.23z"),
     mode="mono")

icon("cloudsave", "lưu trên mây", "lenh",
     FL("white", CLOUD),
     I("M12 15.8v-4.6M9.8 13.2l2.2-2.2 2.2 2.2"),
     mode="mono")

icon("reset", "chơi lại từ đầu", "lenh",
     L("M5 12a7 7 0 1 0 2.3-5.2"),
     L("M4.6 4.4v3.8h3.8"),
     mode="mono")

icon("figure", "mô hình nhân vật", "lenh",
     FL("skin", circ(12, 7, 3.4)),
     FL("teal", "M5.6 20.6c0-3.8 2.8-6.6 6.4-6.6s6.4 2.8 6.4 6.6z"),
     mode="mono")


# ---- output ----------------------------------------------------------------------------------

def body(name: str, flavour: str) -> str:
    """The inside of one icon. flavour: 'inline' (classes, styled by farm-ui.css), 'color' or 'line' (standalone files)."""
    spec = ICONS[name]
    stroke = INK if flavour == "color" else "currentColor"
    inline = flavour == "inline"
    out = []
    fills = [p for p in spec["parts"] if p[0] == "fill"]
    if fills and flavour != "line":
        paths = "".join(f'<path fill="{colour}" d="{d}"/>' for _, colour, d in fills)
        out.append(f'<g class="k">{paths}</g>' if inline else f"<g>{paths}</g>")
    lines = [p for p in spec["parts"] if p[0] in ("line", "inner")]
    if lines:
        paths = ""
        for kind, level, d in lines:
            classes = [c for c, on in (("in", kind == "inner" and inline), ("d2", level == 2 and inline)) if on]
            paths += "<path" + (f' class="{" ".join(classes)}"' if classes else "") + f' d="{d}"/>'
        if inline:
            out.append(f'<g class="ln">{paths}</g>')
        else:
            out.append(
                f'<g fill="none" stroke="{stroke}" stroke-width="{STROKE}" stroke-linecap="round" stroke-linejoin="round">{paths}</g>'
            )
    solids = [p for p in spec["parts"] if p[0] in ("solid", "solidin")]
    if solids:
        paths = ""
        for kind, level, d in solids:
            classes = [c for c, on in (("in", kind == "solidin" and inline), ("d2", level == 2 and inline)) if on]
            paths += "<path" + (' class="' + " ".join(classes) + '"' if classes else "") + ' d="' + d + '"/>'
        out.append(f'<g class="so">{paths}</g>' if inline else f'<g fill="{stroke}">{paths}</g>')
    inner = "".join(out)
    if spec["turn"]:
        inner = f'<g transform="{spec["turn"]}">{inner}</g>'
    return inner


def standalone(name: str, flavour: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
        f'role="img" aria-label="{ICONS[name]["label"]}">{body(name, flavour)}</svg>\n'
    )


def main() -> None:
    (HERE / "svg").mkdir(exist_ok=True)
    (HERE / "line").mkdir(exist_ok=True)
    for name in ICONS:
        (HERE / "svg" / f"{name}.svg").write_text(standalone(name, "color"), encoding="utf-8")
        (HERE / "line" / f"{name}.svg").write_text(standalone(name, "line"), encoding="utf-8")
    symbols = "".join(f'<symbol id="i-{name}" viewBox="0 0 24 24">{body(name, "color")}</symbol>' for name in ICONS)
    sprite = f'<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true">{symbols}</svg>'
    (HERE / "sprite.svg").write_text(sprite + "\n", encoding="utf-8")
    index = [
        {"name": name, "label": spec["label"], "group": spec["group"], "mode": spec["mode"]}
        for name, spec in ICONS.items()
    ]
    (HERE / "icons.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    bodies = {name: body(name, "inline") for name in ICONS}
    script = (
        "// Generated by build_icons.py: do not edit by hand.\n"
        "// farmIcon('coin') returns an inline <svg class=\"ic\">; farmIcon('coin', 'mono s16') adds classes.\n"
        "// Inside an icon: g.k = colour fills, g.ln = outline strokes, g.so = solid marks, .in = on top of a fill, .d2 = dropped at 16 px.\n"
        "// The look (weight, one-colour mode, sizes) is in farm-ui.css, block \"icons\".\n"
        f"window.FARM_ICONS = {json.dumps(index, ensure_ascii=False)};\n"
        f"window.FARM_ICON = {json.dumps(bodies, ensure_ascii=False)};\n"
        "window.farmIcon = function (name, classes) {\n"
        "  return '<svg class=\"ic' + (classes ? ' ' + classes : '') + '\" viewBox=\"0 0 24 24\" aria-hidden=\"true\">' + (window.FARM_ICON[name] || '') + '</svg>';\n"
        "};\n"
    )
    (HERE / "icons.js").write_text(script, encoding="utf-8")
    print(f"{len(ICONS)} icons; icons.js {len(script)} bytes; sprite.svg {len(sprite)} bytes")


if __name__ == "__main__":
    main()
