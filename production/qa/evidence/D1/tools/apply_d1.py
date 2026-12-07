# D1: the page edits of this round as exact replacements (old text -> new text), in order; d1-edits.json holds them.
# Dry run from the repo root (changes nothing):  python production/qa/evidence/D1/tools/apply_d1.py
# It takes dao-coi-nuoc.html as commit 4d1d3c8 has it, applies the replacements in memory and prints the sha256 of the result,
# which must be the sha256 named in notes.md. It never writes the page.
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
edits = json.loads((Path(__file__).parent / "d1-edits.json").read_text(encoding="utf-8"))
page = subprocess.run(["git", "show", "4d1d3c8:dao-coi-nuoc.html"], cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8")
for old, new in edits:
    assert page.count(old) == 1, f"expected once, found {page.count(old)}: {old[:80]!r}"
    page = page.replace(old, new)
print(len(edits), "replacements; sha256", hashlib.sha256(page.encode("utf-8")).hexdigest())
