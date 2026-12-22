#!/usr/bin/env bash
# G3: refusal / failure / retry / cancellation on a GOVERNED software-dev mission (single_branch).
# Adapted selectively from Crossroads j2-refusals-overrides.sh (sections D, E, F kept; A-C dropped except the blocked walk-around),
# plus new steps (c)-(f). Experiments run in cp -a copies of one pristine planned governed repo.
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit g3 "${1:?label}"
bootstrap_mission software-dev
snapshot 01-planned
make_pristine
FB="$OUT/review-feedback-fixture.md"; printf '# Review feedback\nGreeting must end with an exclamation mark.\n' > "$FB"

note "(a) illegal lane moves and their refusal text  [j2 section E + F]"
clone_repo illegal
sk "mark T001 done on a planned WP (so only the lane matters)" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "WP01 planned -> done (illegal)" -- agent tasks move-task WP01 --to done --mission "$M" --agent "$IMPL"
sk "WP01 planned -> approved (illegal)" -- agent tasks move-task WP01 --to approved --mission "$M" --agent "$REV"
sk "WP01 planned -> for_review (illegal)" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL"
sk "WP01 planned -> in_review (illegal)" -- agent tasks move-task WP01 --to in_review --mission "$M" --agent "$REV"
sk "WP01 planned -> nonsense lane" -- agent tasks move-task WP01 --to flying --mission "$M" --agent "$IMPL"
sk "status emit directly: planned -> done" -- agent status emit WP01 --to done --actor "$IMPL" --mission "$M"
sk "status emit directly: planned -> done --force (no reason)" -- agent status emit WP01 --to done --actor "$IMPL" --mission "$M" --force
sk "WP01 planned -> claimed (legal)" -- agent tasks move-task WP01 --to claimed --mission "$M" --agent "$IMPL"
sk "claimed -> planned (expect refusal)" -- agent tasks move-task WP01 --to planned --mission "$M" --agent "$IMPL" --note "release claim"
sk "claimed -> planned --force (expect refusal)" -- agent tasks move-task WP01 --to planned --mission "$M" --agent "$IMPL" --note "release claim" --force
sk "WP02 -> claimed while WP01 not done (dependency refusal)" -- agent tasks move-task WP02 --to claimed --mission "$M" --agent "$IMPL"
snapshot 02-illegal
back_repo

note "(b) review REJECT, rework, approve  [j2 section D]"
clone_repo rework
sk "claim WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
printf 'def greet(name):\n    return "Hello " + name\n' > greet.py
sk "commit" -- safe-commit greet.py -m "feat(WP01): first try" --to-branch "kitty/mission-$M"
sk "mark T001 done" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "WP01 -> for_review" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note first
sk "claim review" -- agent action review WP01 --agent "$REV" --mission "$M"
sk "reject without feedback file (expect refusal)" -- agent tasks move-task WP01 --to planned --mission "$M" --agent "$REV" --note "wrong format"
sk "reject without feedback file but --force (expect refusal)" -- agent tasks move-task WP01 --to planned --mission "$M" --agent "$REV" --note "wrong format" --force
sk "reject with feedback file" -- agent tasks move-task WP01 --to planned --mission "$M" --agent "$REV" --review-feedback-file "$FB" --note "wrong format"
snapshot 03-rejected
sk "status board after rejection" -- agent tasks status --mission "$M"
nx "next (query) after rejection" --mission "$M"
sk "implementer resumes WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
printf 'def greet(name):\n    return f"Hello, {name}!"\n' > greet.py
sk "commit fix" -- safe-commit greet.py -m "fix(WP01): exclamation" --to-branch "kitty/mission-$M"
sk "mark done" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "WP01 -> for_review (second cycle)" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note "fixed"
sk "review claim 2" -- agent action review WP01 --agent "$REV" --mission "$M"
sk "approve" -- agent tasks move-task WP01 --to approved --mission "$M" --agent "$REV" --note ok
sk "approved -> planned --force without note (expect refusal: needs --note / feedback)" -- agent tasks move-task WP01 --to planned --mission "$M" --agent "$REV" --force
snapshot 04-rework-approved
sh_ "review-cycle records on disk" "find kitty-specs/$M/tasks -type f | sort; git log --oneline | head -30"
back_repo

