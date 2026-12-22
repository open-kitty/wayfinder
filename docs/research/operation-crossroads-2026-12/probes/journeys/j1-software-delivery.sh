#!/usr/bin/env bash
# J1: software-delivery Mission, end to end. Usage: [SK=...] ./j1-software-delivery.sh <label>
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j1 "${1:?label}"
M=""; D=""
note "STEP 1 init (non-interactive, claude surface)"
sk "init project" -- init --ai claude --non-interactive; snapshot 01-after-init
b1_supply software-dev
note "STEP 2 create Mission (software-dev): the 'specify' scaffold"
sk "create mission scaffold" -- agent mission create greeter --mission-type software-dev --json
M="$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json
s=sys.stdin.read(); d=json.loads(s[s.index("{"):]); print(d["mission_slug"])')"; D="kitty-specs/$M"
echo "MISSION=$M" >> "$OUT/state/mission-slug.txt"; snapshot 02-after-create
note "STEP 2b agent authors the spec (fixed fixture)"
cat > "$D/spec.md" <<'X'
# Mission Specification: Greeter

## User Scenarios & Testing
As a user I want a greeting function and a CLI that uses it.

## Requirements
- FR-001: provide greet(name) returning "Hello, <name>!".
- FR-002: provide a CLI wrapper that prints the greeting.

## Success Criteria
- SC-001: greet("World") returns "Hello, World!".
X
sh_ "commit the spec" "git add -A && git commit -qm 'spec: greeter'"
note "STEP 3 plan"
sk "next in query mode before plan exists" -- next --mission "$M" --json
sk "scaffold plan" -- agent mission setup-plan --mission "$M" --json
cat > "$D/plan.md" <<'X'
# Implementation Plan: Greeter

## Summary
Add greet.py with greet(name), then cli.py wrapping it.

## Technical Context
Language: Python 3. No test framework required for this fixture.

## Project Structure
greet.py, cli.py at repository root.
X
sh_ "commit the plan" "git add -A && git commit -qm 'plan: greeter'"
note "STEP 4 tasks: two WPs, WP02 depends on WP01"
mkdir -p "$D/tasks"
cat > "$D/tasks.md" <<'X'
# Work Packages: Greeter

## WP01 - greet function
- [ ] T001 Create greet.py with greet(name)
Dependencies: none

