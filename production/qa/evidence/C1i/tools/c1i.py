# C1i: helpers for the runs behind production/qa/evidence/C1i/. Observations only, no verdict.
# Needs the headless test browser (no window):
#   PT_PORT=9383 PT_WEB=8783 node tools/orchestra/playtest.mjs start C1i --fresh
# Then, from the repo root:
#   import sys; sys.path.insert(0, "production/qa/evidence/C1i/tools"); from c1i import *
# U1i's helpers are reused as they are (production/qa/evidence/U1i/tools); they name port 9384 / 8784 in their own text,
# so their run(), pt() and BASE_URL are pointed at this session's browser here instead of being edited there.
# C1's page tools are reused too (prototypes/c1-tomori/tools: page-setup.js, page-save.js, page-tomo.js, page-soles.js).
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[5]
EV = ROOT / "production/qa/evidence/C1i"
TOOLS = EV / "tools"
STAGE = EV / "stage"
U1I_TOOLS = ROOT / "production/qa/evidence/U1i/tools"
C1_TOOLS = ROOT / "prototypes/c1-tomori/tools"
PT_PORT = "9383"
PT_WEB = "8783"
BASE_URL = f"http://localhost:{PT_WEB}/"
PAGE = "dao-coi-nuoc.html"
# the page as dd34c83 left it, plus <base href="/"> and a hook to its last pass (dbg.post), nothing else
BEFORE_PAGE = "production/qa/evidence/C1i/stage/page-before.html"
ENV = dict(os.environ, PT_PORT=PT_PORT, PT_WEB=PT_WEB)

# The page counts a minute without frames as time away and moves its clock on (Away.tick). These runs hold the page
# still between steps, so every step that evaluates something first tells the page it has just been seen.
SEEN = {"eval": "__dao.away.seen=Date.now();1", "quiet": True}
# the day's own choices, so that an hour always means the same activity (C1's plans used the same)
DAY_PLAN = {"late": False, "morning": "chop", "a": "practice", "b": "fish", "c": "tea", "fly": True, "eve": "night"}
UNDER_FAR = {"pos": [-34.4, -10.75, 46.2], "target": [-5, -4.87, 7]}   # A1e's far view of the underside
ROI_A1E = [484, 362, 633, 425]   # A1e's region on the left flank (382..500 x 286..336 of 1264 x 705), in a 1600 x 900 page


def run_raw(plan, timeout=900):
    """Runs a plan with U1i's shoot.mjs (real input, page errors); returns its JSON lines."""
    plan_file = TOOLS / "_plan.json"
    plan_file.write_text(json.dumps(plan, ensure_ascii=False), encoding="utf-8")
    result = subprocess.run(
        ["node", str(U1I_TOOLS / "shoot.mjs"), str(plan_file)],
        capture_output=True, text=True, encoding="utf-8", env=ENV, timeout=timeout, cwd=ROOT,
    )
    out = []
    for line in result.stdout.splitlines():
        try:
            out.append(json.loads(line))
        except Exception:
            out.append(line)
    if result.stderr.strip():
        out.append({"stderr": result.stderr[-400:]})
    return out


def run(plan, timeout=900):
    """run_raw, with the page told it has been seen before every evaluating step (not after a navigation)."""
    out = []
    loaded = True
    for step in plan:
        if isinstance(step, dict) and "go" in step:
            loaded = True
        if isinstance(step, dict) and ("file" in step or "eval" in step) and step is not SEEN and loaded:
            out.append(SEEN)
        out.append(step)
    return run_raw(out, timeout=timeout)


def pt(*args, timeout=180):
    result = subprocess.run(
        ["node", "tools/orchestra/playtest.mjs", *map(str, args)],
        capture_output=True, text=True, encoding="utf-8", env=ENV, cwd=ROOT, timeout=timeout,
    )
    return (result.stdout + result.stderr).strip()


def problems(lines):
    return [str(x)[:500] for x in lines if isinstance(x, dict) and ("error" in x or "pageErrors" in x or "stderr" in x)]


def values(lines, label):
    out = []
    for x in lines:
        if isinstance(x, dict) and x.get("eval") == label:
            value = x.get("value")
            if isinstance(value, str):
                try:
                    value = json.loads(value)
                except Exception:
                    pass
            out.append(value)
    return out


def labelled(lines, prefix):
    """{label without prefix: parsed value} for every result whose label starts with prefix."""
    out = {}
    for x in lines:
        if isinstance(x, dict) and str(x.get("eval", "")).startswith(prefix):
            value = x.get("value")
            if isinstance(value, str):
                try:
                    value = json.loads(value)
                except Exception:
                    pass
            out[x["eval"][len(prefix):]] = value
    return out


def js(name, args=None, label=None, tools=TOOLS):
    step = {"file": str(tools / name), "label": label or name}
    if args is not None:
        step["args"] = args
    return step


def go(page=PAGE, settle=2500):
    ready = "!!(window.__dao&&window.__dao.V&&window.__dao.V.vrm&&window.__dao.anim&&window.__dao.anim.smallArt&&window.__dao.anim.propArt)"
    return {"go": BASE_URL + page + "?t=" + str(int(time.time() * 1000)), "ready": ready, "settle": settle}


