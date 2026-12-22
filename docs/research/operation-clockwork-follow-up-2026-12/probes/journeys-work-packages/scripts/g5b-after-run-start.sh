#!/usr/bin/env bash
# G5b (continues the G5 transcript): the same integrity question AFTER a run has started. G4 showed that the first advancing `next`
# writes .kittify/runtime/runs/<id>/mission_template_frozen.yaml and state.json (template_hash, template_path "...mission-type#<sha256>").
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jresume g5 "${1:?label}"
M="$(ls kitty-specs | head -1)"; D="kitty-specs/$M"; MT="$D/mission-type"; NXN=40
startrun() { nx "[$1] next --result success #1 (starts the run, issues discovery)" --agent "$IMPL" --mission "$M" --result success
  sh_ "[$1] run state after the first advancing next" "ls .kittify/runtime/runs/*/; python3 -c \"import json,glob;d=json.load(open(glob.glob('.kittify/runtime/runs/*/state.json')[0]));print({k:d.get(k) for k in ('template_hash','template_path','issued_step_id','completed_steps')})\"; sha256sum .kittify/runtime/runs/*/mission_template_frozen.yaml | cut -c1-64"; }
note "G5b-1: run started, THEN the recorded specify prompt is edited (committed)"
clone_repo b1-prompt-after-start; startrun b1
sh_ "edit steps/specify.prompt.md and commit" "sed -i '1i TRIAL-EDIT-MARKER-AFTER-START' $MT/steps/specify.prompt.md && git add -A && git commit -qm 'edit specify prompt after run start' && git log --oneline -1"
nx "[b1] next --result success #2 (issues specify)" --agent "$IMPL" --mission "$M" --result success
sh_ "[b1] does the issued specify prompt carry the marker? is the frozen template changed?" "grep -c 'TRIAL-EDIT-MARKER-AFTER-START' '$NX_PROMPT'; grep -c 'TRIAL-EDIT-MARKER-AFTER-START' .kittify/runtime/runs/*/mission_template_frozen.yaml; sha256sum .kittify/runtime/runs/*/mission_template_frozen.yaml | cut -c1-64"
back_repo
note "G5b-2: run started, THEN provenance.yaml sha256 is replaced by zeros (committed)"
clone_repo b2-provenance-zero; startrun b2
sh_ "zero the sha256 in provenance.yaml and commit" "sed -i 's/^sha256: .*/sha256: 0000000000000000000000000000000000000000000000000000000000000000/' $MT/provenance.yaml && cat $MT/provenance.yaml && git add -A && git commit -qm 'zero provenance sha' && git log --oneline -1"
nx "[b2] next (query)" --mission "$M"
nx "[b2] next --result success #2" --agent "$IMPL" --mission "$M" --result success
sk "[b2] status board" -- agent tasks status --mission "$M"
sk "[b2] accept --diagnose (does accept read the recorded definition?)" -- accept --mission "$M" --mode local --diagnose --json
back_repo
note "G5b-3: run started, THEN the tasks step is deleted from the recorded definition yaml (committed)"
clone_repo b3-delstep-after-start; startrun b3
sh_ "delete the 'plan' step header lines from the definition and commit" "python3 - $MT/software-dev.mission-type.yaml <<'PY'
import sys
p=sys.argv[1]; s=open(p).read(); a=s.index('- id: plan\n'); b=s.index('- id: tasks\n'); open(p,'w').write(s[:a]+s[b:]); print('removed chars',b-a)
PY
grep -n '^- id:' $MT/software-dev.mission-type.yaml; git add -A && git commit -qm 'delete plan step after run start' && git log --oneline -1"
nx "[b3] next --result success #2" --agent "$IMPL" --mission "$M" --result success
nx "[b3] next --result success #3 (plan, or skipped to tasks?)" --agent "$IMPL" --mission "$M" --result success
sh_ "[b3] frozen template step ids" "grep -n '^  id:\|^- id:\|  id: ' .kittify/runtime/runs/*/mission_template_frozen.yaml | head -20"
back_repo
note "G5b-4: the whole recorded definition directory is removed (committed), no run started"
clone_repo b4-no-definition
sh_ "git rm -r the recorded mission-type directory" "git rm -rq $MT && git commit -qm 'remove recorded definition' && git log --oneline -1"
nx "[b4] next (query)" --mission "$M"
nx "[b4] next --result success" --agent "$IMPL" --mission "$M" --result success
sk "[b4] status board" -- agent tasks status --mission "$M"
back_repo
jend