## WP02 - CLI wrapper
- [ ] T002 Create cli.py using greet
Dependencies: WP01
X
cat > "$D/tasks/WP01-greet-function.md" <<'X'
---
work_package_id: WP01
title: greet function
dependencies: []
requirement_refs:
- FR-001
subtasks:
- T001
authoritative_surface: greet.py
execution_mode: code_change
create_intent:
- greet.py
owned_files:
- greet.py
---
# WP01 greet function
Create greet.py containing greet(name) returning "Hello, <name>!".
X
cat > "$D/tasks/WP02-cli-wrapper.md" <<'X'
---
work_package_id: WP02
title: CLI wrapper
dependencies:
- WP01
requirement_refs:
- FR-002
subtasks:
- T002
authoritative_surface: cli.py
execution_mode: code_change
create_intent:
- cli.py
owned_files:
- cli.py
---
# WP02 CLI wrapper
Create cli.py printing greet(sys.argv[1]).
X
sh_ "commit tasks" "git add -A && git commit -qm 'tasks: greeter'"
sk "finalize tasks" -- agent mission finalize-tasks --mission "$M" --json
snapshot 03-after-finalize-tasks
sk "status board" -- agent tasks status --mission "$M"
sk "next (query) after tasks" -- next --mission "$M" --json
sk "agent lifecycle" -- agent status lifecycle --mission "$M" --json
note "STEP 5 implement gate: analysis report is required"
sk "implement WP01 before analysis (expect refusal)" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
sh_ "record analysis" "printf '# Analysis Report\n\nNo inconsistencies found (fixture).\n' | $SK agent mission record-analysis --mission $M --input-file - --agent $IMPL"
sk "next (query) after analysis" -- next --mission "$M" --json
note "STEP 6 WP02 refused while WP01 is not done"
sk "implement WP02 first (expect dependency refusal)" -- agent action implement WP02 --agent "$IMPL" --mission "$M"
note "STEP 7 implement WP01"
sk "claim + start WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
snapshot 04-wp01-in-progress
sk "move-task for_review with no implementation commit (expect refusal)" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note "too early"
printf 'def greet(name):\n    return f"Hello, {name}!"\n' > greet.py
sk "safe-commit the implementation" -- safe-commit greet.py -m "feat(WP01): greet function" --to-branch "kitty/mission-$M"
sk "mark T001 done" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "WP01 -> for_review" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note "Ready"
snapshot 05-wp01-for-review
note "STEP 8 review WP01 by a different identity"
sk "review claim by reviewer (for_review -> in_review)" -- agent action review WP01 --agent "$REV" --mission "$M"
sk "approve WP01" -- agent tasks move-task WP01 --to approved --mission "$M" --agent "$REV" --note "Review passed"
snapshot 06-wp01-approved
sk "status board" -- agent tasks status --mission "$M"
note "STEP 9 WP02 likewise"
sk "claim + start WP02" -- agent action implement WP02 --agent "$IMPL" --mission "$M"
printf 'import sys\nfrom greet import greet\nprint(greet(sys.argv[1]))\n' > cli.py
sk "safe-commit WP02" -- safe-commit cli.py -m "feat(WP02): cli wrapper" --to-branch "kitty/mission-$M"
sk "mark T002 done" -- agent tasks mark-status T002 --wp WP02 --status done --mission "$M" --agent "$IMPL"
sk "WP02 -> for_review" -- agent tasks move-task WP02 --to for_review --mission "$M" --agent "$IMPL" --note "Ready"
sk "review claim WP02" -- agent action review WP02 --agent "$REV" --mission "$M"
sk "approve WP02" -- agent tasks move-task WP02 --to approved --mission "$M" --agent "$REV" --note "Review passed"
snapshot 07-all-wps-approved
sk "next (query) with all WPs approved" -- next --mission "$M" --json
note "STEP 10 accept (refusals first), consolidate (merge), terminal"
sk "accept with WPs only approved, no verdicts (expect refusal)" -- accept --mission "$M" --actor "$REV" --mode local --json
sk "record acceptance verdict FR-001" -- agent mission acceptance-verdict --mission "$M" --criterion FR-001 --result pass --verification-method manual --actor "$REV" --evidence "greet.py reviewed"
sk "record acceptance verdict FR-002" -- agent mission acceptance-verdict --mission "$M" --criterion FR-002 --result pass --verification-method manual --actor "$REV" --evidence "cli.py reviewed"
sk "accept with path-convention waiver only (check what still refuses)" -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason "fixture layout" --json
sh_ "declare contracts none in meta.json" "python3 - <<PY
import json
p='kitty-specs/$M/meta.json'; d=json.load(open(p)); d['contracts']='none'; d['contracts_rationale']='fixture defines no interfaces'
json.dump(d,open(p,'w'),indent=2,sort_keys=True)
PY
git add -A && git commit -qm 'meta: contracts none'"
sk "accept (with waiver) " -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason "fixture layout" --json
snapshot 08-after-accept
sk "consolidate dry-run" -- agent mission consolidate --mission "$M" --dry-run
sk "consolidate" -- agent mission consolidate --mission "$M"
snapshot 09-after-consolidate
sk "review (post-merge mission review)" -- review --mission "$M"
sk "mission-type close (merged mission teardown)" -- mission-type close --mission "$M"
sk "next (query) at terminal" -- next --mission "$M" --json
sk "agent lifecycle at terminal" -- agent status lifecycle --mission "$M" --json
sk "status board at terminal" -- agent tasks status --mission "$M"
sh_ "file landed on main?" "git checkout -q main 2>&1; ls; git log --oneline --all --decorate | head -30"
snapshot 10-final
jend
