#!/usr/bin/env bash
# Lead's check: a supplied definition with a step named `publish` that declares no output.
set -u
SK=/tmp/claude-0/s/766853066813/scratchpad/crossroads/builds/b1-build/.venv/bin/spec-kitty
DEF=/tmp/claude-0/s/766853066813/scratchpad/crossroads/journeys/defs/field-study
HERE="$(cd "$(dirname "$0")" && pwd)"; WORK="$HERE/work"; OUT="$HERE/transcript.txt"
export HOME="$HERE/home" SPEC_KITTY_NO_UPGRADE_CHECK=1 SPEC_KITTY_NON_INTERACTIVE=1 GIT_TERMINAL_PROMPT=0 NO_COLOR=1 TERM=dumb COLUMNS=200
rm -rf "$WORK" "$HERE/home"; mkdir -p "$WORK" "$HOME"; : > "$OUT"; cd "$WORK"
run(){ printf '\n$ %s\n' "$*" >> "$OUT"; LAST="$(timeout 240 "$@" 2>&1)"; RC=$?; printf '%s\n[exit=%s]\n' "$LAST" "$RC" >> "$OUT"; }
brief(){ printf '%s' "$LAST" | python3 -c 'import sys,json
t=sys.stdin.read()
try: d=json.loads(t[t.find("{"):t.rfind("}")+1])
except Exception: print("  NOT JSON:", t.strip()[-300:]); raise SystemExit
print("  ", {k:d.get(k) for k in ("kind","mission_state","step_id","error_code","reason","guard_failures") if d.get(k)})' | tee -a "$OUT"; }
git init -q -b main; git config user.email t@example.invalid; git config user.name T
echo x > README.md; git add README.md; git commit -qm init
run $SK init --ai claude --non-interactive --mission-type "$DEF"; git add -A; git commit -qm "init project" >/dev/null
run $SK agent mission create study --mission-type field-study --json
FD="$(ls -d kitty-specs/*/ | head -1)"; FD="${FD%/}"; SLUG="$(basename "$FD")"
echo "### the recorded definition's steps and declared outputs" | tee -a "$OUT"
python3 - "$FD" <<'PY' | tee -a "$OUT"
import sys,glob,yaml
d=yaml.safe_load(open(glob.glob(sys.argv[1]+"/mission-type/*.mission-type.yaml")[0]))
for s in d["steps"]: print("  ", s["id"], [a.get("path_pattern") for a in s.get("expected_output_artifacts",[])])
PY
for i in 1 2 3 4 5; do run $SK next --agent claude:m:p --mission "$SLUG" --result success --json; printf "advance $i:" | tee -a "$OUT"; brief; done
echo "### write and commit release.md, then advance twice more" | tee -a "$OUT"
printf '# Release\n\nReal content.\n' > "$FD/release.md"; git add -A; git commit -qm "release.md" >/dev/null
for i in 6 7; do run $SK next --agent claude:m:p --mission "$SLUG" --result success --json; printf "advance $i:" | tee -a "$OUT"; brief; done
ls "$FD" | tr '\n' ' ' | tee -a "$OUT"
