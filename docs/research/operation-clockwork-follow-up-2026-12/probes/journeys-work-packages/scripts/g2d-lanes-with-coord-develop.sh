#!/usr/bin/env bash
# G2d (CLOCKWORK variant of J1L): topology lanes_with_coord with target develop (coordination branch), no overlap.
# J1L: software delivery in a LANES topology: 3 WPs, WP01 and WP02 parallel, WP03 depends on both; one conflict.
# Usage: [SK=...] [J1L_CONFLICT=0|1] ./j1l-lanes-delivery.sh <label>   (default 1: WP01 and WP02 edit the same line of shared.txt; 0: no overlap).
# Use label j1l-style names freely; run with J1L_CONFLICT=0 under a different label (e.g. rc9-clean).
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j1l "${1:?label}"; CONFLICT="${J1L_CONFLICT:-1}"; note "J1L_CONFLICT=$CONFLICT"
echo "shared line" > shared.txt; git add shared.txt; git commit -qm "shared file"
sk "init" -- init --ai claude --non-interactive
b1_supply software-dev
note "A. what makes lanes possible: explicit --topology lanes on the protected primary branch main"
sk "create --topology lanes on main (expect LANES_PROTECTED_TARGET_REFUSED)" -- agent mission create refuse --topology lanes --json
note "G2d: unprotected develop branch AND --topology lanes_with_coord (second attempt; G2c on protected main stopped at finalize-tasks)"
sh_ "unprotected integration branch develop" "git branch develop && git switch -q develop"
sk "create --topology lanes_with_coord --target-branch develop" -- agent mission create par --topology lanes_with_coord --target-branch develop --json
M="$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json
s=sys.stdin.read(); print(json.loads(s[s.index("{"):])["mission_slug"])')"; D="kitty-specs/$M"
coordstate() { sh_ "COORD: branches, worktrees, where the event log lives ($1)" "git branch -a; git worktree list; for b in \$(git for-each-ref --format='%(refname:short)' refs/heads | grep -i -e coord -e mission); do echo \"-- \$b: \$(git show \$b:kitty-specs/$M/status.events.jsonl 2>/dev/null | wc -l) event lines; meta coordination keys: \$(git show \$b:kitty-specs/$M/meta.json 2>/dev/null | grep -i -e coord -e topology | tr -d '\\n' | cut -c1-200)\"; done; echo \"-- working tree: \$(cat kitty-specs/$M/status.events.jsonl 2>/dev/null | wc -l) event lines\"; find .kittify -maxdepth 2 -iname '*coord*' | head"; }
snapshot 01-created
coordstate after-create
cat > "$D/spec.md" <<'X'
# Mission Specification: Parallel greeter

## Requirements
- FR-001: a.py provides a().
- FR-002: b.py provides b().
- FR-003: c.py provides c() using a() and b().

