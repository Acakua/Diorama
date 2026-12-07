# M1: rebuilds dao-coi-nuoc.html as M1 left it from the page of commit 6d577af (sha256 669322b0...), by the line edits in m1-edits.json.
#   python production/qa/evidence/M1/tools/apply_m1.py [--write]
# Without --write it only prints the sha256 the result would have. Each edit: {"line": first line in the base (1-based), "old": lines replaced, "new": lines put there}.
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
BASE_SHA = "669322b04a5e826501eaa319df7be7e588ac33a25a57f34d723985c5acfb8cd1"
M1_SHA = "32460ab1805e2d44ad6ebe05c4e191a68004a04de0135e8575ab0f9ec04c8902"


def build():
    base = subprocess.run(["git", "show", "6d577af:dao-coi-nuoc.html"], capture_output=True, cwd=ROOT, check=True).stdout
    assert hashlib.sha256(base).hexdigest() == BASE_SHA, "the base page is not the one M1 started from"
    lines = base.decode("utf-8").split("\n")
    edits = json.loads((Path(__file__).parent / "m1-edits.json").read_text(encoding="utf-8"))
    for e in sorted(edits, key=lambda e: -e["line"]):
        i = e["line"] - 1
        assert lines[i:i + len(e["old"])] == e["old"], f"line {e['line']}: the base does not read as expected"
        lines[i:i + len(e["old"])] = e["new"]
    return "\n".join(lines).encode("utf-8"), len(edits)


if __name__ == "__main__":
    out, n = build()
    digest = hashlib.sha256(out).hexdigest()
    print(n, "edits; sha256", digest, "(as M1 left it)" if digest == M1_SHA else "(NOT the page M1 left)")
    if "--write" in sys.argv:
        (ROOT / "dao-coi-nuoc.html").write_bytes(out)
        print("written")
