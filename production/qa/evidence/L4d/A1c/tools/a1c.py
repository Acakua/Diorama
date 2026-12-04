"""A1c helpers (A1's, with this round's folder and ports) for the orchestrator's Python session: run a capture plan in the playtest browser, read its results, edit the page.

    import sys; sys.path.insert(0, 'production/qa/evidence/L4d/A1c/tools'); from a1c import *
"""
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
EVIDENCE = ROOT / "production" / "qa" / "evidence" / "L4d" / "A1c"
TOOL_DIR = EVIDENCE / "tools"
PLAN_DIR = TOOL_DIR / "plans"
PLAN_DIR.mkdir(exist_ok=True)
PAGE_PATH = ROOT / "dao-coi-nuoc.html"
BASE_URL = "http://localhost:8772"
PAGE_URL = BASE_URL + "/dao-coi-nuoc.html"
BEFORE_URL = BASE_URL + "/production/qa/evidence/L4d/A1c/stage/before.html"
BLANK_URL = BASE_URL + "/production/qa/evidence/L4d/A1c/tools/README.md"
T = "production/qa/evidence/L4d/A1c/tools/"
E = "production/qa/evidence/L4d/A1c/"
ENVIRONMENT = dict(os.environ, PT_PORT="9372", PT_WEB="8772")

WIPE = "(() => { for (const k of Object.keys(localStorage)) if (k.startsWith('dao')) localStorage.removeItem(k); return Object.keys(localStorage) })()"
SET_LOW = "(() => { localStorage.setItem('dao.perf', JSON.stringify({ q: 'low', f: 'auto' })); return localStorage.getItem('dao.perf') })()"
SET_HIGH = "(() => { localStorage.setItem('dao.perf', JSON.stringify({ q: 'high', f: 'auto' })); return localStorage.getItem('dao.perf') })()"
ZONES = ["house", "wheel", "garden", "wood", "coop", "dock", "mill", "bridge", "yard", "paths", "stones", "meadow", "deep"]


