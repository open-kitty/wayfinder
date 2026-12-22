#!/usr/bin/env bash
# J5b: isolate when a custom-type run on main is refused with OpWriteRefused. Usage: [SK=...] ./j5b-main-opwrite.sh <label>
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j5b "${1:?label}"
DEF='mission:\n  key: field-study\n  name: Field Study\n  version: 0.1.0\nsteps:\n  - id: frame\n    title: Frame\n    agent_profile: researcher-robbie\n  - id: investigate\n    title: Investigate\n    agent_profile: researcher-robbie\n    depends_on: [frame]\n  - id: retrospective\n    title: R\n    depends_on: [investigate]\n'
adv() { for i in 1 2 3 4; do sk "$1 next $i" -- next --agent "$IMPL" --mission "$2" --result success --json; printf '# summary: %s\n' "$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json
s=sys.stdin.read()
try:
    d=json.loads(s[s.index("{"):]); print(d.get("kind"),d.get("step_id"),str(d.get("reason"))[:90])
except Exception: print("UNPARSEABLE")')" >> "$T"; done; }
sk "init" -- init --ai claude --non-interactive
if [ "$B1" = 1 ]; then
  sk "B1 ADAPTATION: supply field-study (B1 format)" -- mission-type add "$JROOT/defs/field-study"
  sh_ "commit" "git add .kittify/mission-types && git commit -qm def"
  # B1 has no `mission-type run <key>` without a recorded Mission; create each one committing to main.
  mk() { sk "B1 ADAPTATION: create $1 (--commit-to-target on main)" -- agent mission create "$1" --mission-type field-study --topology single_branch --commit-to-target --json
         M="$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json
s=sys.stdin.read()
try: print(json.loads(s[s.index("{"):])["mission_slug"])
except Exception: print("NONE")')"; }
else
sh_ "define the type on main (committed)" "mkdir -p .kittify/missions/field-study && printf '$DEF' > .kittify/missions/field-study/mission.yaml && git add -A && git commit -qm def && git status --short"
  mk() { sk "mission-type run $1" -- mission-type run field-study --mission "$1" --json; M="$1"; }
fi
note "V1: run on main, clean tree"
mk v1
adv V1 "$M"
sh_ "state after V1" "git status --short; git ls-files | grep -c kitty-ops; ls kitty-ops 2>&1 | head"
note "V2: second run on main, after V1 left untracked kitty-ops/ and kitty-specs/"
mk v2
adv V2 "$M"
note "V3: commit everything the runs left, then a third run on main"
sh_ "commit leftovers" "git add -A && git commit -qm leftovers 2>&1 | tail -2; git status --short"
mk v3
adv V3 "$M"
note "V4: topic branch run, clean"
sh_ "topic" "git switch -q -c topic/x"
mk v4
adv V4 "$M"
jend
