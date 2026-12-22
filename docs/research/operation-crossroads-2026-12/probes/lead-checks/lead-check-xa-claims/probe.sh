#!/usr/bin/env bash
# Lead's check of two observations from experiment X-A, on the unmodified build of e7ad884e.
set -u
SK=/tmp/claude-0/s/766853066813/scratchpad/crossroads/builds/b1-build/.venv/bin/spec-kitty
DEF=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-a/supplied/architectural-research
HERE="$(cd "$(dirname "$0")" && pwd)"; OUT="$HERE/transcript.txt"
export HOME="$HERE/home" SPEC_KITTY_NO_UPGRADE_CHECK=1 SPEC_KITTY_NON_INTERACTIVE=1 GIT_TERMINAL_PROMPT=0 NO_COLOR=1 TERM=dumb COLUMNS=200
rm -rf "$HERE/p" "$HERE/home"; mkdir -p "$HOME" "$HERE/p"; : > "$OUT"; cd "$HERE/p"
say(){ printf '\n### %s\n' "$*" | tee -a "$OUT"; }
run(){ printf '\n$ %s\n' "$*" >> "$OUT"; LAST="$(timeout 240 "$@" 2>&1)"; RC=$?; printf '%s\n[exit=%s]\n' "$LAST" "$RC" >> "$OUT"; }
git init -q -b main; git config user.email t@example.invalid; git config user.name T; echo x > README.md; git add README.md; git commit -qm init
ls "$DEF" | tr '\n' ' ' | tee -a "$OUT"; echo | tee -a "$OUT"
run $SK init --ai claude --non-interactive --mission-type "$DEF"; echo "init exit $RC" | tee -a "$OUT"; git add -A; git commit -qm "init project" >/dev/null
say "1. create: what it reports as created, and what exists"
run $SK agent mission create seam --mission-type architectural-research --json
printf '%s' "$LAST" | python3 -c 'import sys,json
t=sys.stdin.read(); d=json.loads(t[t.find("{"):t.rfind("}")+1])
for k in ("result","mission_slug","created_files","plan_guard","next_step","next_command","error_code","error"):
    if k in d: print("  ",k,"=",str(d[k])[:500])' | tee -a "$OUT"
FD="$(ls -d kitty-specs/*/ | head -1)"; FD="${FD%/}"; SLUG="$(basename "$FD")"
echo "  files under $FD:" | tee -a "$OUT"; (cd "$FD" && find . -type f | sort | sed 's/^/    /') | tee -a "$OUT"
echo "  steps declared: $(python3 -c "import yaml,glob;print([s['id'] for s in yaml.safe_load(open(glob.glob('$FD/mission-type/*.mission-type.yaml')[0]))['steps']])")" | tee -a "$OUT"
grep -n "spec.md" "$FD"/*.jsonl 2>/dev/null | cut -c1-300 | tee -a "$OUT"
say "2. drive the four steps, writing each declared output under the Mission directory"
python3 - "$FD" > "$HERE/steps.tsv" <<'PY'
import sys,glob,yaml
d=yaml.safe_load(open(glob.glob(sys.argv[1]+"/mission-type/*.mission-type.yaml")[0]))
for s in d["steps"]:
    print(s["id"]+"\t"+"|".join(a["path_pattern"] for a in s.get("expected_output_artifacts",[]) if a.get("blocking")))
PY
cat "$HERE/steps.tsv" | tee -a "$OUT"
for i in 1 2 3 4 5 6; do
  run $SK next --agent claude:m:p --mission "$SLUG" --result success --json
  K="$(printf '%s' "$LAST" | python3 -c 'import sys,json
t=sys.stdin.read(); d=json.loads(t[t.find("{"):t.rfind("}")+1]); print(d.get("kind"),d.get("mission_state"),d.get("guard_failures") or "")' 2>/dev/null)"; echo "advance $i: $K" | tee -a "$OUT"
  ST="$(echo "$K" | cut -d' ' -f2)"; PATS="$(awk -F'\t' -v s="$ST" '$1==s{print $2}' "$HERE/steps.tsv")"
  [ -n "$PATS" ] && { IFS='|' read -ra PA <<< "$PATS"; for p in "${PA[@]}"; do q="${p//\*\*/d}"; q="${q//\*/one}"; mkdir -p "$FD/$(dirname "$q")"; [ -f "$FD/$q" ] || printf '# %s\n\nReal content for %s.\n' "$ST" "$q" > "$FD/$q"; done; git add -A; git commit -qm "outputs of $ST" >/dev/null; }
  case "$K" in terminal*) break;; esac
done
say "3. accept: where it looks for the declared paths"
run $SK accept --mission "$SLUG" --actor codex:gpt:reviewer-renata --mode local --json
printf '%s' "$LAST" | python3 -c 'import sys,json
t=sys.stdin.read()
try: d=json.loads(t[t.find("{"):t.rfind("}")+1])
except Exception: print(" ".join(t.split())[-900:]); raise SystemExit
print("  error_code:",d.get("error_code")); 
import re
s=json.dumps(d)
for m in sorted(set(re.findall(r"[^\"]*(?:workspace path|path convention|review step|not been merged)[^\"]*",s))): print("  -",m[:300])' | tee -a "$OUT"
echo "  where the files are:" | tee -a "$OUT"; ls -d "$FD"/research research 2>&1 | sed 's/^/    /' | tee -a "$OUT"
