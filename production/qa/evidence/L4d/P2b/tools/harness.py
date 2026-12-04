"""P2b capture harness (as run in the Vector Python tool; kept for reference and reruns).

Stage page: a copy of dao-coi-nuoc.html with four edits (the live page is never touched):
  1. <base href="/"> after <meta charset> so the copy can live under production/qa/evidence/L4d/P2b/stage/
  2. loadScript('dao-small.js')    -> loadScript(new URLSearchParams(location.search).get('small')||'dao-small.js')
     and the same for 'critters' / 'props', so before/after assets load from one page
  3. <script>window.__p2bTurn=+(new URLSearchParams(location.search).get('turn')||0);</script> before the module
  4. in the pillar loop, o.rotation.set(0,0,0) -> o.rotation.set(0,(window.__p2bTurn||0)*i,0) (demo of the optional patch)
Before assets: git show HEAD:dao-small.js (and critters / props) saved as stage/before-dao-*.js.
After assets: blender/pack_<which>.py loaded with ROOT pointed at stage/.
Browser: PT_PORT=9390 node tools/orchestra/playtest.mjs start p2b ; driver tools/shoot.mjs.
"""
import importlib.util, json, os, re, subprocess, time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[6]
P2 = ROOT / "production/qa/evidence/L4d/P2b"
STAGE = P2 / "stage"
WIPD = P2 / "wip"
STAGE_URL = 'http://localhost:8765/production/qa/evidence/L4d/P2b/stage/page.html'
BEFORE = {'small': 'production/qa/evidence/L4d/P2b/stage/before-dao-small.js', 'critters': 'production/qa/evidence/L4d/P2b/stage/before-dao-critters.js', 'props': 'production/qa/evidence/L4d/P2b/stage/before-dao-props.js'}
AFTER = {'small': 'production/qa/evidence/L4d/P2b/stage/dao-small.js', 'critters': 'production/qa/evidence/L4d/P2b/stage/dao-critters.js', 'props': 'production/qa/evidence/L4d/P2b/stage/dao-props.js'}
PREP = '(() => { const D = window.__dao, GA = D.growArt, C = D.crit, want = {"coop": 3, "_tw": [10, 10, 10]};\n  D.W.grow.pal = 10; D.W.grow.t.house = Math.max(D.W.grow.t.house || 0, 3);\n  window.__max = () => { for (const z in GA.bands) { let mx = 0; for (const b of GA.bands[z]) { mx = Math.max(mx, b.from); if (isFinite(b.to)) mx = Math.max(mx, b.to); }\n    const t = (z in want) ? want[z] : mx; if (GA.shown[z] !== t) GA.apply(z, t); } };\n  window.__max();\n  D.W.def.tw = want._tw; GA.apply(\'marks\'); GA.hooks.pals(10);\n  C.owlOn = true; if (C.owl) { C.owl.o.visible = true; if (C.owl.perch) C.owl.perch.visible = true; }\n  if (D.life.logs) D.life.logs.count = 30;\n  if (!document.getElementById(\'pt-hide\')) { const s = document.createElement(\'style\'); s.id = \'pt-hide\'; s.textContent = \'body>*:not(canvas){visibility:hidden!important}\'; document.head.appendChild(s); }\n  if (!window.__log) { window.__log = []; const push = (k, a) => window.__log.push(k + \': \' + [...a].map(x => (x && x.stack) || String(x)).join(\' \').slice(0, 300));\n    for (const k of [\'error\', \'warn\']) { const f = console[k]; console[k] = function () { push(k, arguments); return f.apply(console, arguments); }; }\n    window.addEventListener(\'error\', e => push(\'onerror\', [e.message])); window.addEventListener(\'unhandledrejection\', e => push(\'rejection\', [e.reason])); }\n  window.__grass = show => { let scene = null, n = 0; for (let p = D.anim.houseG; p; p = p.parent) scene = p;\n    scene.traverse(o => { if (!o.isMesh) return; for (let p = o; p && p !== scene; p = p.parent) { if (p.userData.owner === \'buildGrass\') { (Array.isArray(o.material) ? o.material : [o.material]).forEach(m => { m.visible = show; }); n++; break; } if (p.userData.owner) break; } }); return n; };\n  window.__front = (g, dist, up, look) => { const v = D.anim.propArt.v.clone(); g.getWorldPosition(v); const a = g.rotation.y; return [[v.x + Math.sin(a + .5) * dist, v.y + up, v.z + Math.cos(a + .5) * dist], [v.x, v.y + look, v.z]]; };\n  D.W.wxWant = \'clear\'; D.W.seaWant = 2; D.anchor = false; return 1; })()'
RESET_SEASON = "(() => { try { if (window.__dao) { window.__dao.W.seaWant = 2; window.__dao.W.wxWant = 'clear'; } const q = JSON.parse(localStorage.getItem('dao-world') || 'null'); if (q) { q.seaWant = 2; q.wxWant = 'clear'; localStorage.setItem('dao-world', JSON.stringify(q)); } return 'season reset'; } catch (e) { return String(e); } })()"
WIDE = 'D.setView([-41.5,37.5,46.2],[0,1.5,0]);'
VIEWS = {'default': ([-32.6, 29.5, 36.3], [0, 1, 0], 'window.__max();'), 'pillar': ([0.9, 2.5, 6.9], [7.02, 1.45, 4.8], 'window.__max();'), 'tent': ([1.2, 3.6, 5.2], [3.7, 1.35, -0.35], "window.__max();GA.apply('house',0);"), 'sacks': ([3.7, 2.9, 2.0], [4.13, 0.9, 4.87], 'window.__max();'), 'boathouse-feet': ([5.6, 2.0, 4.6], [2.3, 0.5, 7.1], 'window.__max();'), 'bridge-roof': ([-4.9, 3.2, 8.0], [-2.43, 1.7, 0.55], 'window.__max();'), 'bridge-vine': ([-6.5, 2.2, 5.8], [-3.2, 1.5, 0.9], 'window.__max();'), 'stones-t0': ([-3.6, 4.4, 4.6], [-7.9, 0.9, -0.6], "window.__max();GA.apply('stones',0);"), 'stones-t1': ([-3.6, 4.4, 4.6], [-7.9, 0.9, -0.6], "window.__max();GA.apply('stones',1);"), 'wood': ([5.0, 3.8, 1.6], [8.6, 1.5, -3.8], "window.__max();GA.apply('wood',3);"), 'deck': ([-5.4, 6.3, -0.4], [-9.5, 3.3, -4.6], "window.__max();GA.apply('stones',3);"), 'garden': ([4.6, 3.6, 5.6], [8.0, 1.2, 1.2], 'window.__max();'), 'mill-sacks': ([10.6, 2.6, 11.6], [7.3, 0.9, 8.2], 'window.__max();'), 'mossling': {'js': 'window.__front(C.moss[1].g, 1.15, .42, .1)', 'pre': 'window.__max();window.__grass(false);', 'post': 'window.__grass(true)'}, 'mossling-back': {'js': '(() => { const v = window.__front(C.moss[1].g, 1.15, .5, .1); const t = v[1]; return [[2 * t[0] - v[0][0], v[0][1], 2 * t[2] - v[0][2]], t]; })()', 'pre': 'window.__max();window.__grass(false);', 'post': 'window.__grass(true)'}, 'owl': {'js': '(() => { const g = C.owl.o, v = D.anim.propArt.v.clone(), f = v.clone(); g.getWorldPosition(v); g.getWorldDirection(f); const sx = f.z, sz = -f.x; return [[v.x + f.x * 1.25 + sx * .45, v.y + .32, v.z + f.z * 1.25 + sz * .45], [v.x, v.y + .13, v.z]]; })()', 'pre': 'window.__max(); GA.hooks.pals(10);'}, 'cat': {'js': '(() => { const p = window.__catPin, a = .6 + .45; return [[p[0] + Math.sin(a) * 1.0, p[1] + .5, p[2] + Math.cos(a) * 1.0], [p[0], p[1] + .17, p[2]]]; })()', 'pre': 'window.__max();window.__grass(false);(() => { const c = D.life.cat; window.__catPin = [-1.0960018504840776, 0.6005422609712688, 8.261918670489276]; const p = window.__catPin; c.g.matrixAutoUpdate = false; c.g.position.set(p[0], p[1], p[2]); c.g.rotation.set(0, .6, 0); c.g.updateMatrix(); c.g.visible = true; })();', 'post': 'window.__grass(true); D.life.cat.g.matrixAutoUpdate = true'}, 'pillar0': ([0.8953527267322654, 2.62, 6.899461023857802], [7.0153527267322655, 1.5699999999999998, 4.799461023857801], 'window.__max();'), 'pillar1': ([-13.804613207145021, 2.7, 5.732728981987553], [-7.68461320714502, 1.65, 3.6327289819875532], 'window.__max();'), 'pillar2': ([-5.376258640764705, 2.75, -6.367399175104646], [0.7437413592352944, 1.7, -8.467399175104646], 'window.__max();'), 'moss0': {'js': 'window.__front(C.moss[0].g, 1.15, .42, .1)', 'pre': 'window.__max();window.__grass(false);', 'post': 'window.__grass(true)'}, 'moss1': {'js': 'window.__front(C.moss[1].g, 1.15, .42, .1)', 'pre': 'window.__max();window.__grass(false);', 'post': 'window.__grass(true)'}, 'moss2': {'js': 'window.__front(C.moss[2].g, 1.15, .42, .1)', 'pre': 'window.__max();window.__grass(false);', 'post': 'window.__grass(true)'}, 'moss3': {'js': 'window.__front(C.moss[3].g, 1.15, .42, .1)', 'pre': 'window.__max();window.__grass(false);', 'post': 'window.__grass(true)'}, 'moss4': {'js': 'window.__front(C.moss[4].g, 1.15, .42, .1)', 'pre': 'window.__max();window.__grass(false);', 'post': 'window.__grass(true)'}, 'moss5': {'js': 'window.__front(C.moss[5].g, 1.15, .42, .1)', 'pre': 'window.__max();window.__grass(false);', 'post': 'window.__grass(true)'}, 'mossling-b': {'js': 'window.__front(C.moss[5].g, 1.15, .42, .1)', 'pre': 'window.__max();window.__grass(false);', 'post': 'window.__grass(true)'}}
OFFICIAL = [{'view': 'pillar', 'quality': 'high'}, {'view': 'pillar', 'quality': 'low'}, {'view': 'boathouse-feet', 'quality': 'high'}, {'view': 'boathouse-feet', 'quality': 'low'}, {'view': 'sacks', 'quality': 'high'}, {'view': 'sacks', 'quality': 'low'}, {'view': 'tent', 'quality': 'high'}, {'view': 'tent', 'quality': 'low'}, {'view': 'bridge-roof', 'quality': 'high'}, {'view': 'bridge-roof', 'quality': 'low'}, {'view': 'bridge-vine', 'quality': 'high'}, {'view': 'bridge-vine', 'quality': 'low'}, {'view': 'stones-t0', 'quality': 'high'}, {'view': 'stones-t0', 'quality': 'low'}, {'view': 'stones-t1', 'quality': 'high'}, {'view': 'stones-t1', 'quality': 'low'}, {'view': 'wood', 'quality': 'high'}, {'view': 'wood', 'quality': 'low'}, {'view': 'deck', 'quality': 'high'}, {'view': 'deck', 'quality': 'low'}, {'view': 'garden', 'quality': 'high'}, {'view': 'garden', 'quality': 'low'}, {'view': 'mill-sacks', 'quality': 'high'}, {'view': 'mill-sacks', 'quality': 'low'}, {'view': 'mossling', 'quality': 'high'}, {'view': 'mossling', 'quality': 'low'}, {'view': 'mossling-back', 'quality': 'high'}, {'view': 'mossling-back', 'quality': 'low'}, {'view': 'owl', 'quality': 'high'}, {'view': 'owl', 'quality': 'low'}, {'view': 'cat', 'quality': 'high'}, {'view': 'cat', 'quality': 'low'}, {'view': 'default', 'quality': 'high'}, {'view': 'default', 'quality': 'low'}, {'view': 'tent', 'hour': 18}, {'view': 'owl', 'hour': 22}, {'view': 'default', 'hour': 18}, {'view': 'pillar', 'hour': 21}, {'view': 'default', 'season': 3}, {'view': 'stones-t0', 'season': 3}, {'view': 'tent', 'season': 3}]

