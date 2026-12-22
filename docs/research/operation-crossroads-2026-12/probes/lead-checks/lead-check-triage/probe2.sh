#!/usr/bin/env bash
# Lead's re-run: edit the recorded definition after recording, one kind of edit at a time.
set -u
SK=/tmp/claude-0/s/766853066813/scratchpad/crossroads/builds/b1-build/.venv/bin/spec-kitty
DEF=/tmp/claude-0/s/766853066813/scratchpad/crossroads/post-merge/lane2-scratch/defs/field-survey
HERE="$(cd "$(dirname "$0")" && pwd)"; OUT="$HERE/transcript-definition-edits.txt"
export HOME="$HERE/home2" SPEC_KITTY_NO_UPGRADE_CHECK=1 SPEC_KITTY_NON_INTERACTIVE=1 GIT_TERMINAL_PROMPT=0 NO_COLOR=1 TERM=dumb COLUMNS=200
rm -rf "$HERE/c" "$HERE/home2"; mkdir -p "$HOME" "$HERE/c"; : > "$OUT"; cd "$HERE/c"
say(){ printf '\n### %s\n' "$*" | tee -a "$OUT"; }
run(){ printf '\n$ %s\n' "$*" >> "$OUT"; LAST="$(timeout 240 "$@" 2>&1)"; RC=$?; printf '%s\n[exit=%s]\n' "$LAST" "$RC" >> "$OUT"; }
brief(){ printf '%s' "$LAST" | python3 -c 'import sys,json
t=sys.stdin.read()
try: d=json.loads(t[t.find("{"):t.rfind("}")+1])
except Exception: print("  NOT JSON:", " ".join(t.split())[-400:]); raise SystemExit
print("  ", {k:(str(d.get(k))[:200]) for k in ("kind","mission_state","step_id","error_code","reason","guard_failures","prompt_file") if d.get(k) not in (None,"",[])})
pf=d.get("prompt_file")
if pf:
    try: print("   prompt, first line:", open(pf).read().strip().splitlines()[0][:120])
    except Exception as e: print("   prompt unreadable:", e)' | tee -a "$OUT"; }
adv(){ run $SK next --agent claude:m:p --mission "$SLUG" --result success --json; printf "advance: " | tee -a "$OUT"; brief; }
git init -q -b main; git config user.email t@example.invalid; git config user.name T; echo x > README.md; git add README.md; git commit -qm init
run $SK init --ai claude --non-interactive --mission-type "$DEF"; git add -A; git commit -qm "init project" >/dev/null
run $SK agent mission create study --mission-type field-survey --json
FD="$(ls -d kitty-specs/*/ | head -1)"; FD="${FD%/}"; SLUG="$(basename "$FD")"; Y="$(ls $FD/mission-type/*.mission-type.yaml)"
say "where the digest is recorded"; grep -rn "sha256\|digest" "$FD" --include=*.json --include=*.yaml --include=*.jsonl 2>/dev/null | cut -c1-240 | tee -a "$OUT"
say "the definition as recorded"; python3 -c "
import yaml,sys
for s in yaml.safe_load(open('$Y'))['steps']: print('  ',s['id'],[(a['path_pattern'],a.get('blocking')) for a in s.get('expected_output_artifacts',[])], s.get('prompt_path'))" | tee -a "$OUT"
adv
say "edit 1: change the recorded prompt of step fieldwork, and clear 'blocking' on its output; commit"
P="$FD/mission-type/steps/fieldwork.prompt.md"; printf 'EDITED BY HAND AFTER RECORDING. Do something else entirely.\n' > "$P"
python3 - "$Y" <<'PY'
import sys,yaml
d=yaml.safe_load(open(sys.argv[1]))
for s in d["steps"]:
    if s["id"]=="fieldwork":
        for a in s.get("expected_output_artifacts",[]): a["blocking"]=False
yaml.safe_dump(d,open(sys.argv[1],"w"),sort_keys=False)
PY
git add -A; git commit -qm "hand edit of the recorded definition" >/dev/null
say "write the declared output of design (plan.md), then advance into fieldwork and past it with nothing written for fieldwork"
printf '# Plan\n\nReal content.\n' > "$FD/plan.md"; git add -A; git commit -qm plan >/dev/null
adv; adv; adv; adv
run $SK next --mission "$SLUG" --json; printf 'query:   ' | tee -a "$OUT"; brief
ls "$FD" | tr '\n' ' ' | tee -a "$OUT"; echo | tee -a "$OUT"
run $SK doctor mission-state --audit; printf '%s\n' "$LAST" | tail -5 | cut -c1-300 | tee -a "$OUT"
