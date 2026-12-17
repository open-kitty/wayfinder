#!/usr/bin/env bash
# Operation Event Horizon: the consumer journey, as run on 17 December 2026.
# Needs: spec-kitty-cli 4.0.0rc9 on PATH (bundles spec-kitty-events 11.5.0), git, python3.
# Usage: journey.sh <empty-scratch-dir> <path-to-field-note.mission.yaml>
# Note: `spec-kitty init --ai claude` also writes skills and commands into ~/.claude.
set -u
export NO_COLOR=1 COLUMNS=200 SPEC_KITTY_NO_UPGRADE_CHECK=1
S="$1"; DEF="$(readlink -f "$2")"
r(){ echo; echo "\$ spec-kitty $*"; spec-kitty "$@" 2>&1 | grep -v "charter is not initialized" | cut -c1-700 | tail -"${T:-6}"; echo "[exit ${PIPESTATUS[0]}]"; }
newrepo(){ mkdir -p "$1" && cd "$1" && git init -q -b main && git config user.email lab@example.invalid && git config user.name "Event Horizon Lab" && echo "# $1" > README.md && git add . && git commit -qm init && spec-kitty init --ai claude --non-interactive >/dev/null 2>&1; }
wp(){ mkdir -p "$1/tasks"; cat > "$1/tasks/WP01-item.md" <<'WP'
---
work_package_id: "WP01"
title: "Item"
dependencies: []
planning_base_branch: "main"
merge_target_branch: "main"
branch_strategy: "n/a"
subtasks: []
phase: "one"
assignee: ""
agent: ""
shell_pid: ""
history: []
---

# Work Package Prompt: WP01 - Item
WP
git add -A; git commit -qm "wp01"; }

echo "===== versions"; spec-kitty --version
echo "===== A. positive control: built-in software-dev, incumbent transitions"
newrepo "$S/control"
spec-kitty agent mission create control --mission-type software-dev --topology single_branch --branch-strategy already-confirmed --friendly-name Control --purpose-tldr control --purpose-context control --json >/dev/null 2>&1
M=$(ls kitty-specs | head -1); wp "kitty-specs/$M"
for l in planned claimed in_progress; do r agent status emit WP01 --to $l --actor lab --mission "$M" --json; done
r agent status emit WP01 --to for_review --actor lab --mission "$M" --subtasks-complete --implementation-evidence-present --json
echo; echo "----- incumbent negative control: an edge the incumbent lifecycle does not have"
r agent status emit WP01 --to done --actor lab --mission "$M" --json

echo; echo "===== B. novel Mission Type field-note (definition supplied explicitly; no Charter)"
newrepo "$S/custom"
mkdir -p .kittify/missions/field-note && cp "$DEF" .kittify/missions/field-note/mission.yaml && git add -A && git commit -qm "field-note mission type"
T=9 r mission list
r mission show field-note
T=9 r mission run field-note --mission note-one --json
RUN=$(ls -d .kittify/runtime/runs/*)
echo; echo "----- recorded definition"; grep -n "template_hash\|template_path" "$RUN/state.json"; grep -c . "$RUN/mission_template_frozen.yaml"; grep -n "work_package_lifecycle" "$RUN/mission_template_frozen.yaml"
echo; echo "----- Mission-level progression under the custom step graph"
for i in 1 2 3 4 5; do
  echo; echo "\$ spec-kitty next --agent claude --mission note-one --result success --json"
  spec-kitty next --agent claude --mission note-one --result success --json 2>/dev/null | python3 -c "
import sys,json
t=sys.stdin.read(); d=json.loads(t[t.index('{'):])
print({k:d[k] for k in ('kind','mission_state','action','step_id','reason') if d.get(k)})
p=d.get('prompt_file')
if p: print('prompt:', open(p).read().strip().replace(chr(10),' | ')[:240])"
done
cut -c1-90 "$RUN/run.events.jsonl"
wp kitty-specs/note-one
echo; echo "----- T1: legitimate under field-note, novel state names"
r agent status emit WP01 --to drafted --actor lab --mission note-one --json
r agent status emit WP01 --to fact_checked --actor lab --mission note-one --force --reason "legitimate under field-note" --json
echo; echo "----- N: negative control, illegal under field-note (published is not reachable from the initial state)"
r agent status emit WP01 --to published --actor lab --mission note-one --json
echo; echo "----- T2: legitimate under a no-review lifecycle, incumbent state names (in_progress -> done)"
for l in planned claimed in_progress; do r agent status emit WP01 --to $l --actor lab --mission note-one --json; done
r agent status emit WP01 --to done --actor lab --mission note-one --json
r agent status emit WP01 --to done --actor lab --mission note-one --force --reason "field-note has no review state" --json
tail -1 kitty-specs/note-one/status.events.jsonl
grep -n "force_count\|\"lane\"" kitty-specs/note-one/status.json

echo; echo "===== C. the same forced event, offered to the Events library's wire model (bundled 11.5.0)"
PY="$(dirname "$(readlink -f "$(command -v spec-kitty)")")/python"
"$PY" - <<'PYEOF'
from spec_kitty_events import validate_transition
from spec_kitty_events.status import StatusTransitionPayload
def p(**k):
    base=dict(mission_slug="note-one",wp_id="WP01",actor="lab",execution_mode="direct_repo"); base.update(k)
    try: print(k,"->",validate_transition(StatusTransitionPayload(**base)))
    except Exception as e: print(k,"-> refused:",str(e).replace("\n"," ")[:230])
p(from_lane="planned",to_lane="claimed")
p(from_lane="in_progress",to_lane="done",force=True,reason="field-note has no review state")
p(from_lane="in_progress",to_lane="done",force=True,reason="x",evidence={"review":{"reviewer":"lab","verdict":"approved","reference":"n/a"}})
p(from_lane="genesis",to_lane="drafted")
PYEOF

echo; echo "===== D. EXPERIMENTALLY INTRODUCED: the row Core would write if it honoured field-note, appended by hand"
cp -r "$S/custom" "$S/inject"; cd "$S/inject"
python3 - <<'PYEOF'
import json
row={"actor":{"model":None,"profile":None,"role":"implementer","tool":"lab"},"at":"2026-12-17T15:00:00.000000+00:00","event_id":"01MA27ZZZZZZZZZZZZZZZZZZZ1","evidence":None,"execution_mode":"direct_repo","force":False,"from_lane":"genesis","mission_slug":"note-one","policy_metadata":None,"reason":None,"review_ref":None,"to_lane":"drafted","wp_id":"WP02"}
open("kitty-specs/note-one/status.events.jsonl","a").write(json.dumps(row,sort_keys=True)+"\n")
PYEOF
T=3 r agent status materialize --mission note-one
T=3 r agent tasks status --mission note-one
T=2 r next --mission note-one --json
echo "----- an unrelated, incumbent-legal request for another Work Package in the same Mission"
T=3 r agent status emit WP01 --to planned --actor lab --mission note-one --force --reason "probe" --json