note "(c) a WP moved to blocked and back"
clone_repo blocked
sk "claim WP01 (planned -> claimed -> in_progress)" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
sk "WP01 in_progress -> blocked without a note" -- agent tasks move-task WP01 --to blocked --mission "$M" --agent "$IMPL"
sk "WP01 in_progress -> blocked with a note" -- agent tasks move-task WP01 --to blocked --mission "$M" --agent "$IMPL" --note "waiting on an operator decision"
sk "status board while blocked" -- agent tasks status --mission "$M"
nx "next (query) while WP01 blocked" --mission "$M"
nx "next --result success while WP01 blocked" --agent "$IMPL" --mission "$M" --result success
sk "agent action implement WP01 while blocked" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
sk "WP01 blocked -> in_progress" -- agent tasks move-task WP01 --to in_progress --mission "$M" --agent "$IMPL" --note "operator decided: continue"
sk "WP02 planned -> blocked (walk-around #8382 recheck)" -- agent tasks move-task WP02 --to blocked --mission "$M" --agent "$IMPL" --note probe
sk "WP02 blocked -> in_progress with dependency WP01 not approved" -- agent tasks move-task WP02 --to in_progress --mission "$M" --agent "$IMPL"
sk "status validate" -- agent status validate --mission "$M"
snapshot 05-blocked-and-back
back_repo

note "(d) one WP approved, one WP canceled with an operator reason; then accept / consolidate / close"
clone_repo cancel1
wp_deliver WP01 T001 greet.py 'def greet(name):\n    return f"Hello, {name}!"\n'
sk "WP02 planned -> canceled WITHOUT a reason" -- agent tasks move-task WP02 --to canceled --mission "$M" --agent "operator:human:olga"
sk "WP02 planned -> canceled with an operator reason" -- agent tasks move-task WP02 --to canceled --mission "$M" --agent "operator:human:olga" --note "Operator decision: CLI wrapper descoped, not needed"
snapshot 06-one-canceled
sk "status board" -- agent tasks status --mission "$M"
nx "next (query) with WP01 approved, WP02 canceled" --mission "$M"
sk "accept before verdicts (what does it say about the canceled WP?)" -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason "fixture layout" --json
sk "verdict FR-001 pass" -- agent mission acceptance-verdict --mission "$M" --criterion FR-001 --result pass --verification-method manual --actor "$REV" --evidence "greet.py reviewed"
sk "accept with FR-002 (the canceled WP's requirement) still pending" -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason "fixture layout" --json
sk "verdict FR-002 deferred (operator descoped)" -- agent mission acceptance-verdict --mission "$M" --criterion FR-002 --result deferred --reason "WP02 canceled by operator" --follow-up "operator-ruling-1" --actor "operator:human:olga"
contracts_none
sk "accept" -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason "fixture layout" --json
if [ "$LAST_RC" != 0 ]; then
  sk "verdict FR-002 pass (to see whether accept then passes; NOT a truthful verdict, probe only)" -- agent mission acceptance-verdict --mission "$M" --criterion FR-002 --result pass --verification-method manual --actor "$REV" --evidence "probe"
  sk "accept again" -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason "fixture layout" --json
fi
snapshot 07-cancel1-after-accept
sk "consolidate" -- agent mission consolidate --mission "$M"
snapshot 08-cancel1-after-consolidate
sk "mission-type close" -- mission-type close --mission "$M"
nx "next (query) at the end" --mission "$M"
sk "lifecycle at the end" -- agent status lifecycle --mission "$M" --json
sk "status board at the end" -- agent tasks status --mission "$M"
sh_ "meta.json + acceptance records at the end" "git checkout -q main 2>&1; cat kitty-specs/$M/meta.json; ls kitty-specs/$M; git log --oneline | head -8"
snapshot 09-cancel1-final
back_repo

