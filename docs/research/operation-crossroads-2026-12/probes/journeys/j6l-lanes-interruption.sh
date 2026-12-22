#!/usr/bin/env bash
# J6L: interruption and damage in a LANES topology. Usage: [SK=...] ./j6l-lanes-interruption.sh <label>
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j6l "${1:?label}"
sk "init" -- init --ai claude --non-interactive
b1_supply software-dev
sh_ "unprotected integration branch" "git branch develop && git switch -q develop"
sk "create lanes mission on develop" -- agent mission create par --topology lanes --target-branch develop --json
M="$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json
s=sys.stdin.read(); print(json.loads(s[s.index("{"):])["mission_slug"])')"; D="kitty-specs/$M"
printf '# Spec\n\n## Requirements\n- FR-001: a\n- FR-002: b\n- FR-003: c\n\n## Success Criteria\n- SC-001: ok\n' > "$D/spec.md"
sh_ "commit spec" "git add -A && git commit -qm spec"
sk "setup-plan" -- agent mission setup-plan --mission "$M" --json
printf '# Plan\n\n## Summary\nthree\n\n## Technical Context\nPython\n\n## Project Structure\na b c\n' > "$D/plan.md"
mkdir -p "$D/tasks"; printf '# Work Packages\n\n## WP01 a\n- [ ] T001 a\nDependencies: none\n\n## WP02 b\n- [ ] T002 b\nDependencies: none\n\n## WP03 c\n- [ ] T003 c\nDependencies: none\n' > "$D/tasks.md"
for p in "1 a" "2 b" "3 c"; do set -- $p
printf -- '---\nwork_package_id: WP0%s\ntitle: %s module\ndependencies: []\nrequirement_refs:\n- FR-00%s\nsubtasks:\n- T00%s\nauthoritative_surface: %s.py\nexecution_mode: code_change\ncreate_intent:\n- %s.py\nowned_files:\n- %s.py\n---\n# WP0%s\nCreate %s.py.\n' $1 $2 $1 $1 $2 $2 $2 $1 $2 > "$D/tasks/WP0$1-$2-module.md"; done
sh_ "commit" "git add -A && git commit -qm 'plan and tasks'"
sk "finalize-tasks" -- agent mission finalize-tasks --mission "$M" --json
sh_ "record analysis" "printf '# Analysis\n\nok\n' | $SK agent mission record-analysis --mission $M --input-file - --agent $IMPL"
for n in 1 2 3; do sk "implement WP0$n" -- agent action implement WP0$n --agent "$IMPL" --mission "$M"; done
R="$JROOT/work/$J-$LABEL"
sh_ "WP01: uncommitted work in its worktree" "cd $R/.worktrees/$M-lane-a && printf 'def a():\n    return 1\n' > a.py && git status --short"
sh_ "WP02: committed work, then worktree DIRECTORY deleted by hand" "cd $R/.worktrees/$M-lane-b && printf 'def b():\n    return 2\n' > b.py && git add b.py && git commit -qm 'feat(WP02): b' && cd $R && rm -rf .worktrees/$M-lane-b && git worktree list"
sh_ "WP03: committed work, then worktree removed AND lane branch deleted by hand" "cd $R/.worktrees/$M-lane-c && printf 'def c():\n    return 3\n' > c.py && git add c.py && git commit -qm 'feat(WP03): c' && git rev-parse HEAD > /tmp/j6l-c-tip-\$\$ && cd $R && git worktree remove --force .worktrees/$M-lane-c && git branch -D kitty/mission-$M-lane-c; git branch -a; git worktree list; git for-each-ref refs/spec-kitty"
snapshot 01-damaged
note "NEW SESSION"
sk "session-start" -- session-start
sk "next (query)" -- next --mission "$M" --json
sk "status board" -- agent tasks status --mission "$M"
sk "agent status validate" -- agent status validate --mission "$M"
sk "agent status doctor" -- agent status doctor --mission "$M"
sk "doctor (bare)" -- doctor
sk "doctor workspaces" -- doctor workspaces
sk "doctor workspaces --json" -- doctor workspaces --json
sk "doctor coordination" -- doctor coordination --mission "$M"
sk "doctor topology" -- doctor topology
sk "context list" -- context list
sk "agent context resolve WP02" -- agent context resolve --action implement --mission "$M" --wp-id WP02 --agent "$IMPL" --json
run "git worktree list" -- git worktree list
sk "implement WP01 again (uncommitted work present)" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
sh_ "WP01 uncommitted file still there?" "cd $R/.worktrees/$M-lane-a && git status --short"
sk "implement WP02 again (worktree dir gone, branch has commit)" -- agent action implement WP02 --agent "$IMPL" --mission "$M"
run "worktrees after WP02 reclaim" -- git worktree list
sh_ "WP02 commit still reachable in re-allocated worktree?" "cd $R/.worktrees/$M-lane-b 2>&1 && ls && git log --oneline -3"
sk "implement WP03 again (branch deleted)" -- agent action implement WP03 --agent "$IMPL" --mission "$M"
run "worktrees after WP03 attempt" -- git worktree list
sk "doctor workspaces after repairs" -- doctor workspaces
sk "context cleanup" -- context cleanup
sk "doctor coordination --fix" -- doctor coordination --mission "$M" --fix
sh_ "restore WP03 per the printed recipe if one was printed (probe): update-ref lane-tip then retry" "tip=\$(cat /tmp/j6l-c-tip-* | tail -1); git update-ref refs/spec-kitty/lane-tip/kitty/mission-$M-lane-c \$tip; git branch kitty/mission-$M-lane-c \$tip 2>&1; git branch -a"
sk "implement WP03 after restoring branch" -- agent action implement WP03 --agent "$IMPL" --mission "$M"
rm -f /tmp/j6l-c-tip-*
sk "doctor workspaces final" -- doctor workspaces
sk "discard the Mission (teardown): mission-type close --discard --force" -- mission-type close --mission "$M" --discard --force
sh_ "after discard" "git worktree list; git branch -a; git for-each-ref refs/spec-kitty; ls .worktrees 2>&1"
snapshot 02-final
jend
