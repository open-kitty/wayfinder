#!/usr/bin/env bash
# G1n phase 3 (continues): consolidate was refused MERGE_UNSAFE_PRIMARY_DIRTY because the terminal `next` left
# status.events.jsonl modified and retrospective.yaml + kitty-ops/lifecycle/*.json untracked. Follow the printed remediation (commit), retry.
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jresume g1n "${1:?label}"
M="$(sed 's/MISSION=//' "$OUT/state/mission-slug.txt")"; D="kitty-specs/$M"; NXN=60
note "PHASE 3: what the terminal next left uncommitted, then the remediation"
sh_ "git status + the uncommitted event line (cut)" "git status --short; git diff -- kitty-specs/$M/status.events.jsonl | grep '^+{' | cut -c1-600; head -30 kitty-specs/$M/retrospective.yaml; cat kitty-ops/lifecycle/*.json | cut -c1-600"
sk "consolidate --resume (as the refusal suggests, without committing)" -- consolidate --mission "$M" --resume
sh_ "REMEDIATION by the operator: commit the files next left behind" "git add -A && git commit -qm 'commit files left by terminal next' && git status --short && git log --oneline -1"
sk "consolidate" -- agent mission consolidate --mission "$M"
snapshot p3-after-consolidate
nx "next (query) after consolidate" --mission "$M"
nx "next --result success after consolidate" --agent "$IMPL" --mission "$M" --result success
sk "mission-type close" -- mission-type close --mission "$M"
sk "lifecycle" -- agent status lifecycle --mission "$M" --json
sh_ "final git state" "git status --short; git branch -a; git log --oneline | head -5"
snapshot p3-end
jend
