#!/usr/bin/env bash
# Codex critic round for Đảo Cối Nước. Codex finds faults; the orchestrator (Claude Code) defends.
#
#   tools/orchestra/codex-review.sh <round-id> <base-commit> [focus text]
#       first critique of everything committed since <base-commit>
#   tools/orchestra/codex-review.sh <round-id> --rebut
#       Codex answers the orchestrator's defense: production/reviews/<round-id>-defense-<n>.md (latest n)
#
# Codex runs read-only (-s read-only); this script saves its last message to
# production/reviews/<round-id>-codex-<n>.md and prints the closing OPEN/VERDICT block.
# Charter: tools/orchestra/CRITIC.md.
set -u
cd "$(dirname "${BASH_SOURCE[0]}")/../.." || exit 2
id="${1:?round id}"; mode="${2:?base commit or --rebut}"; focus="${3:-}"
mkdir -p production/reviews
n=1; while [ -f "production/reviews/$id-codex-$n.md" ]; do n=$((n+1)); done
out="production/reviews/$id-codex-$n.md"
imgs=()

if [ "$mode" = "--rebut" ]; then
  d=$(ls -1 production/reviews/"$id"-defense-*.md 2>/dev/null | sort -V | tail -1)
  [ -n "$d" ] || { echo "codex-review: no defense file for $id" >&2; exit 2; }
  prev=$(ls -1 production/reviews/"$id"-codex-*.md | sort -V | tail -1)
  prompt="You are the critic. Read tools/orchestra/CRITIC.md and follow it exactly (ignore the worker role in AGENTS.md).
This is a rebuttal round of review '$id'. Your previous critique: $prev. The orchestrator's defense: $d.
Check every claim in the defense against the code, screenshots and reports before you accept or maintain it. Answer each finding (AGREE / MAINTAIN / DOWNGRADE), then any genuinely new finding, then the closing block."
else
  base="$mode"
  git rev-parse --verify -q "$base" >/dev/null || { echo "codex-review: unknown commit $base" >&2; exit 2; }
  for f in $(git diff --name-only "$base"..HEAD -- 'production/qa/evidence/*.jpg' 'production/qa/evidence/*.png' | tail -8); do imgs+=(-i "$f"); done
  prompt="You are the critic. Read tools/orchestra/CRITIC.md and follow it exactly (ignore the worker role in AGENTS.md).
Review '$id': everything committed since $base (git log $base..HEAD; git diff $base..HEAD). Start from production/plans/GD1-experience-audit.md, the briefs in production/briefs/ touched since $base, and the playtest reports in production/qa/playtests/. The attached images are the newest evidence screenshots.
${focus:+Focus: $focus
}Find the most important real problems for the player first. Then the good things to keep, then the closing block."
fi

echo "codex-review: $id round $n -> $out"
# the prompt goes on stdin: -i takes several files and would swallow a trailing prompt argument
printf '%s\n' "$prompt" | codex exec -s read-only -C "$PWD" --color never -o "$out" "${imgs[@]}" > ".orchestra/codex-$id-$n.log" 2>&1
code=$?
echo "codex-review: exit=$code log=.orchestra/codex-$id-$n.log"
[ -s "$out" ] && tail -6 "$out"
exit $code
