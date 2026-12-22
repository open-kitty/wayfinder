#!/usr/bin/env bash
# Lead's check: what happens to a Mission without work packages when .kittify/runtime is lost.
# Usage: probe.sh <definition-dir>
set -u
SK=/tmp/claude-0/s/766853066813/scratchpad/crossroads/builds/b1-build/.venv/bin/spec-kitty
DEF="$(cd "$1" && pwd)"; ID="$(basename "$DEF")"
HERE="$(cd "$(dirname "$0")" && pwd)"; WORK="$HERE/work"; OUT="$HERE/transcript.txt"
export HOME="$HERE/home" SPEC_KITTY_NO_UPGRADE_CHECK=1 SPEC_KITTY_NON_INTERACTIVE=1 GIT_TERMINAL_PROMPT=0 NO_COLOR=1 TERM=dumb COLUMNS=200
rm -rf "$WORK" "$HERE/clone" "$HERE/home"; mkdir -p "$WORK" "$HOME"; : > "$OUT"; cd "$WORK"
say(){ printf '\n### %s\n' "$*" | tee -a "$OUT"; }
run(){ printf '\n$ %s\n' "$*" >> "$OUT"; LAST="$(timeout 240 "$@" 2>&1)"; RC=$?; printf '%s\n[exit=%s]\n' "$LAST" "$RC" >> "$OUT"; }
brief(){ printf '%s' "$LAST" | python3 -c 'import sys,json
t=sys.stdin.read()
try: d=json.loads(t[t.find("{"):t.rfind("}")+1])
except Exception: print("  NOT JSON:", t.strip().splitlines()[-1][:300] if t.strip() else "(empty)"); raise SystemExit
print("  ", {k:d.get(k) for k in ("kind","mission_state","step_id","action","error_code","reason") if d.get(k)})' | tee -a "$OUT"; }
git init -q -b main; git config user.email t@example.invalid; git config user.name T
echo x > README.md; git add README.md; git commit -qm init
run $SK init --ai claude --non-interactive --mission-type "$DEF"; git add -A; git commit -qm "init project"
git switch -q -c topic/study
run $SK agent mission create study --mission-type "$ID" --json
FD="$(ls -d kitty-specs/*/ | head -1)"; FD="${FD%/}"; SLUG="$(basename "$FD")"
python3 - "$FD" > "$HERE/steps.tsv" <<'PY'
import sys,glob,yaml
d=yaml.safe_load(open(glob.glob(sys.argv[1]+"/mission-type/*.mission-type.yaml")[0]))
for s in d["steps"]:
    print(s["id"]+"\t"+"|".join(a["path_pattern"] for a in s.get("expected_output_artifacts",[]) if a.get("blocking")))
PY
say "steps declared: $(cut -f1 "$HERE/steps.tsv" | tr '\n' ' ')"
advance(){ run $SK next --agent claude:m:p --mission "$SLUG" --result success --json; printf 'advance:' | tee -a "$OUT"; brief; }
query(){ run $SK next --mission "$SLUG" --json; printf 'query:  ' | tee -a "$OUT"; brief; }
fill(){ ST="$(printf '%s' "$LAST" | python3 -c 'import sys,json
t=sys.stdin.read(); d=json.loads(t[t.find("{"):t.rfind("}")+1]); print(d.get("mission_state") or "")' 2>/dev/null)"
  PATS="$(awk -F'\t' -v s="$ST" '$1==s{print $2}' "$HERE/steps.tsv")"; [ -z "$PATS" ] && return
  IFS='|' read -ra PA <<< "$PATS"; for p in "${PA[@]}"; do q="${p//\*\*/d}"; q="${q//\*/one}"; mkdir -p "$FD/$(dirname "$q")"
    [ -f "$FD/$q" ] || printf '# %s\n\nContent for %s written at step %s on the first pass.\n' "$ST" "$q" "$ST" > "$FD/$q"; done
  git add -A; git commit -qm "step $ST output" >/dev/null; }
say "drive four advancing calls"
for i in 1 2 3 4; do advance; fill; done
query
git add -A; git commit -qm "work so far" >/dev/null 2>&1
say "what is committed and what is ignored"
( git ls-files | grep -c . ; git status --short --ignored | head -8; find .kittify/runtime -type f | sort ) >> "$OUT" 2>&1
git status --short --ignored | head -8
cp -a .kittify/runtime "$HERE/runtime.saved"; rm -rf "$HERE/runtime.saved.d"; 
say "A. fresh clone of the branch (no .kittify/runtime at all): query, then one advancing call"
git clone -q "$WORK" "$HERE/clone" -b topic/study; cd "$HERE/clone"
query; advance; query
say "A. files changed in the clone by that call"
git status --short | head -10 | tee -a "$OUT"; git diff --stat | tail -3 | tee -a "$OUT"
cd "$WORK"
say "B. original repository, run directory removed but the run index kept: query, advance"
RUNS="$(ls -d .kittify/runtime/runs/*/ | head -1)"; mv "$RUNS" "$HERE/run.moved"
query; advance
mv "$HERE/run.moved" "$RUNS"
say "C. original repository, whole .kittify/runtime removed: query, advance, query"
mv .kittify/runtime "$HERE/runtime.moved"
query; advance; query
git status --short | head -10 | tee -a "$OUT"
echo "transcript: $OUT"
