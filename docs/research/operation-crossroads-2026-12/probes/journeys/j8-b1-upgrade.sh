#!/usr/bin/env bash
# J8 on B1, for real: upgrade copies of the RC9 J1 project (Mission finished) and the RC9 J6 project (WP01 in flight).
# Usage: SK=<b1> ./j8-b1-upgrade.sh <label>. Source copies: journeys/keep/{rc9-j1,rc9-j6-inflight} (made before any B1 run).
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j8-b1 "${1:?label}"
DEF="$OP/foundation/missions/software-dev"
[ "$B1" = 1 ] || { note "not a B1 build; nothing to do"; jend; exit 0; }
use() { rm -rf "$JROOT/work/j8-b1-$LABEL-$1"; cp -a "$JROOT/keep/$2" "$JROOT/work/j8-b1-$LABEL-$1"; WORK="$JROOT/work/j8-b1-$LABEL-$1"; cd "$WORK" || exit 99; M="$(ls kitty-specs | head -1)"; note "PROJECT $1: copy of keep/$2; mission $M"; }
history_probe() {
  sk "$1: status board" -- agent tasks status --mission "$M"
  sk "$1: status validate" -- agent status validate --mission "$M"
  sk "$1: lifecycle" -- agent status lifecycle --mission "$M" --json
  sk "$1: next (query)" -- next --mission "$M" --json
  sk "$1: mission-state (machine)" -- orchestrator-api mission-state --mission "$M"
  sk "$1: events tail" -- events tail --mission "$M" --once
  sh_ "$1: checksum of the event log" "sha256sum kitty-specs/$M/status.events.jsonl; wc -l kitty-specs/$M/status.events.jsonl; ls kitty-specs/$M"
}
try_upgrade() {
  sk "$1: upgrade --dry-run" -- upgrade --dry-run
  sk "$1: upgrade --yes" -- upgrade --yes
  sh_ "$1: tree after" "git status --short | head -60; git log --oneline | head -5; ls .kittify"
}
# ---- finished Mission
use done rc9-j1
sh_ "branch and state" "git branch -a; git status --short"
history_probe "BEFORE upgrade"
try_upgrade "finished"
history_probe "AFTER upgrade"
sk "finished: record a definition into a finished Mission (salvage is for unfinished ones)" -- mission-type record "$M" "$DEF"
sk "finished: new Mission after upgrade, no definition supplied" -- agent mission create after1 --json
sk "finished: supply software-dev" -- mission-type add "$DEF"
sh_ "commit" "git add -A && git commit -qm supply"
sk "finished: new Mission after supply" -- agent mission create after2 --json
snapshot done-final
# ---- in-flight Mission
use inflight rc9-j6-inflight
sh_ "branch and state" "git branch -a; git status --short"
history_probe "BEFORE upgrade"
sk "inflight: next --result success on B1 before upgrading" -- next --agent "$IMPL" --mission "$M" --result success --json
sk "inflight: resume WP01 on B1 before upgrading" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
try_upgrade "inflight (on its Mission branch)"
sh_ "commit the uncommitted work and switch to main" "git add -A; git commit -qm 'wip before upgrade'; git switch -q main; git status --short; ls kitty-specs"
try_upgrade "inflight (from main)"
sh_ "back to the mission branch" "git switch -q kitty/mission-$M; git status --short"
sk "inflight: salvage with a wrong definition (field-study)" -- mission-type record "$M" "$JROOT/defs/field-study" --json
sk "inflight: salvage with software-dev" -- mission-type record "$M" "$DEF" --json
sh_ "what record wrote" "find kitty-specs/$M/mission-type -type f | sort; cat kitty-specs/$M/mission-type/provenance.yaml; git status --short"
sk "inflight: record again" -- mission-type record "$M" "$DEF"
sh_ "commit record" "git add -A; git commit -qm record"
try_upgrade "inflight after salvage"
history_probe "AFTER salvage"
sk "inflight: resume WP01 after salvage" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
# The stop wants no unfinished work packages: cancel them (the alternative is to finish them).
sk "inflight: cancel WP01" -- agent tasks move-task WP01 --to canceled --mission "$M" --agent "$IMPL" --note "upgrade probe"
sk "inflight: cancel WP02" -- agent tasks move-task WP02 --to canceled --mission "$M" --agent "$IMPL" --note "upgrade probe"
sh_ "commit" "git add -A; git commit -qm cancel; git switch -q main 2>&1; git merge --no-edit kitty/mission-$M 2>&1 | tail -3; git status --short"
try_upgrade "after canceling every WP"
history_probe "FINAL"
snapshot inflight-final
# ---- the notice's own route: `upgrade --in-flight salvage`, then record, then finish the Mission on B1
use salvage rc9-j6-inflight
sh_ "commit the uncommitted work" "git add -A && git commit -qm 'wip before upgrade'"
sk "salvage: upgrade --yes --in-flight wait" -- upgrade --yes --in-flight wait
sk "salvage: upgrade --yes --in-flight salvage" -- upgrade --yes --in-flight salvage
sk "salvage: next before record" -- next --mission "$M" --json
sk "salvage: record" -- mission-type record "$M" "$DEF"
sh_ "commit record" "git add -A && git commit -qm record"
sk "salvage: resume WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
sk "salvage: mark T001" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "salvage: WP01 for_review" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note ready
sk "salvage: review WP01" -- agent action review WP01 --agent "$REV" --mission "$M"
sk "salvage: approve WP01" -- agent tasks move-task WP01 --to approved --mission "$M" --agent "$REV" --note ok
sk "salvage: implement WP02" -- agent action implement WP02 --agent "$IMPL" --mission "$M"
printf 'from greet import greet\n' > cli.py
sk "salvage: commit WP02" -- safe-commit cli.py -m "feat(WP02): cli" --to-branch "kitty/mission-$M"
sk "salvage: mark T002" -- agent tasks mark-status T002 --wp WP02 --status done --mission "$M" --agent "$IMPL"
sk "salvage: WP02 for_review" -- agent tasks move-task WP02 --to for_review --mission "$M" --agent "$IMPL" --note ready
sk "salvage: review WP02" -- agent action review WP02 --agent "$REV" --mission "$M"
sk "salvage: approve WP02" -- agent tasks move-task WP02 --to approved --mission "$M" --agent "$REV" --note ok
for c in FR-001 FR-002; do sk "salvage: verdict $c" -- agent mission acceptance-verdict --mission "$M" --criterion $c --result pass --verification-method manual --actor "$REV" --evidence reviewed; done
sh_ "contracts none" "python3 - <<PY
import json
p='kitty-specs/$M/meta.json'; d=json.load(open(p)); d['contracts']='none'; d['contracts_rationale']='fixture'
json.dump(d,open(p,'w'),indent=2,sort_keys=True)
PY
git add -A && git commit -qm 'meta: contracts none'"
sk "salvage: accept" -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason fixture --json
sk "salvage: consolidate" -- agent mission consolidate --mission "$M"
history_probe "salvage: end"
snapshot salvage-final
jend
