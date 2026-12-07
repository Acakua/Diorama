# D2: rebuilds dao-coi-nuoc.html as D2 left it from the page of commit 9c8329a (sha256 19ec668c...), by the line edits in d2-edits.json.
#   python production/qa/evidence/D2/tools/apply_d2.py [--write]
# Without --write it only prints the sha256 the result would have. Each edit: {"line": first line in the base (1-based), "old": lines replaced, "new": lines put there}.
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
BASE_SHA = "19ec668c95d9cffa786ab55fc19c622c6c94df034f79525878b743deec62ca28"
base = subprocess.run(["git", "show", "9c8329a:dao-coi-nuoc.html"], capture_output=True, cwd=ROOT, check=True).stdout
assert hashlib.sha256(base).hexdigest() == BASE_SHA, "the base page is not the one D2 started from"
lines = base.decode("utf-8").split("\n")
edits = json.loads((Path(__file__).parent / "d2-edits.json").read_text(encoding="utf-8"))
for e in sorted(edits, key=lambda e: -e["line"]):
    i = e["line"] - 1
    assert lines[i:i + len(e["old"])] == e["old"], f"line {e['line']}: the base does not read as expected"
    lines[i:i + len(e["old"])] = e["new"]
out = "\n".join(lines).encode("utf-8")
print(len(edits), "edits; sha256", hashlib.sha256(out).hexdigest())
if "--write" in sys.argv:
    (ROOT / "dao-coi-nuoc.html").write_bytes(out)
    print("written")