def setup_steps(q, hour, sea=2, ui=False, focus="wood"):
    """C1's page-setup.js: quality, clear weather, the season, the day's plan and Nao's request, the hour; the UI hidden unless ui."""
    return [js("page-setup.js", {"q": q, "hour": hour, "sea": sea, "wx": "clear", "ui": ui, "plan": DAY_PLAN, "focus": focus}, "setup", C1_TOOLS)]


def tomo(args, label="tomo"):
    """C1's page-tomo.js: hold the page still and look at Tomori herself."""
    return js("page-tomo.js", args, label, C1_TOOLS)


def save_built():
    """A played-up island in this profile's save (C1's page-save.js: every zone at its last tier), then a reload."""
    r = run([js("page-save.js", {}, "save", C1_TOOLS), {"wait": 600}, go(PAGE)])
    return values(r, "save"), problems(r)


def hero(d=57, yaw=0):
    """The page's opening view, turned yaw degrees about the island."""
    dx, dy, dz = -.62, .56, .69
    length = math.sqrt(dx * dx + dy * dy + dz * dz)
    a = math.radians(yaw)
    x, z = dx * math.cos(a) + dz * math.sin(a), -dx * math.sin(a) + dz * math.cos(a)
    return {"pos": [x / length * d, dy / length * d + 1, z / length * d], "target": [0, 1, 0]}


def act_shots(tag, hour, views, focus="wood", q="high", sea=2, reload=False, frames=60, page_name=PAGE, outdir=STAGE, pre=None, post=None, quality=90):
    """Pictures of one activity: views = [(name, page-tomo args)]. Every view sets the hour again (she is put at her place) and lets `frames` frames pass."""
    plan = [{"size": [1600, 900]}] + ([go(page_name)] if reload else []) + (pre or []) + setup_steps(q, hour, sea, focus=focus)
    for name, a in views:
        a = dict({"hour": hour, "focus": focus, "frames": frames}, **a)
        plan += [tomo(a, "tomo:" + name), {"wait": 250}, {"shot": str(outdir / f"{tag}-{name}.jpg"), "quality": quality}]
    plan += (post or [])
    return run(plan, timeout=500)


def flare_capture(page_name, q, hour, view, tag, sets, rois, outdir=STAGE, sea=2):
    """One held view; the last pass redrawn over the same scene buffer for every (name, uniform changes) in sets, each with its picture and region means."""
    plan = [{"size": [1600, 900]}, go(page_name)] + setup_steps(q, hour, sea) + [{"wait": 300}, js("flare-view.js", dict(view, hour=hour), "view")]
    for name, changes in sets:
        plan += [js("flare-probe.js", {"set": changes, "rois": rois}, "probe:" + name), js("flare-probe.js", {"set": changes, "rois": {}, "keep": True}, "hold"),
                 {"wait": 250}, {"shot": str(outdir / f"{tag}-{name}.png")}, js("flare-restore.js", None, "restore")]
    r = run(plan, timeout=500)
    view_info = values(r, "view")
    return {"view": view_info[0] if view_info else None, "roi": {k: v["roi"] for k, v in labelled(r, "probe:").items()}, "problems": problems(r)}


def font(size=16):
    try:
        return ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", size)
    except Exception:
        return ImageFont.load_default()


def sheet(cells, cols, cell_w, path=None, label_h=28, gap=6, bg=(22, 22, 22), quality=90, title=None):
    """cells: (label, image path or PIL image, optional crop box). Every image is scaled to cell_w wide. Returns the PIL image."""
    ims = []
    for c in cells:
        im = c[1] if isinstance(c[1], Image.Image) else Image.open(c[1]).convert("RGB")
        if len(c) > 2 and c[2]:
            im = im.crop(c[2])
        h = round(im.height * cell_w / im.width)
        ims.append((c[0], im.resize((cell_w, h), Image.LANCZOS if cell_w <= im.width else Image.NEAREST)))
    rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
    top = 34 if title else 0
    height = top + sum(label_h + max(im.height for _, im in r) + gap for r in rows) + gap
    width = cols * cell_w + (cols + 1) * gap
    out = Image.new("RGB", (width, height), bg)
    d = ImageDraw.Draw(out)
    if title:
        d.text((gap + 2, 6), title, fill=(246, 240, 224), font=font(19))
    y = top + gap
    for r in rows:
        for i, (lab, im) in enumerate(r):
            x = gap + i * (cell_w + gap)
            d.text((x + 2, y + 3), lab, fill=(236, 230, 214), font=font(16))
            out.paste(im, (x, y + label_h))
        y += label_h + max(im.height for _, im in r) + gap
    if path:
        out.save(path, quality=quality)
    return out


def use_u1i():
    """U1i's modules with their browser calls pointed at this session's ports. Returns (r2_helpers, hands_test, r4_helpers)."""
    if str(U1I_TOOLS) not in sys.path:
        sys.path.insert(0, str(U1I_TOOLS))
    import u1i_helpers
    import r2_helpers
    import hands_test
    import r4_helpers
    for module in (u1i_helpers, r2_helpers, hands_test, r4_helpers):
        module.run = run_raw
        module.pt = lambda *a: pt(*a)[:300]
        module.BASE_URL = BASE_URL
    return r2_helpers, hands_test, r4_helpers
