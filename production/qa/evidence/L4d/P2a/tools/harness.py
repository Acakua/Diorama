"""P2a evidence harness (Vector): staged page, views, captures. Used from the Python tool; nothing here is loaded by the game.

The staged page is a frozen copy of dao-coi-nuoc.html with <base href="/"> and the two asset names taken from the query
string (?under=...&pines=...), so "before" and "after" are shot on the same page code. The browser is the one that
`PT_PORT=9390 node tools/orchestra/playtest.mjs start p2a` opened.
"""
import importlib.util
import json
import os
import subprocess
import time
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[6]
P2 = ROOT / "production/qa/evidence/L4d/P2a"
STAGE = P2 / "stage"
WIP = P2 / "wip"
STAGE_URL = "http://localhost:8765/production/qa/evidence/L4d/P2a/stage/page.html"
BEFORE = {"under": "production/qa/evidence/L4d/P2a/stage/before-dao-under.js", "pines": "production/qa/evidence/L4d/P2a/stage/before-dao-pines.js"}
AFTER = {"under": "production/qa/evidence/L4d/P2a/stage/dao-under.js", "pines": "production/qa/evidence/L4d/P2a/stage/dao-pines.js"}

PREP = """(() => { const D = window.__dao, GA = D.growArt, want = {"coop": 3, "_tw": [10, 10, 10]};
  for (const z in GA.bands) { let mx = 0; for (const b of GA.bands[z]) { mx = Math.max(mx, b.from); if (isFinite(b.to)) mx = Math.max(mx, b.to); }
    GA.apply(z, (z in want) ? want[z] : mx); }
  D.W.def.tw = want._tw; GA.apply('marks');
  if (!document.getElementById('pt-hide')) { const s = document.createElement('style'); s.id = 'pt-hide'; s.textContent = 'body>*:not(canvas){visibility:hidden!important}'; document.head.appendChild(s); }
  if (!window.__log) { window.__log = []; const push = (k, a) => window.__log.push(k + ': ' + [...a].map(x => (x && x.stack) || String(x)).join(' ').slice(0, 300));
    for (const k of ['error', 'warn']) { const f = console[k]; console[k] = function () { push(k, arguments); return f.apply(console, arguments); }; }
    window.addEventListener('error', e => push('onerror', [e.message])); window.addEventListener('unhandledrejection', e => push('rejection', [e.reason])); }
  D.W.wxWant = 'clear'; D.W.seaWant = 2; D.anchor = false; return 1; })()"""

VIEWS = {
    # the underside
    "default": ([-32.6, 29.5, 36.3], [0, 1, 0]),
    "side": ([-27, 1.5, 31], [0, -3.5, 0]),
    "below-far": ([-22, -24, 30], [0.5, -6, 0]),
    "below-b": ([21, -25, -27], [0.5, -6, 0]),
    "rim": ([-14.5, -0.3, 16.0], [-8.7, -1.7, 9.7]),
    "vine": ([-15.4, -0.6, 8.9], [-11.26, -1.5, 6.5]),
    "blocks": ([12.5, -3.0, 21.5], [6.0, -4.6, 10.5]),
    "heart": ([4.5, -17.5, 13.5], [1.1, -12.4, -0.8]),
    # the pines
    "pines-close": ([-2, 12, 12], [-8, 3.6, -8]),
    "pines-lowangle": ([-4.5, 3.2, 4.5], [-8.5, 4.4, -8]),
    "pines-right": ([24, 6.5, -17], [9.6, 3.0, -7.2]),
    "pines-top": ([-3.5, 10.0, 0.5], [-9.4, 7.6, -7.6]),
}


def shoot(plan, timeout=560):
    """Run a plan through shoot.mjs; returns its JSON lines."""
    plan_path = P2 / "tools" / "plan.json"
    plan_path.write_text(json.dumps(plan), encoding="utf-8")
    env = dict(os.environ, PT_PORT="9390")
    r = subprocess.run(["node", str(P2 / "tools" / "shoot.mjs"), str(plan_path)], capture_output=True, text=True, env=env, timeout=timeout, encoding="utf-8", cwd=ROOT)
    out = []
    for line in r.stdout.splitlines():
        try:
            out.append(json.loads(line))
        except Exception:
            out.append(line)
    if r.stderr.strip():
        out.append({"stderr": r.stderr[-500:]})
    return out


