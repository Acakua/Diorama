"""U1 capture helpers (Python side): drive shoot.mjs, run the audits, build comparison sheets.
The browser must already be up:  PT_PORT=9384 PT_WEB=8784 node tools/orchestra/playtest.mjs start U1 --fresh
"""
import json
import os
import pathlib
import re
import subprocess

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[5]
evidence = ROOT / "production" / "qa" / "evidence" / "U1"
before_dir = evidence / "before"
after_dir = evidence / "after"
tools_dir = evidence / "tools"
proto_dir = ROOT / "prototypes" / "u1-farm-ui"
img_dir = proto_dir / "img"
css_path = proto_dir / "farm-ui.css"
js_path = proto_dir / "farm-ui.js"
build_path = ROOT / "assets" / "ui" / "icons" / "build_icons.py"
PROTO_URL = "http://localhost:8784/prototypes/u1-farm-ui/index.html"
ICONS_URL = "http://localhost:8784/prototypes/u1-farm-ui/icons.html"
READY = "document.readyState==='complete' && !!window.farmIcon && document.fonts.status==='loaded'"
VIEWS = {"1600": (1600, 900), "1280": (1280, 720), "412": (412, 860)}


def font(size, bold=False):
    for name in (("seguisb.ttf", "arialbd.ttf") if bold else ("segoeui.ttf", "arial.ttf")):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


label_font = font(22, True)
small_font = font(17)


def scene_names():
    source = js_path.read_text(encoding="utf-8")
    names = re.findall(r"\n  '?([\w-]+)'?:\s*\{", source[source.find("const SCENES"):])
    return names[:names.index("sign-leaves-low") + 1]


def run_plan(name, steps, timeout=420):
    plan_path = tools_dir / "plans" / f"{name}.json"
    plan_path.write_text(json.dumps(steps, ensure_ascii=False, indent=1), encoding="utf-8")
    env = dict(os.environ, PT_PORT="9384")
    result = subprocess.run(
        ["node", str(tools_dir / "shoot.mjs"), str(plan_path)],
        capture_output=True, text=True, encoding="utf-8", env=env, timeout=timeout,
    )
    return result.stdout + result.stderr


def scene_url(scene):
    return f"{PROTO_URL}?s={scene}&shot=1&v={os.urandom(3).hex()}"


def shoot_scenes(scenes, size=(1600, 900), suffix="1600", folder=after_dir, plan_name="proto"):
    steps = [{"size": list(size)}]
    paths = []
    for scene in scenes:
        target = folder / f"{scene}-{suffix}.jpg"
        steps += [{"go": scene_url(scene), "ready": READY, "settle": 700}, {"shot": str(target), "quality": 92}]
        paths.append(target)
    log = run_plan(plan_name, steps)
    errors = [line for line in log.splitlines() if '"error"' in line or '"ready":false' in line]
    return paths, errors


def run_audit(script, scenes, views, plan_name):
    results = {}
    for suffix, size in views.items():
        steps = [{"size": list(size)}]
        for scene in scenes:
            steps += [{"go": scene_url(scene), "ready": READY, "settle": 350}, {"file": str(tools_dir / script), "label": f"{scene}@{suffix}"}]
        for line in run_plan(plan_name, steps).splitlines():
            if not line.startswith("{"):
                continue
            entry = json.loads(line)
            if "eval" in entry:
                results[entry["eval"]] = entry["value"]
            elif "error" in entry:
                results.setdefault("_errors", []).append(line[:300])
    return results


