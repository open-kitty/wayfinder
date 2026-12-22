#!/usr/bin/env bash
# J2: lifecycle refusals and overrides on the J1 shape. Usage: [SK=...] ./j2-refusals-overrides.sh <label>
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j2 "${1:?label}"
bootstrap_mission software-dev
snapshot 01-planned
make_pristine
note "A. dependency refusal: WP02 depends on WP01 (planned)"
sk "WP02 -> claimed (expect refusal)" -- agent tasks move-task WP02 --to claimed --mission "$M" --agent "$IMPL"
sk "WP02 -> in_progress (expect refusal)" -- agent tasks move-task WP02 --to in_progress --mission "$M" --agent "$IMPL"
sk "action implement WP02 (expect refusal)" -- agent action implement WP02 --agent "$IMPL" --mission "$M"
sk "orchestrator-api start-implementation WP02 (same refusal via machine API?)" -- orchestrator-api start-implementation --mission "$M" --wp WP02 --actor "$IMPL" --policy "$POLICY"
note "B. the blocked walk-around (Core issue #8382): planned -> blocked -> in_progress, no --force"
clone_repo walkaround
sk "WP02 planned -> blocked" -- agent tasks move-task WP02 --to blocked --mission "$M" --agent "$IMPL" --note probe
sk "WP02 blocked -> in_progress (dependency WP01 still planned)" -- agent tasks move-task WP02 --to in_progress --mission "$M" --agent "$IMPL"
sk "validate-workflow WP02" -- agent tasks validate-workflow WP02 --mission "$M" --json
sk "status validate" -- agent status validate --mission "$M"
sk "status board: WP01 planned, WP02 in_progress" -- agent tasks status --mission "$M"
sk "WP02 -> for_review with no commit (expect refusal)" -- agent tasks move-task WP02 --to for_review --mission "$M" --agent "$IMPL"
snapshot 02-walkaround
back_repo
note "C. review gate: unchecked subtasks first, then the implementation-commit gate, then --force"
clone_repo gates
sk "claim WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
sk "WP01 -> for_review, subtask unchecked (expect refusal)" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note early
sk "mark T001 done with nothing committed" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "WP01 -> for_review, no implementation commit (expect refusal)" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note early
sk "WP01 -> for_review --force without reason" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --force
snapshot 03-forced-no-reason
back_repo
clone_repo forcereason
sk "claim WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
sk "mark T001 done" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "WP01 -> for_review --force with reason" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --force --note "forced: journey probe, no commit"
snapshot 03b-forced-with-reason
sh_ "how the forced event is recorded" "grep -h '\"force\": true' kitty-specs/$M/status.events.jsonl | python3 -c 'import sys,json; [print(json.dumps(json.loads(l),indent=1,sort_keys=True)) for l in sys.stdin]'"
sk "status validate after force" -- agent status validate --mission "$M"
sh_ "status.json force_count" "python3 -c \"import json;d=json.load(open('kitty-specs/$M/status.json'));print({k:(v.get('lane'),v.get('force_count')) for k,v in d['work_packages'].items()})\""
back_repo
note "D. rework: review rejects, back to implementation"
clone_repo rework
sk "claim WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
printf 'def greet(name):\n    return "Hello " + name\n' > greet.py
sk "commit" -- safe-commit greet.py -m "feat(WP01): first try" --to-branch "kitty/mission-$M"
sk "mark T001 done" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "WP01 -> for_review" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note first
sk "claim review" -- agent action review WP01 --agent "$REV" --mission "$M"
sk "reject without feedback file (expect refusal)" -- agent tasks move-task WP01 --to planned --mission "$M" --agent "$REV" --note "wrong format"
printf '# Review feedback\nGreeting must end with an exclamation mark.\n' > /tmp/j2-feedback-$$.md
sk "reject with feedback file" -- agent tasks move-task WP01 --to planned --mission "$M" --agent "$REV" --review-feedback-file /tmp/j2-feedback-$$.md --note "wrong format"
snapshot 04-rejected
sk "status board after rejection" -- agent tasks status --mission "$M"
sk "implementer resumes WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
printf 'def greet(name):\n    return f"Hello, {name}!"\n' > greet.py
sk "commit fix" -- safe-commit greet.py -m "fix(WP01): exclamation" --to-branch "kitty/mission-$M"
sk "mark done" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "WP01 -> for_review (second cycle)" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note "fixed"
sk "review claim 2" -- agent action review WP01 --agent "$REV" --mission "$M"
sk "approve" -- agent tasks move-task WP01 --to approved --mission "$M" --agent "$REV" --note ok
snapshot 05-rework-approved
rm -f /tmp/j2-feedback-$$.md
back_repo
note "E. illegal moves"
clone_repo illegal
sk "mark T001 done on a planned WP (so only the lane matters)" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "WP01 planned -> done (illegal)" -- agent tasks move-task WP01 --to done --mission "$M" --agent "$IMPL"
sk "WP01 planned -> approved (illegal)" -- agent tasks move-task WP01 --to approved --mission "$M" --agent "$REV"
sk "WP01 planned -> for_review (illegal)" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL"
sk "WP01 planned -> nonsense lane" -- agent tasks move-task WP01 --to flying --mission "$M" --agent "$IMPL"
sk "status emit directly: planned -> done" -- agent status emit WP01 --to done --actor "$IMPL" --mission "$M"
back_repo
note "F. doctor stale-claim advice vs the state machine"
clone_repo staleclaim
sk "WP01 planned -> claimed" -- agent tasks move-task WP01 --to claimed --mission "$M" --agent "$IMPL"
sk "doctor with claimed-threshold -1 days (so a fresh claim counts as stale)" -- agent status doctor --mission "$M" --stale-claimed-days -1
sk "follow the advice: claimed -> planned (expect refusal)" -- agent tasks move-task WP01 --to planned --mission "$M" --agent "$IMPL" --note "release claim"
sk "follow the advice with --force" -- agent tasks move-task WP01 --to planned --mission "$M" --agent "$IMPL" --note "release claim" --force
sk "the other advice: claimed -> in_progress" -- agent tasks move-task WP01 --to in_progress --mission "$M" --agent "$IMPL"
snapshot 06-stale
back_repo
jend