def shot_name(tag, view, quality="high", hour=12, season=None):
    return f"{tag}-{view}-{quality}" + ("" if hour == 12 else f"-{hour}h") + ("-winter" if season == 3 else "")


def view_steps(tag, view, quality="high", hour=12, season=None, out_dir=None):
    pos, target = VIEWS[view]
    sea = 3 if season == 3 else 2
    setup = "(() => { const D = window.__dao; D.perf.setQ('%s'); D.W.wxWant = 'clear'; D.W.seaWant = %d; D.setHour(%s); D.anchor = false; D.setView(%s, %s); return 1; })()" % (
        quality, sea, hour, json.dumps(pos), json.dumps(target))
    again = "(() => { const D = window.__dao; D.setHour(%s); D.setView(%s, %s); return D.perf.stats.level + ' under L' + D.deep.rock.l + ' pines L' + D.anim.pineArt.l; })()" % (hour, json.dumps(pos), json.dumps(target))
    name = shot_name(tag, view, quality, hour, season)
    return [{"eval": setup, "quiet": True}, {"wait": 7000 if season == 3 else 1300}, {"eval": again, "label": name}, {"wait": 500}, {"shot": str((out_dir or P2) / (name + ".jpg"))}]


def capture(tag, assets, shots, out_dir=None):
    """Load the staged page with the given asset files and take the shots (winter ones last: the page saves the season)."""
    url = STAGE_URL + "?pt=" + str(int(time.time())) + "".join(f"&{k}={v}" for k, v in assets.items())
    plan = [{"go": url}, {"eval": PREP, "label": "prep"}, {"wait": 8000}]
    for shot in shots:
        plan += view_steps(tag, out_dir=out_dir, **shot)
    plan.append({"eval": "JSON.stringify((window.__log||[]).slice(0,8))", "label": "console"})
    plan += [{"eval": "(() => { window.__dao.W.seaWant = 2; return 1 })()", "quiet": True}, {"wait": 9000}]
    return shoot(plan)


def brief(result):
    return [r for r in result if not isinstance(r, dict) or "error" in r or "stderr" in r or r.get("eval") == "console" or ("go" in r and not r.get("ready"))]


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pack_to_stage(which):
    """Run blender/pack_<which>.py with its output folder turned to the stage (the files in the repo root stay as they are)."""
    module = load_module(ROOT / "blender" / f"pack_{which}.py", f"pack_{which}_stage")
    module.ROOT = STAGE
    return module.main()


def sheet(names, cols=2, width=950, folder=None):
    images = [Image.open((folder or P2) / n) for n in names]
    height = int(images[0].height * width / images[0].width)
    rows = (len(images) + cols - 1) // cols
    out = Image.new("RGB", (width * cols, height * rows), "black")
    for i, im in enumerate(images):
        out.paste(im.resize((width, height), Image.LANCZOS), ((i % cols) * width, (i // cols) * height))
    return out


def crop(path, box, scale=1.0):
    im = Image.open(path).crop(box)
    if scale != 1.0:
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    return im


SET_A = [{"view": "default"}, {"view": "default", "quality": "low"}, {"view": "side"}, {"view": "side", "quality": "low"}, {"view": "side", "hour": 18}, {"view": "side", "hour": 22},
         {"view": "below-far"}, {"view": "below-far", "quality": "low"}, {"view": "below-b"}, {"view": "rim"}, {"view": "rim", "quality": "low"}, {"view": "vine"}, {"view": "vine", "quality": "low"},
         {"view": "blocks"}, {"view": "rim", "season": 3}, {"view": "side", "season": 3}, {"view": "default", "season": 3}]
SET_B = [{"view": "pines-close"}, {"view": "pines-close", "quality": "low"}, {"view": "pines-close", "hour": 18}, {"view": "pines-lowangle"}, {"view": "pines-lowangle", "quality": "low"},
         {"view": "pines-right"}, {"view": "pines-top"}, {"view": "pines-top", "quality": "low"}, {"view": "pines-close", "season": 3}, {"view": "pines-close", "quality": "low", "season": 3}]