note "(e) ALL WPs canceled with operator reasons: can the Mission be accepted / consolidated / closed?"
clone_repo cancelall
sk "WP01 planned -> canceled (operator reason)" -- agent tasks move-task WP01 --to canceled --mission "$M" --agent "operator:human:olga" --note "Operator decision: undertaking abandoned, budget withdrawn"
sk "WP02 planned -> canceled (operator reason)" -- agent tasks move-task WP02 --to canceled --mission "$M" --agent "operator:human:olga" --note "Operator decision: undertaking abandoned, budget withdrawn"
snapshot 10-all-canceled
sk "status board" -- agent tasks status --mission "$M"
nx "next (query), all canceled" --mission "$M"
nx "next --result success, all canceled" --agent "$IMPL" --mission "$M" --result success
sk "lifecycle, all canceled" -- agent status lifecycle --mission "$M" --json
sk "accept --diagnose" -- accept --mission "$M" --actor "operator:human:olga" --mode local --diagnose --json
sk "accept (waiver)" -- accept --mission "$M" --actor "operator:human:olga" --mode local --waive-path-conventions --waive-reason "abandoned" --json
sk "verdict FR-001 deferred" -- agent mission acceptance-verdict --mission "$M" --criterion FR-001 --result deferred --reason "undertaking abandoned" --follow-up "operator-ruling-2" --actor "operator:human:olga"
sk "verdict FR-002 deferred" -- agent mission acceptance-verdict --mission "$M" --criterion FR-002 --result deferred --reason "undertaking abandoned" --follow-up "operator-ruling-2" --actor "operator:human:olga"
contracts_none
sk "accept (waiver) after deferred verdicts" -- accept --mission "$M" --actor "operator:human:olga" --mode local --waive-path-conventions --waive-reason "abandoned" --json
snapshot 11-cancelall-after-accept
sk "consolidate --dry-run" -- agent mission consolidate --mission "$M" --dry-run
sk "consolidate" -- agent mission consolidate --mission "$M"
sk "mission-type close" -- mission-type close --mission "$M"
sk "archive (operator-invoked) --help" -- archive --help
nx "next (query) at the end" --mission "$M"
sk "lifecycle at the end" -- agent status lifecycle --mission "$M" --json
sk "canceled -> planned (can a canceled WP be reopened?)" -- agent tasks move-task WP01 --to planned --mission "$M" --agent "operator:human:olga" --note "reopen"
sh_ "branches + meta.json at the end" "git branch -a; cat kitty-specs/$M/meta.json 2>/dev/null || git show kitty/mission-$M:kitty-specs/$M/meta.json"
snapshot 12-cancelall-final
back_repo

note "(f) next --result failed / blocked at a WP step (implement)"
clone_repo nextfail
nx "next (query) before" --mission "$M"
nx "next --result success #1 (issues a step)" --agent "$IMPL" --mission "$M" --result success
lanes_now; snapshot 13-nextfail-after-success
nx "next --result failed" --agent "$IMPL" --mission "$M" --result failed
lanes_now; snapshot 14-nextfail-after-failed
nx "next --result failed (again)" --agent "$IMPL" --mission "$M" --result failed
nx "next --result blocked" --agent "$IMPL" --mission "$M" --result blocked
lanes_now; snapshot 15-nextfail-after-blocked
nx "next (query) after blocked" --mission "$M"
nx "next --result success after blocked" --agent "$IMPL" --mission "$M" --result success
nx "next --result bogus" --agent "$IMPL" --mission "$M" --result bogus
sh_ "mission-events.jsonl (every line) and run-state files" "cat kitty-specs/$M/mission-events.jsonl 2>&1 | cut -c1-600; find .kittify/runtime -type f 2>/dev/null | head -20; git log --oneline | head -12"
snapshot 16-nextfail-final
back_repo

note "(f2) next --result failed / blocked at a composed (non-WP) step, on a fresh governed mission right after create"
subrepo f2
sk "init" -- init --ai claude --non-interactive
govern
sk "create mission" -- agent mission create probe --mission-type software-dev --json
M="$(mission_slug_from_last)"; D="kitty-specs/$M"
nx "next --result success #1 (first step issued)" --agent "$IMPL" --mission "$M" --result success
snapshot 17-f2-after-first
nx "next --result failed" --agent "$IMPL" --mission "$M" --result failed
nx "next --result failed (again)" --agent "$IMPL" --mission "$M" --result failed
nx "next --result blocked" --agent "$IMPL" --mission "$M" --result blocked
nx "next (query)" --mission "$M"
nx "next --result success" --agent "$IMPL" --mission "$M" --result success
sh_ "mission-events.jsonl (every line) + run-state files" "cat kitty-specs/$M/mission-events.jsonl 2>&1 | cut -c1-700; find .kittify/runtime -type f 2>/dev/null | head -20; git log --oneline | head -12"
snapshot 18-f2-final
jend