def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def pack_to_stage(which):
    module = load_module(ROOT / "blender" / f"pack_{which}.py", f"pack_{which}_stage")
    module.ROOT = STAGE
    return module.main()

def shoot(plan, timeout=560):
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

def ev(js, label="x"):
    return shoot([{"eval": js, "label": label}])

def shot_name(tag, view, quality="high", hour=12, season=None, suffix=""):
    return f"{tag}-{view}{suffix}-{quality}" + ("" if hour == 12 else f"-{hour}h") + ("-winter" if season == 3 else "")

def view_steps(tag, view, quality="high", hour=12, season=None, out_dir=None, pre=None, suffix="", wait=1300):
    spec = VIEWS[view]
    if isinstance(spec, dict):
        where = spec["js"]
        view_pre, post = spec.get("pre"), spec.get("post")
    else:
        where = json.dumps([spec[0], spec[1]])
        view_pre, post = (spec[2] if len(spec) > 2 else None), None
    sea = 3 if season == 3 else 2
    extra = "".join(f"try{{{code}}}catch(e){{console.warn('pre',e)}};" for code in (view_pre, pre) if code)
    setup = "(() => { const D = window.__dao, GA = D.growArt, C = D.crit; D.perf.setQ('%s'); D.W.wxWant = 'clear'; D.W.seaWant = %d; D.setHour(%s); D.anchor = false; %s const v = %s; D.setView(v[0], v[1]); return 1; })()" % (
        quality, sea, hour, extra, where)
    again = "(() => { const D = window.__dao, GA = D.growArt, C = D.crit; D.setHour(%s); %s const v = %s; D.setView(v[0], v[1]); return D.perf.stats.level + ' small ' + D.anim.smallArt.all.map(A => A.l).join('') + ' props ' + D.anim.propArt.all.map(A => A.l).join(''); })()" % (hour, extra, where)
    name = shot_name(tag, view, quality, hour, season, suffix)
    steps = [{"eval": setup, "quiet": True}, {"wait": 7000 if season == 3 else wait}, {"eval": again, "label": name}, {"wait": 600}, {"shot": str((out_dir or P2) / (name + ".jpg"))}]
    if post:
        steps.append({"eval": "(() => { const D = window.__dao, GA = D.growArt, C = D.crit; %s; return 1; })()" % post, "quiet": True})
    return steps

