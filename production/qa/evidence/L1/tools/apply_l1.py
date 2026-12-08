# L1: rebuilds dao-coi-nuoc.html as L1 left it from the page of commit 79ad054 (sha256 dd23ee52...), by the line edits in l1-edits.json.
#   python production/qa/evidence/L1/tools/apply_l1.py [--write]
# Without --write it only prints the sha256 the result would have. Each edit: {"line": first line in the base (1-based), "old": lines replaced, "new": lines put there}.
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
BASE_SHA = "dd23ee523677369bc0c0ae526bf3e636b622cb6a82548ecbf68f29e192df0747"
L1_SHA = "b604f9b8336cacca07b6af7e994ea104a73ecdf4c7434b90473b2fc80c51ed60"
base = subprocess.run(["git", "show", "79ad054:dao-coi-nuoc.html"], capture_output=True, cwd=ROOT, check=True).stdout
assert hashlib.sha256(base).hexdigest() == BASE_SHA, "the base page is not the one L1 started from"
lines = base.decode("utf-8").split("\n")
edits = json.loads((Path(__file__).parent / "l1-edits.json").read_text(encoding="utf-8"))
for e in sorted(edits, key=lambda e: -e["line"]):
    i = e["line"] - 1
    assert lines[i:i + len(e["old"])] == e["old"], f"line {e['line']}: the base does not read as expected"
    lines[i:i + len(e["old"])] = e["new"]
out = "\n".join(lines).encode("utf-8")
digest = hashlib.sha256(out).hexdigest()
print(len(edits), "edits; sha256", digest, "(as L1 left it)" if digest == L1_SHA else "(NOT the page L1 left)")
if "--write" in sys.argv:
    (ROOT / "dao-coi-nuoc.html").write_bytes(out)
    print("written")
