#!/usr/bin/env bash
# J4: other built-in Mission Types (research, plan, documentation): what `next` emits step by step.
# Usage: [SK=...] ./j4-mission-types.sh <label>
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j4 "${1:?label}"
sk "init project (for listing)" -- init --ai claude --non-interactive
sk "mission-type list" -- mission-type list --json
sk "charter mission-type list --include-inactive" -- charter mission-type list --include-inactive
sk "workflow list" -- workflow list
for MT in research plan documentation; do
  note "MISSION TYPE: $MT"
  subrepo "$MT"
  sk "init project" -- init --ai claude --non-interactive
  b1_supply "$MT"
  sk "mission-type show $MT" -- mission-type show "$MT"
  sk "create $MT mission" -- agent mission create "study-$MT" --mission-type "$MT" --json
  M="$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json
s=sys.stdin.read(); d=json.loads(s[s.index("{"):]); print(d["mission_slug"])')"
  sh_ "commit scaffold + spec" "printf '# Spec\n\nFixture question for the $MT mission.\n' > kitty-specs/$M/spec.md; git add -A; git commit -qm 'spec: $MT'"
  sk "next (query mode) at start" -- next --mission "$M" --json
  drive_next "$M" 25
  echo "$MT: DRIVE_END=$DRIVE_END" >> "$OUT/state/drive-end.txt"
  sk "status board" -- agent tasks status --mission "$M"
  sk "accept after terminal" -- accept --mission "$M" --actor "$REV" --mode local --json
  sk "consolidate dry-run after terminal" -- agent mission consolidate --mission "$M" --dry-run
  sk "mission-type close" -- mission-type close --mission "$M"
  sk "lifecycle" -- agent status lifecycle --mission "$M" --json
  sh_ "mission dir listing" "find kitty-specs/$M -type f | sort"
  sh_ "worktrees and branches" "git worktree list; git branch -a"
  snapshot "after-$MT"
done
jend