def capture(tag, assets, shots, out_dir=None, turn=0, reload=True):
    plan = []
    if reload:
        url = STAGE_URL + "?pt=" + str(int(time.time())) + "".join(f"&{k}={v}" for k, v in assets.items()) + (f"&turn={turn}" if turn else "")
        plan += [{"eval": RESET_SEASON, "quiet": True}, {"go": url}, {"eval": PREP, "label": "prep"}, {"wait": 8000}]
    for shot in shots:
        plan += view_steps(tag, out_dir=out_dir, **shot)
    plan.append({"eval": "JSON.stringify({log: (window.__log||[]).slice(0,8), sea: window.__dao.W.seaWant})", "label": "console"})
    return shoot(plan)

def brief(result):
    return [r for r in result if not isinstance(r, dict) or "error" in r or "stderr" in r or r.get("eval") == "console" or ("go" in r and not r.get("ready"))]

def label_font(size=26):
    try:
        return ImageFont.truetype("arial.ttf", size)
    except OSError:
        return ImageFont.load_default()

def side_by_side(left_path, right_path, out_path, left_label="before", right_label="after", crop=None, height=None):
    panels = []
    for path, label in ((left_path, left_label), (right_path, right_label)):
        picture = Image.open(path).convert("RGB")
        if crop:
            picture = picture.crop(crop)
        if height:
            picture = picture.resize((round(picture.width * height / picture.height), height), Image.LANCZOS)
        draw = ImageDraw.Draw(picture)
        font = label_font()
        box = draw.textbbox((0, 0), label, font=font)
        draw.rectangle((8, 8, 24 + box[2], 20 + box[3]), fill=(0, 0, 0))
        draw.text((16, 12), label, fill=(255, 255, 255), font=font)
        panels.append(picture)
    gap = 6
    sheet = Image.new("RGB", (panels[0].width + panels[1].width + gap, max(p.height for p in panels)), (20, 20, 20))
    sheet.paste(panels[0], (0, 0))
    sheet.paste(panels[1], (panels[0].width + gap, 0))
    sheet.save(out_path, quality=88)
    return sheet