## Success Criteria
- SC-001: c() returns a() + b().
X
sh_ "commit spec" "git add -A && git commit -qm 'spec'"
sk "setup-plan" -- agent mission setup-plan --mission "$M" --json
printf '# Implementation Plan\n\n## Summary\nThree modules.\n\n## Technical Context\nPython 3.\n\n## Project Structure\na.py b.py c.py\n' > "$D/plan.md"
mkdir -p "$D/tasks"
printf '# Work Packages\n\n## WP01 a\n- [ ] T001 a.py\nDependencies: none\n\n## WP02 b\n- [ ] T002 b.py\nDependencies: none\n\n## WP03 c\n- [ ] T003 c.py\nDependencies: WP01, WP02\n' > "$D/tasks.md"
for n in 1 2; do l=$([ $n = 1 ] && echo a || echo b)
printf -- '---\nwork_package_id: WP0%s\ntitle: %s module\ndependencies: []\nrequirement_refs:\n- FR-00%s\nsubtasks:\n- T00%s\nauthoritative_surface: %s.py\nexecution_mode: code_change\ncreate_intent:\n- %s.py\nowned_files:\n- %s.py\n---\n# WP0%s\nCreate %s.py.\n' $n $l $n $n $l $l $l $n $l > "$D/tasks/WP0$n-$l-module.md"; done
printf -- '---\nwork_package_id: WP03\ntitle: c module\ndependencies:\n- WP01\n- WP02\nrequirement_refs:\n- FR-003\nsubtasks:\n- T003\nauthoritative_surface: c.py\nexecution_mode: code_change\ncreate_intent:\n- c.py\nowned_files:\n- c.py\n---\n# WP03\nCreate c.py.\n' > "$D/tasks/WP03-c-module.md"
sh_ "commit plan+tasks" "git add -A && git commit -qm 'plan and tasks'"
sk "finalize-tasks" -- agent mission finalize-tasks --mission "$M" --json
sh_ "lanes.json" "cat $D/lanes.json"
snapshot 02-finalized
coordstate after-finalize
sh_ "record analysis" "printf '# Analysis\n\nok (fixture)\n' | $SK agent mission record-analysis --mission $M --input-file - --agent $IMPL"
sk "status board" -- agent tasks status --mission "$M"
note "B. implement the two parallel WPs in their own worktrees"
sk "implement WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
sk "implement WP02 (parallel)" -- agent action implement WP02 --agent "$IMPL" --mission "$M"
snapshot 03-both-claimed
coordstate both-claimed
sh_ "worktrees/branches" "git worktree list; git branch -a"
W1="$(git worktree list --porcelain | awk '/^worktree /{p=$2} /^branch .*lane/{print p}' | sed -n 1p)"
W2="$(git worktree list --porcelain | awk '/^worktree /{p=$2} /^branch .*lane/{print p}' | sed -n 2p)"
echo "W1=$W1 W2=$W2" >> "$OUT/state/worktrees.txt"
sk "implement WP03 before deps (expect refusal)" -- agent action implement WP03 --agent "$IMPL" --mission "$M"
note "WP01 in its worktree (edits shared.txt line 1 AND creates a.py)"
sh_ "WP01 work" "cd '$W1' && printf 'def a():\n    return 1\n' > a.py && { [ '$CONFLICT' = 1 ] && echo 'line from WP01' > shared.txt; true; } && git add -A && git commit -qm 'feat(WP01): a'; git log --oneline | head -3; git status --short"
note "WP02 in its worktree (edits the SAME line of shared.txt)"
sh_ "WP02 work" "cd '$W2' && printf 'def b():\n    return 2\n' > b.py && { [ '$CONFLICT' = 1 ] && echo 'line from WP02' > shared.txt; true; } && git add -A && git commit -qm 'feat(WP02): b'; git log --oneline | head -3; git status --short"
sk "mark T001" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "mark T002" -- agent tasks mark-status T002 --wp WP02 --status done --mission "$M" --agent "$IMPL"
sk "WP01 -> for_review" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note Ready
sk "WP02 -> for_review" -- agent tasks move-task WP02 --to for_review --mission "$M" --agent "$IMPL" --note Ready
snapshot 04-for-review
sk "review WP01" -- agent action review WP01 --agent "$REV" --mission "$M"
sk "approve WP01" -- agent tasks move-task WP01 --to approved --mission "$M" --agent "$REV" --note ok
sk "review WP02" -- agent action review WP02 --agent "$REV" --mission "$M"
sk "approve WP02" -- agent tasks move-task WP02 --to approved --mission "$M" --agent "$REV" --note ok
snapshot 05-approved
note "C. dependent WP03"
sk "implement WP03" -- agent action implement WP03 --agent "$IMPL" --mission "$M"
if [ "$LAST_RC" != 0 ]; then
  note "WP03 allocation refused (dependency-lane auto-merge conflict). Follow the printed remedy: merge the dependency lanes by hand in lane-c's worktree, resolve, commit, re-run implement."
  W3="$JROOT/work/$J-$LABEL/.worktrees/$M-lane-c"
  sh_ "hand-merge lane-a (clean)" "cd '$W3' && git merge --no-edit kitty/mission-$M-lane-a 2>&1 | tail -3"
  sh_ "hand-merge lane-b (conflicts on shared.txt)" "cd '$W3' && git merge --no-edit kitty/mission-$M-lane-b 2>&1 | tail -4; git status --short"
  sh_ "resolve: both edits kept as two lines, commit" "cd '$W3' && printf 'line from WP01\nline from WP02\n' > shared.txt && git add shared.txt && git commit -qm 'merge lane-b into lane-c (resolved)' && git log --oneline -3"
  sk "re-run implement WP03" -- agent action implement WP03 --agent "$IMPL" --mission "$M"
fi
sh_ "worktrees/branches" "git worktree list; git branch -a"
W3="$(git worktree list --porcelain | awk '/^worktree /{p=$2} /^branch .*lane/{print p}' | tail -1)"
echo "W3=$W3" >> "$OUT/state/worktrees.txt"
sh_ "WP03 sees WP01/WP02 work? " "cd '$W3' && ls && cat shared.txt && git log --oneline | head -6"
sh_ "WP03 work" "cd '$W3' && printf 'from a import a\nfrom b import b\ndef c():\n    return a()+b()\n' > c.py && git add c.py && git commit -qm 'feat(WP03): c'; git status --short"
sk "mark T003" -- agent tasks mark-status T003 --wp WP03 --status done --mission "$M" --agent "$IMPL"
sk "WP03 -> for_review" -- agent tasks move-task WP03 --to for_review --mission "$M" --agent "$IMPL" --note Ready
sk "review WP03" -- agent action review WP03 --agent "$REV" --mission "$M"
sk "approve WP03" -- agent tasks move-task WP03 --to approved --mission "$M" --agent "$REV" --note ok
snapshot 06-all-approved
coordstate all-approved
note "D. accept and consolidate (the shared.txt conflict surfaces here or at WP03 setup)"
for c in FR-001 FR-002 FR-003; do sk "verdict $c" -- agent mission acceptance-verdict --mission "$M" --criterion $c --result pass --verification-method manual --actor "$REV" --evidence reviewed; done
sh_ "contracts none" "python3 - <<PY
import json
p='$D/meta.json'; d=json.load(open(p)); d['contracts']='none'; d['contracts_rationale']='fixture'
json.dump(d,open(p,'w'),indent=2,sort_keys=True)
PY
git add -A && git commit -qm 'meta: contracts none' 2>&1 | tail -2"
sk "accept" -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason fixture --json
snapshot 07-accepted
coordstate accepted
sk "consolidate dry-run" -- agent mission consolidate --mission "$M" --dry-run
sk "consolidate" -- agent mission consolidate --mission "$M"
sh_ "state after first consolidate attempt" "git status --short; git worktree list; git branch -a; git log --oneline -5"
snapshot 08-after-consolidate
coordstate after-consolidate
sk "mission-type close" -- mission-type close --mission "$M"
sk "doctor coordination" -- doctor coordination --mission "$M"
coordstate after-close
sk "consolidate --resume" -- consolidate --mission "$M" --resume
sk "consolidate --abort" -- consolidate --mission "$M" --abort
snapshot 09-after-resume-abort
jend