def run_plan(name, steps, timeout=580):
    """Write the plan beside the tools, run it with shoot.mjs and return one dict per printed JSON line."""
    plan_file = PLAN_DIR / f"{name}.json"
    plan_file.write_text(json.dumps(steps, ensure_ascii=False, indent=1), encoding="utf-8")
    completed = subprocess.run(
        ["node", str(TOOL_DIR / "shoot.mjs"), str(plan_file)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=ENVIRONMENT,
        timeout=timeout,
        cwd=ROOT,
    )
    results = []
    for output_line in completed.stdout.splitlines():
        try:
            results.append(json.loads(output_line))
        except json.JSONDecodeError:
            results.append({"raw": output_line})
    if completed.stderr.strip():
        results.append({"stderr": completed.stderr[-800:]})
    return results


def value_of(result):
    value = result.get("value")
    if isinstance(value, str):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value
    return value


def show_results(results, limit=1800):
    for result in results:
        label = result.get("eval") or result.get("go") or result.get("inject") or result.get("shot") or "?"
        body = value_of(result) if "value" in result else result
        print(label, "::", json.dumps(body, ensure_ascii=False)[:limit])


def fresh_session(url, level="low", inject=None, settle=None):
    """Steps that wipe the save, pin the quality level and open the page."""
    steps = [
        {"go": BLANK_URL, "ready": "true", "settle": 200},
        {"eval": WIPE, "quiet": True},
        {"eval": SET_LOW if level == "low" else SET_HIGH, "quiet": True},
    ]
    if inject:
        steps.append({"inject": inject})
    go = {"go": url}
    if settle:
        go["settle"] = settle
    steps.append(go)
    return steps


def read_page():
    """The page as text, with its byte-order mark and CRLF line ends kept."""
    return PAGE_PATH.read_bytes().decode("utf-8")


def write_page(text):
    PAGE_PATH.write_bytes(text.encode("utf-8"))


def edit_page(old, new, count=1):
    """Replace `old` by `new`; it must occur exactly `count` times."""
    text = read_page()
    found = text.count(old)
    if found != count:
        raise ValueError(f"expected {count} occurrence(s), found {found}: {old[:80]!r}")
    write_page(text.replace(old, new))
    return len(new) - len(old)


def check_page():
    completed = subprocess.run(
        ["node", "tools/orchestra/check-page.mjs", "dao-coi-nuoc.html"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=ROOT,
        timeout=120,
    )
    return (completed.stdout + completed.stderr).strip()


# a change of level that is still fading when the page is held would be frozen half way: let it finish first
HOLD = "(() => { const D = window.__dao, L = D.dbg.LodFade; D.perf.drive(1e-6); for (let i = 0; i < 60 && L && L.live.length; i++) D.bench(1); window.__t0 = D.dbg.U.time.value; for (let i = 0; i < 3; i++) { D.dbg.U.time.value = window.__t0; D.bench(1); } return +D.dbg.U.snow.value.toFixed(2) })()"
THAW = "(() => { window.__dao.perf.drive(0); return 1 })()"
SIDES = ("front", "right", "back", "left")


def make_before_page():
    """The page at HEAD with <base href="/"> after its first <meta>, as stage/before.html (delete it when the round ends)."""
    stage = EVIDENCE / "stage"
    stage.mkdir(exist_ok=True)
    text = subprocess.run(["git", "show", "HEAD:dao-coi-nuoc.html"], capture_output=True, check=True, cwd=ROOT).stdout.decode("utf-8")
    cut = text.index(">", text.index("<meta")) + 1
    (stage / "before.html").write_text(text[:cut] + '<base href="/">' + text[cut:], encoding="utf-8", newline="")
    return stage


def built_session(url, level="low"):
    """A new save with every structure previewed at its last tier (tiers.js, run twice: the preview is not sticky)."""
    return [
        *fresh_session(url, level=level),
        {"wait": 8000},
        {"file": T + "setup.js", "quiet": True},
        {"eval": "window.__dao.perf.setQ('%s')" % level, "quiet": True},
        {"file": T + "tiers.js", "quiet": True},
        {"wait": 2500},
        {"file": T + "tiers.js", "quiet": True},
        {"wait": 1500},
    ]



# ---- A1c additions ----
import time
from PIL import Image, ImageDraw, ImageFont

BEFORE_URL = BASE_URL + "/production/qa/evidence/L4d/A1c/stage/before.html"
RAW = EVIDENCE / "raw"
RAW.mkdir(exist_ok=True)
LOG_DIR = EVIDENCE / "raw" / "logs"
LOG_DIR.mkdir(exist_ok=True)
SETUP_SAVE = "(() => { const D = window.__dao, GA = D.growArt; D.W.grow.pal = 10; D.W.grow.t.house = Math.max(D.W.grow.t.house || 0, 3); D.W.grow.t.garden = Math.max(D.W.grow.t.garden || 0, 4); GA.hooks.pals(10); return JSON.stringify({ moth: D.crit2.mothOn, house: D.W.grow.t.house }) })()"


def session_steps(url, level):
    return [
        *built_session(url, level=level),
        {"file": T + "views.js", "quiet": True},
        {"eval": SETUP_SAVE, "label": "setup"},
        {"file": T + "tiers.js", "quiet": True},
        {"wait": 1200},
    ]


def view_steps(name, view_js, tag, hour=12, pre=None, post=None, hold=True, wait=900, tiers=True):
    """One held frame: set the hour, aim, let levels settle, hold, shoot, thaw."""
    steps = []
    if hour is not None:
        steps.append({"eval": "(() => { window.__dao.setHour(%s); return 1 })()" % hour, "quiet": True})
    if pre:
        steps.append({"eval": pre, "label": "pre " + name})
    steps += [{"eval": view_js, "label": "view " + name}, {"wait": wait}]
    if tiers:
        steps += [{"file": T + "tiers.js", "quiet": True}, {"eval": view_js, "quiet": True}, {"wait": 400}]
    if hold:
        steps.append({"eval": HOLD, "quiet": True})
    steps.append({"shot": E + "raw/%s-%s.jpg" % (name, tag), "quality": 92})
    if hold:
        steps.append({"eval": THAW, "quiet": True})
    if post:
        steps.append({"eval": post, "quiet": True})
    return steps


def local(obj, cam, tgt):
    return "JSON.stringify(window.__local(window.__dao.anim.%s, %s, %s))" % (obj, json.dumps(cam), json.dumps(tgt))


def world(cam, tgt):
    return "JSON.stringify(window.__world(%s, %s))" % (json.dumps(cam), json.dumps(tgt))


def set_steps(tag, url, level, shots):
    steps = session_steps(url, level)
    for shot in shots:
        steps += view_steps(
            shot["name"], shot["view"], "%s-%s" % (tag, level), hour=shot.get("hour", 12),
            pre=shot.get("pre"), post=shot.get("post"), hold=shot.get("hold", True), wait=shot.get("wait", 900),
            tiers=shot.get("tiers", True),
        )
    steps.append({"eval": "JSON.stringify(window.__log||[])", "label": "log"})
    return steps


def launch(name, steps):
    """Start a plan in the background; its JSON lines go to raw/logs/<name>.log. Only one plan may run at a time (one browser)."""
    plan_file = PLAN_DIR / f"{name}.json"
    plan_file.write_text(json.dumps(steps, ensure_ascii=False, indent=1), encoding="utf-8")
    log = open(LOG_DIR / f"{name}.log", "w", encoding="utf-8")
    return subprocess.Popen(["node", str(TOOL_DIR / "shoot.mjs"), str(plan_file)], stdout=log, stderr=subprocess.STDOUT, env=ENVIRONMENT, cwd=ROOT)


def launch_chain(pairs):
    """Run several plans one after another in the background: a small node-free chain through cmd."""
    names = []
    for name, steps in pairs:
        (PLAN_DIR / f"{name}.json").write_text(json.dumps(steps, ensure_ascii=False, indent=1), encoding="utf-8")
        names.append(name)
    script = LOG_DIR / ("chain-%d.cmd" % int(time.time()))
    rows = ["@echo off"]
    for name in names:
        rows.append('node "%s" "%s" > "%s" 2>&1' % (TOOL_DIR / "shoot.mjs", PLAN_DIR / f"{name}.json", LOG_DIR / f"{name}.log"))
    rows.append('echo done > "%s.done"' % script)
    script.write_text("\r\n".join(rows) + "\r\n", encoding="utf-8")
    subprocess.Popen(["cmd", "/c", str(script)], env=ENVIRONMENT, cwd=ROOT, creationflags=0x08000000)
    return script


def chain_done(script):
    return Path(str(script) + ".done").exists()


def read_log(name):
    path = LOG_DIR / f"{name}.log"
    rows = []
    if not path.exists():
        return rows
    for output_line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            rows.append(json.loads(output_line))
        except json.JSONDecodeError:
            rows.append({"raw": output_line})
    return rows


def problems(name):
    """Errors and the console log of a finished plan."""
    out = []
    for row in read_log(name):
        if "error" in row or "raw" in row or row.get("eval") == "log" or ("go" in row and not row.get("ready")):
            out.append(row)
    return out


def tile(names, crop=None, scale=None, columns=2):
    tiles = []
    for name in names:
        picture = Image.open(RAW / name).convert("RGB")
        if crop:
            picture = picture.crop(crop)
        if scale:
            picture = picture.resize((int(picture.width * scale), int(picture.height * scale)), Image.LANCZOS)
        tiles.append(picture)
    width, height = tiles[0].size
    columns = min(columns, len(tiles))
    rows = (len(tiles) + columns - 1) // columns
    sheet = Image.new("RGB", (width * columns, height * rows))
    for index, picture in enumerate(tiles):
        sheet.paste(picture, ((index % columns) * width, (index // columns) * height))
    return sheet


def font(size=15):
    for candidate in ("C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    return ImageFont.load_default()


def compare_sheet(out_name, rows, level, crop=None, left_tag="before", right_tag="after", left_label="BEFORE (A1b)", right_label="AFTER (A1c)", scale=None):
    """rows: [(shot name, caption)] or [(shot name, caption, crop)]. Left = before, right = after, same camera; one row per view. Saved as compare-<out_name>-<level>.jpg."""
    label_height = 26
    pictures = []
    for row in rows:
        name, caption = row[0], row[1]
        box = row[2] if len(row) > 2 else crop
        pair = []
        for tag in (left_tag, right_tag):
            picture = Image.open(RAW / ("%s-%s-%s.jpg" % (name, tag, level))).convert("RGB")
            if box:
                picture = picture.crop(box)
            if scale:
                picture = picture.resize((int(picture.width * scale), int(picture.height * scale)), Image.LANCZOS)
            pair.append(picture)
        pictures.append((caption, pair))
    width = max(p.width for _, pair in pictures for p in pair)
    total = sum(max(p.height for p in pair) + label_height for _, pair in pictures)
    sheet = Image.new("RGB", (width * 2 + 6, total), (14, 14, 20))
    draw = ImageDraw.Draw(sheet)
    face = font(15)
    y = 0
    for caption, pair in pictures:
        for column, (picture, label) in enumerate(zip(pair, (left_label, right_label))):
            x = column * (width + 6)
            draw.text((x + 8, y + 3), "%s · %s · %s" % (label, caption, "Cao" if level == "high" else "Thấp"), fill=(235, 235, 235), font=face)
            sheet.paste(picture, (x, y + label_height))
        y += max(p.height for p in pair) + label_height
    path = EVIDENCE / ("compare-%s-%s.jpg" % (out_name, level))
    sheet.save(path, quality=90)
    return path


def strip_sheet(out_name, shots, level, columns=3, crop=None, scale=None, tag="after"):
    """A sheet of after-only frames (sequences, extra hours): shots = [(shot name, caption)]."""
    label_height = 26
    pictures = []
    for name, caption in shots:
        picture = Image.open(RAW / ("%s-%s-%s.jpg" % (name, tag, level))).convert("RGB")
        if crop:
            picture = picture.crop(crop)
        if scale:
            picture = picture.resize((int(picture.width * scale), int(picture.height * scale)), Image.LANCZOS)
        pictures.append((caption, picture))
    width, height = pictures[0][1].size
    columns = min(columns, len(pictures))
    rows = (len(pictures) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * (width + 6) - 6, rows * (height + label_height)), (14, 14, 20))
    draw = ImageDraw.Draw(sheet)
    face = font(15)
    for index, (caption, picture) in enumerate(pictures):
        x = (index % columns) * (width + 6)
        y = (index // columns) * (height + label_height)
        draw.text((x + 8, y + 3), "%s · %s" % (caption, "Cao" if level == "high" else "Thấp"), fill=(235, 235, 235), font=face)
        sheet.paste(picture, (x, y + label_height))
    path = EVIDENCE / ("%s-%s.jpg" % (out_name, level))
    sheet.save(path, quality=90)
    return path


_page_cache = {}


def page_lines():
    text = read_page()
    return text, text.split("\n")


def grep_page(pattern, width=160, limit=40, flags=0):
    import re
    text, lines = page_lines()
    count = 0
    for line_number, line in enumerate(lines, 1):
        for match in re.finditer(pattern, line, flags):
            start = max(0, match.start() - width)
            end = min(len(line), match.end() + width)
            print(f"{line_number}:{match.start()}: {line[start:end]}")
            count += 1
            if count >= limit:
                return