def measure_plan(assets):
    url = STAGE_URL + "?pt=" + str(int(time.time())) + "".join(f"&{k}={v}" for k, v in assets.items())
    plan = [{"eval": RESET_SEASON, "quiet": True}, {"go": url}, {"eval": PREP, "label": "prep"}, {"wait": 9000}]
    for quality in ("low", "high"):
        setup = "(() => { const D = window.__dao; window.__max(); D.perf.setQ('%s'); D.W.wxWant = 'clear'; D.W.seaWant = 2; D.setHour(12); D.anchor = false; %s return 1; })()" % (quality, WIDE)
        report = "(() => { const D = window.__dao; D.setHour(12); %s const r = D.drawReport(); const pick = {}; for (const o of r.owners) if (['loadSmall','loadProps','loadCritters'].includes(o.name)) pick[o.name] = {draws: o.draws, tris: o.tris, cast: o.cast, castTris: o.castTris}; return JSON.stringify({level: r.level, draws: r.draws, tris: r.tris, cast: r.cast, castTris: r.castTris, frame: r.frame, owners: pick, lod: 'small ' + D.anim.smallArt.all.map(A => A.l).join('') + ' props ' + D.anim.propArt.all.map(A => A.l).join('')}); })()" % WIDE
        plan += [{"eval": setup, "quiet": True}, {"wait": 2500}, {"eval": report, "label": "draw-" + quality}]
    perf = "(async () => { const D = window.__dao; D.setHour(12); %s const r = await D.perfReport(['low','high']); const o = {}; for (const l in r.levels) { const q = r.levels[l]; o[l] = {benchMs: q.benchMs, calls: q.calls, tris: q.tris, gpuFrame: q.gpuFrame, cpuFrame: q.cpuFrame}; } return JSON.stringify(o); })()" % WIDE
    plan += [{"eval": perf, "label": "perf"}, {"eval": "JSON.stringify((window.__log||[]).slice(0,8))", "label": "console"}]
    return plan