def audit_layout(scenes=None, views=None, save=True):
    results = run_audit("layout-audit.js", scenes or scene_names(), views or VIEWS, "layout-audit")
    if save:
        (evidence / "layout-audit.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    return results


def audit_contrast(scenes=None, views=None, save=True):
    results = run_audit("contrast-audit.js", scenes or scene_names(), views or {"1600": VIEWS["1600"], "412": VIEWS["412"]}, "contrast-audit")
    if save:
        (evidence / "contrast-audit.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    return results


def layout_problems(results):
    grouped = {}
    for key, value in results.items():
        if key == "_errors" or value is None:
            grouped.setdefault("no value", []).append(key)
            continue
        for rule, detail in value.items():
            if isinstance(detail, dict) and detail.get("pass") is False:
                trimmed = {k: v for k, v in detail.items() if v not in ([], 0, True, None) and k not in ("pass", "n", "edge", "want", "shown", "underOpenPanel")}
                grouped.setdefault(rule + " " + json.dumps(trimmed, ensure_ascii=False), []).append(key)
    return grouped


def contrast_problems(results):
    unique = {}
    for key, value in results.items():
        if key == "_errors" or not value:
            continue
        for item in value["failing"]:
            unique.setdefault((item["surface"], item["fg"], item["bg"], item["px"]), [item, []])[1].append(key)
    return unique


def audit_icons(save=True):
    log = run_plan("icon-audit", [
        {"size": [1600, 900]},
        {"go": f"{ICONS_URL}?v={os.urandom(3).hex()}", "ready": "document.readyState==='complete' && !!window.farmIcon", "settle": 300},
        {"file": str(tools_dir / "icon-audit.js"), "label": "audit"},
    ])
    line = [l for l in log.splitlines() if '"audit"' in l][0]
    value = json.loads(line)["value"]
    result = json.loads(value) if isinstance(value, str) else value
    if save:
        (evidence / "icon-audit.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    return result


def shoot_icons(name="icons-sheet"):
    go = {"go": f"{ICONS_URL}?v={os.urandom(3).hex()}", "ready": "document.readyState==='complete' && document.fonts.status==='loaded'", "settle": 700}
    log = run_plan("icons-sheet", [{"size": [1600, 1000, 1]}, go, {"eval": "document.documentElement.scrollHeight"}])
    height = int(json.loads(log.strip().splitlines()[-1])["value"])
    run_plan("icons-sheet", [{"size": [1600, height, 1]}, {"wait": 400}, {"shot": str(after_dir / f"{name}.png")}])
    return after_dir / f"{name}.png", height


def edit(path, pairs):
    path = pathlib.Path(path)
    source = path.read_text(encoding="utf-8")
    for old, new in pairs:
        if source.count(old) != 1:
            raise ValueError(f"{path.name}: expected one match, found {source.count(old)} for: {old[:70]!r}")
        source = source.replace(old, new)
    path.write_text(source, encoding="utf-8")


def open_shot(name, suffix="1600", folder=after_dir):
    return Image.open(folder / f"{name}-{suffix}.jpg").convert("RGB")


def labelled(picture, text, note=""):
    bar = 40
    out = Image.new("RGB", (picture.width, picture.height + bar), "#14201f")
    out.paste(picture, (0, bar))
    draw = ImageDraw.Draw(out)
    draw.text((12, 6), text, font=label_font, fill="#e9b872" if text.startswith("SAU") else "#f4efe2")
    if note:
        draw.text((12 + draw.textlength(text, font=label_font) + 16, 10), note, font=small_font, fill="#f4efe2")
    return out


def fit(picture, width=None, height=None):
    if width:
        return picture.resize((width, round(picture.height * width / picture.width)), Image.LANCZOS)
    return picture.resize((round(picture.width * height / picture.height), height), Image.LANCZOS)


def stack(parts, gap=10, horizontal=False):
    if horizontal:
        out = Image.new("RGB", (sum(p.width for p in parts) + gap * (len(parts) - 1), max(p.height for p in parts)), "#0b1211")
        x = 0
        for p in parts:
            out.paste(p, (x, 0))
            x += p.width + gap
        return out
    out = Image.new("RGB", (max(p.width for p in parts), sum(p.height for p in parts) + gap * (len(parts) - 1)), "#0b1211")
    y = 0
    for p in parts:
        out.paste(p, (0, y))
        y += p.height + gap
    return out


def phone_strip(names, suffix="412"):
    return stack([open_shot(name, suffix) for name in names], gap=8, horizontal=True)
