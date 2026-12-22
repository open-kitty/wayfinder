#!/usr/bin/env bash
# G1n: governed software-dev Mission driven ONLY by `next --agent <a> --mission <slug> --result success` from create onward.
# Phase 1: nothing but `next` plus the "agent" authoring the files a guard names (fixed fixtures, plain git commits).
# Adapted from Crossroads j1b-next-loop-software-dev.sh (which bootstrapped with CLI commands first, then looped next x6).
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit g1n "${1:?label}"
sk "init project" -- init --ai claude --non-interactive
govern
sk "create mission" -- agent mission create greeter --mission-type software-dev --json
M="$(mission_slug_from_last)"; D="kitty-specs/$M"; echo "MISSION=$M" > "$OUT/state/mission-slug.txt"
snapshot 00-created
nx "next (query) right after create" --mission "$M"
note "PHASE 1: next --result success only; the agent authors a fixture only when a guard names a missing file"
last=""; same=0; i=0; did_spec=0; did_plan=0; did_tasks=0
while [ $i -lt 16 ]; do i=$((i+1))
  nx "next advance $i" --agent "$IMPL" --mission "$M" --result success
  lanes_now; snapshot "$(printf 'p1-%02d' $i)"
  g="$(printf '%s' "$NX_SUM" | python3 -c 'import sys,json
try: d=json.loads(sys.stdin.read())
except Exception: print("UNPARSEABLE"); sys.exit()
print(str(d.get("kind"))+"|"+str(d.get("step_id") or d.get("action"))+"|"+str(d.get("wp_id"))+"|"+"; ".join(d.get("guard_failures") or [])+"|"+str(d.get("reason") or ""))')"
  if [ "$g" = "$last" ]; then same=$((same+1)); else same=0; fi
  case "$g" in
    *spec.md*) if [ $did_spec = 0 ]; then did_spec=1; spec_fixture; sh_ "AGENT authors spec.md (fixture) and commits" "git add -A && git commit -qm 'spec: greeter' && git log --oneline -1"; last="$g"; continue; fi;;
    *plan.md*) if [ $did_plan = 0 ]; then did_plan=1; plan_fixture; sh_ "AGENT authors plan.md (fixture) and commits" "git add -A && git commit -qm 'plan: greeter' && git log --oneline -1"; last="$g"; continue; fi;;
    *tasks*|*WP*) if [ $did_tasks = 0 ] && [[ "$g" == *"|"*[Rr]equired* || "$g" == *missing* ]]; then did_tasks=1; tasks_fixture; sh_ "AGENT authors tasks.md + tasks/WP01,WP02 (fixtures) and commits" "git add -A && git commit -qm 'tasks: greeter' && git log --oneline -1"; last="$g"; continue; fi;;
  esac
  last="$g"
  case "$g" in terminal*|UNPARSEABLE*) break;; esac
  if [ $same -ge 2 ]; then note "PHASE 1 STOP: the same decision came back three times in a row: $g"; break; fi
done
echo "phase1-end iteration=$i decision=$g" > "$OUT/state/drive-end.txt"
snapshot p1-end
jend
