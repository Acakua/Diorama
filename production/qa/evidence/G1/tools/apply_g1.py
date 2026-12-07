# G1: rebuilds dao-coi-nuoc.html as G1 left it, from the page M1 left (built by M1's apply_m1.py from commit 6d577af) and the line edits in g1-edits.json.
#   python production/qa/evidence/G1/tools/apply_g1.py [--write]
# Without --write it only prints the sha256 the result would have.
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
G1_SHA = "dd23ee523677369bc0c0ae526bf3e636b622cb6a82548ecbf68f29e192df0747"
spec = importlib.util.spec_from_file_location("apply_m1", ROOT / "production/qa/evidence/M1/tools/apply_m1.py")
apply_m1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(apply_m1)
base, _ = apply_m1.build()
assert hashlib.sha256(base).hexdigest() == apply_m1.M1_SHA, "M1's page does not build as M1 left it"
lines = base.decode("utf-8").split("\n")
edits = json.loads((Path(__file__).parent / "g1-edits.json").read_text(encoding="utf-8"))
for e in sorted(edits, key=lambda e: -e["line"]):
    i = e["line"] - 1
    assert lines[i:i + len(e["old"])] == e["old"], f"line {e['line']}: the base does not read as expected"
    lines[i:i + len(e["old"])] = e["new"]
out = "\n".join(lines).encode("utf-8")
digest = hashlib.sha256(out).hexdigest()
print(len(edits), "edits; sha256", digest, "(as G1 left it)" if digest == G1_SHA else "(NOT the page G1 left)")
if "--write" in sys.argv:
    (ROOT / "dao-coi-nuoc.html").write_bytes(out)
    print("written")
