"""B11 helpers for the orchestrator's Python session: run a capture plan in the playtest browser, read its results, edit the page.

    import sys; sys.path.insert(0, 'production/qa/evidence/L4d/B11/tools'); from b11 import *
"""
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
EVIDENCE = ROOT / "production" / "qa" / "evidence" / "L4d" / "B11"
TOOL_DIR = EVIDENCE / "tools"
PLAN_DIR = TOOL_DIR / "plans"
PLAN_DIR.mkdir(exist_ok=True)
PAGE_PATH = ROOT / "dao-coi-nuoc.html"
BASE_URL = "http://localhost:8767"
PAGE_URL = BASE_URL + "/dao-coi-nuoc.html"
BEFORE_URL = BASE_URL + "/production/qa/evidence/L4d/B11/stage/before.html"
BLANK_URL = BASE_URL + "/production/qa/evidence/L4d/B11/tools/README.md"
T = "production/qa/evidence/L4d/B11/tools/"
E = "production/qa/evidence/L4d/B11/"
ENVIRONMENT = dict(os.environ, PT_PORT="9381", PT_WEB="8767")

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


LESS = {"garden": 1, "wood": 1, "dock": 1, "mill": 1, "house": 1, "stones": 1, "meadow": 1, "deep": 1, "wheel": 1, "bridge": 1}
BUY_ORDER = ["garden", "wood", "dock", "mill", "house", "stones", "meadow", "deep", "wheel", "bridge"]
RICH = "(() => { const W = window.__dao.W; W.coins = 1e6; W.wood = 1e6; W.def.cry = 1e6; W.grow.bought = 200; window.__dao.grow.dirty = true; window.__buyAt = performance.now() - window.__fp.t0; return window.__dao.grow.level() })()"


def buy_steps(zones, pause=4000):
    steps = []
    for zone in zones:
        steps.append({
            "eval": f"(() => {{ const G = window.__dao.grow, before = G.tier('{zone}'), why = G.can('{zone}'); G.build('{zone}'); return '{zone} ' + before + ' -> ' + G.tier('{zone}') + ' ' + why }})()",
            "label": "buy " + zone,
            "quiet": True,
        })
        steps.append({"wait": pause})
    return steps


def measure_fold(url, label, part="both"):
    """Fold's own cost as the page opens (new island, then a built-up one) and as tiers are bought, read by foldprobe.js."""
    young = [
        *fresh_session(url + "?open=" + label, inject=T + "foldprobe.js"),
        {"wait": 12000},
        {"file": T + "foldread.js", "args": {"since": 0}, "label": "open-fresh"},
        {"eval": RICH, "label": "rich", "quiet": True},
        *buy_steps(ZONES),
        {"file": T + "foldread.js", "args": {"since": -1}, "label": "buys-young"},
        {"eval": "JSON.stringify(window.__log || [])", "label": "log"},
    ]
    late = [
        {"inject": T + "foldprobe.js"},
        {"file": T + "buildsave.js", "args": {"less": LESS}, "label": "buildsave", "quiet": True},
        {"wait": 2500},
        {"go": url + "?open2=" + label},
        {"wait": 12000},
        {"file": T + "foldread.js", "args": {"since": 0}, "label": "open-built"},
        {"eval": RICH, "label": "rich", "quiet": True},
        *buy_steps(BUY_ORDER),
        {"file": T + "foldread.js", "args": {"since": -1}, "label": "buys-late"},
        {"eval": "JSON.stringify(window.__log || [])", "label": "log"},
    ]
    record = {}
    for name, steps in (("young", young), ("late", late)):
        if part not in ("both", name):
            continue
        for result in run_plan(f"fold-{label}-{name}", steps):
            if result.get("eval") in ("open-fresh", "buys-young", "open-built", "buys-late"):
                record[result["eval"]] = value_of(result)
            if "error" in result or "stderr" in result:
                record.setdefault("errors", []).append(result)
    return record


def fold_summary(record):
    for name in ("open-fresh", "buys-young", "open-built", "buys-late"):
        data = record.get(name)
        if not data:
            print(name, "missing")
            continue
        bakes, steps, renders = data["bakes"], data["steps"], data["renders"]
        print(
            f"{name:11s} copies n={bakes['n']:3d} sum={bakes['sumMs']:7.1f} max={bakes['maxMs']:6.2f} | "
            f"Fold.step frames={steps['n']} sum={steps['sumMs']:7.1f} top={[s[1] for s in steps['top'][:4]]} >2ms:{steps['over2']} >5:{steps['over5']} >10:{steps['over10']} | "
            f"render top={[r[1] for r in renders['top'][:3]]} | fold.bakes={data['fold']['bakes']} fills={data['fold']['fills']}"
        )
    if record.get("errors"):
        print("ERRORS", record["errors"])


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


def tower_shots(url, tag, level="high", default_too=True):
    """Winter, noon: the opening view, then the tower's cone from four sides; pictures go to stage/tower-<tag>-<side>.jpg."""
    S = E + f"stage/tower-{tag}-"
    steps = [
        *built_session(url + "?tower=" + tag, level=level),
        {"eval": "(() => { const D = window.__dao; D.setHour(12); D.W.seaWant = 3; D.W.wxWant = 'clear'; return 1 })()", "quiet": True},
        {"wait": 10000},
        {"file": T + "tiers.js", "quiet": True},
        {"wait": 800},
    ]
    if default_too:
        steps += [{"eval": HOLD, "label": "snow default"}, {"shot": S + "default.jpg", "quality": 90}, {"eval": THAW, "quiet": True}]
    for side in SIDES:
        steps += [
            {"file": T + "towerview.js", "args": {"side": side}, "quiet": True},
            {"wait": 600},
            {"eval": HOLD, "label": "snow " + side},
            {"shot": S + side + ".jpg", "quality": 92},
            {"eval": THAW, "quiet": True},
        ]
    steps.append({"eval": "(() => { const D = window.__dao; D.W.seaWant = -1; D.W.wxWant = null; return JSON.stringify(window.__log) })()", "label": "log"})
    return run_plan("tower-" + tag, steps)