def bench_plan(assets, repeats=3):
    url = STAGE_URL + "?pt=" + str(int(time.time())) + "".join(f"&{k}={v}" for k, v in assets.items())
    plan = [{"eval": RESET_SEASON, "quiet": True}, {"go": url}, {"eval": PREP, "label": "prep"}, {"wait": 9000}]
    setup = "(() => { const D = window.__dao; window.__max(); D.W.wxWant = 'clear'; D.W.seaWant = 2; D.setHour(12); D.anchor = false; %s return 1; })()" % WIDE
    perf = "(async () => { const D = window.__dao; D.setHour(12); %s const r = await D.perfReport(['low','high']); const o = {}; for (const l in r.levels) { const q = r.levels[l]; o[l] = {benchMs: q.benchMs, calls: q.calls, tris: q.tris, gpuFrame: q.gpuFrame, cpuFrame: q.cpuFrame}; } return JSON.stringify(o); })()" % WIDE
    plan += [{"eval": setup, "quiet": True}, {"wait": 2500}]
    for _ in range(repeats):
        plan += [{"eval": perf, "label": "perf"}, {"wait": 500}]
    return plan

def load_asset(path, var):
    source = path.read_text(encoding="utf-8")
    start = source.index("=") + 1
    body = source[start:].rstrip().rstrip(";")
    data = json.loads(body)
    blob = gzip.decompress(base64.b64decode(data["bin"]))
    return data, blob

