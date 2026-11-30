#!/usr/bin/env bash
# Restores the design references in design/ui-taste.md on a new machine:
# taste-skill and awesome-design-md at their pinned commits in tools/vendor/ (not in git),
# and the taste skill linked for Claude (.claude/skills) and Codex (.agents/skills).
set -eu
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
fetch() { # <dir> <url> <commit>
  [ -d "tools/vendor/$1/.git" ] || git clone -q "$2" "tools/vendor/$1"
  git -C "tools/vendor/$1" fetch -q --depth 1 origin "$3" 2>/dev/null || true
  git -C "tools/vendor/$1" checkout -q "$3"
}
mkdir -p tools/vendor .agents/skills
fetch taste-skill https://github.com/Leonxlnx/taste-skill.git 952435f63acece7d2fcb4b4d3c1786c1c43603e0
fetch awesome-design-md https://github.com/VoltAgent/awesome-design-md.git fcc70284932276d085f01ef9f83edde90b1258cb
for l in .claude/skills/design-taste-frontend .agents/skills/design-taste-frontend; do
  [ -e "$l" ] && continue
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) cmd //c mklink //J "$(cygpath -w "$l")" "$(cygpath -w tools/vendor/taste-skill/skills/taste-skill)" >/dev/null ;;
    *) ln -s "$PWD/tools/vendor/taste-skill/skills/taste-skill" "$l" ;;
  esac
done
echo "design refs ready: tools/vendor/{taste-skill,awesome-design-md}"
