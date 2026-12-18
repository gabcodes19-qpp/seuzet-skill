#!/usr/bin/env bash
# Fast repo smoke test: no network, no installs, no FFmpeg/Node required.
# Run from anywhere: bash tests/smoke_test.sh
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PY="${PYTHON:-python3}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

step() { printf '==> %s\n' "$1"; }

step "Python syntax (py_compile)"
"$PY" - "$TMP" <<'PY'
import py_compile, sys
from pathlib import Path

cache = Path(sys.argv[1])
files = sorted(Path("upgrades").rglob("*.py")) + sorted(Path("tools").glob("*.py"))
if not files:
    raise SystemExit("no Python files found under upgrades/ or tools/")
for f in files:
    py_compile.compile(str(f), cfile=str(cache / (str(f).replace("/", "_") + "c")), doraise=True)
print(f"  compiled {len(files)} Python files")
PY

step "AbsentMotion Alight XML builder demo"
"$PY" upgrades/absentmotion/absproj_builder.py --demo --check

step "Shell syntax (bash -n)"
while IFS= read -r f; do
    bash -n "$f"
    echo "  ok $f"
done < <(find . \( -path './.git' -o -path './modules' \) -prune -o -type f -name '*.sh' -print | sort)

step "JSON parse"
"$PY" - <<'PY'
import json

for name in ("INDEX.json", "MERGE_MANIFEST.json"):
    with open(name, encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict):
        raise SystemExit(f"{name}: expected a JSON object")
    print(f"  ok {name}")
PY

step "SVG XML validity"
"$PY" - <<'PY'
import glob
import xml.etree.ElementTree as ET

files = sorted(glob.glob("assets/**/*.svg", recursive=True))
if not files:
    raise SystemExit("no SVG files found under assets/")
for f in files:
    root = ET.parse(f).getroot()
    if root.tag.rsplit("}", 1)[-1] != "svg":
        raise SystemExit(f"{f}: root element is not <svg>")
    if not root.get("viewBox") or not root.get("width") or not root.get("height"):
        raise SystemExit(f"{f}: missing width/height/viewBox")
    print(f"  ok {f} ({root.get('width')}x{root.get('height')})")
PY

step "Sub-indexes match INDEX.json"
"$PY" tools/build_subindexes.py --check

step "Relative links in README.md and indexes/*.md"
"$PY" - <<'PY'
import re
from pathlib import Path

files = [Path("README.md"), *sorted(Path("indexes").glob("*.md"))]
files = [f for f in files if f.is_file()]
pattern = re.compile(r'!\[[^\]]*\]\(([^)]+)\)|\[[^\]]*\]\(([^)]+)\)|src="([^"]+)"')
broken = []
checked = 0
for f in files:
    text = f.read_text(encoding="utf-8")
    for m in pattern.finditer(text):
        target = next(g for g in m.groups() if g).strip()
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        if not (f.parent / target).resolve().exists():
            broken.append(f"{f}: {target}")
        checked += 1
if broken:
    print("broken relative links:")
    for item in broken:
        print("  " + item)
    raise SystemExit(1)
print(f"  ok {checked} relative links in {len(files)} files")
PY

echo "Smoke test passed."
