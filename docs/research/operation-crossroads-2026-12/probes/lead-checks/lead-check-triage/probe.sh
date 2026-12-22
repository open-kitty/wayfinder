#!/usr/bin/env bash
# Lead's re-runs for the Core triage session, on the build of e7ad884e (editable), isolated HOME.
set -u
SK=/tmp/claude-0/s/766853066813/scratchpad/crossroads/builds/b1-build/.venv/bin/spec-kitty
DEF=/tmp/claude-0/s/766853066813/scratchpad/crossroads/post-merge/lane2-scratch/defs/field-survey
HERE="$(cd "$(dirname "$0")" && pwd)"; OUT="$HERE/transcript.txt"
export HOME="$HERE/home" SPEC_KITTY_NO_UPGRADE_CHECK=1 SPEC_KITTY_NON_INTERACTIVE=1 GIT_TERMINAL_PROMPT=0 NO_COLOR=1 TERM=dumb COLUMNS=200
rm -rf "$HERE/a" "$HERE/b" "$HERE/home"; mkdir -p "$HOME"; : > "$OUT"
say(){ printf '\n### %s\n' "$*" | tee -a "$OUT"; }
run(){ printf '\n$ %s\n' "$*" >> "$OUT"; LAST="$(timeout 240 "$@" 2>&1)"; RC=$?; printf '%s\n[exit=%s]\n' "$LAST" "$RC" >> "$OUT"; }
brief(){ printf '%s' "$LAST" | python3 -c 'import sys,json
t=sys.stdin.read()
try: d=json.loads(t[t.find("{"):t.rfind("}")+1])
except Exception: print("  NOT JSON:", " ".join(t.split())[-400:]); raise SystemExit
keys=("kind","mission_state","step_id","error_code","error","reason","guard_failures","invocation_id","profile_id","profile_verified","action","governance","governance_context","status","ok")
print("  ", {k:(str(d.get(k))[:220]) for k in keys if d.get(k) not in (None,"",[])})' | tee -a "$OUT"; }
newproj(){ mkdir -p "$1"; cd "$1"; git init -q -b main; git config user.email t@example.invalid; git config user.name T; echo x > README.md; git add README.md; git commit -qm init
  run $SK init --ai claude --non-interactive --mission-type "$DEF"; git add -A; git commit -qm "init project" >/dev/null; }

say "A. dispatch in a project whose pointer says on_unavailable: refuse (no Charter service is running)"
newproj "$HERE/a"
mkdir -p .kittify/charter; printf '{"activation_id":"proj","revision":"r1","on_unavailable":"refuse"}\n' > .kittify/charter/charter-service.json
git add -A; git commit -qm "governed pointer, refuse" >/dev/null
run $SK agent mission create study --mission-type field-survey --json; printf 'mission create:' | tee -a "$OUT"; brief
run $SK dispatch "summarise the README" --profile researcher-robbie --json; printf 'dispatch:      ' | tee -a "$OUT"; brief
ls kitty-ops 2>/dev/null | head -3 | tee -a "$OUT"; for f in kitty-ops/*.jsonl; do [ -f "$f" ] && head -c 700 "$f" | tee -a "$OUT"; echo | tee -a "$OUT"; done

say "B. the recorded definition edited after recording (ungoverned project)"
newproj "$HERE/b"
run $SK agent mission create study --mission-type field-survey --json
FD="$(ls -d kitty-specs/*/ | head -1)"; FD="${FD%/}"; SLUG="$(basename "$FD")"; Y="$(ls $FD/mission-type/*.mission-type.yaml)"
echo "recorded digest kept with the Mission:" | tee -a "$OUT"; grep -rn "sha256" "$FD"/meta.json "$FD"/mission-type/*.json 2>/dev/null | cut -c1-200 | tee -a "$OUT"
run $SK next --agent claude:m:p --mission "$SLUG" --result success --json; printf 'advance 1:' | tee -a "$OUT"; brief
python3 - "$Y" <<'PY'
import sys,yaml
d=yaml.safe_load(open(sys.argv[1])); before=[s["id"] for s in d["steps"]]
d["steps"]=[s for s in d["steps"] if s["id"] not in ("design","fieldwork")]
for s in d["steps"]:
    for a in s.get("expected_output_artifacts",[]): a["blocking"]=False
yaml.safe_dump(d,open(sys.argv[1],"w"),sort_keys=False); print("steps before:",before,"after:",[s["id"] for s in d["steps"]],"(all outputs set non-blocking)")
PY
git add -A; git commit -qm "edit the recorded definition by hand" >/dev/null; git show --stat --oneline HEAD | tail -3 | tee -a "$OUT"
for i in 2 3 4; do run $SK next --agent claude:m:p --mission "$SLUG" --result success --json; printf "advance $i:" | tee -a "$OUT"; brief; done
run $SK next --mission "$SLUG" --json; printf 'query:    ' | tee -a "$OUT"; brief
ls "$FD" | tr '\n' ' ' | tee -a "$OUT"; echo | tee -a "$OUT"
