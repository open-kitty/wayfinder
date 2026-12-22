#!/usr/bin/env bash
# G3x (continues the G3 transcript). Corrections and follow-ups after reading the first G3 pass:
#  - SCRIPT DEFECT in G3 (c) and (d): I expected `--to blocked` / `--to canceled` WITHOUT a note to be refused; both were accepted,
#    so my following "with a reason" command hit blocked->blocked / canceled->canceled and the operator reason was never recorded in (d).
#    (d) is redone here with the reason on the first cancel; a third copy cancels with a non-operator identity.
#  - (e): close suggested `--discard`; tried here.  - (f2): the stuck run's state files are dumped.
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jresume g3 "${1:?label}"
M="$(ls kitty-specs | head -1)"; D="kitty-specs/$M"; NXN=70; W0="$WORK"
note "(f2 follow-up) run state of the run stuck after next --result failed at step discovery"
sh_ "f2 repo: state.json + run.events.jsonl" "cd '${W0}-f2' && cat .kittify/runtime/runs/*/state.json | cut -c1-900; echo; cut -c1-500 .kittify/runtime/runs/*/run.events.jsonl; git status --short | head"
note "(c') blocked with a reason on the first move"
clone_repo blocked2
sk "claim WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
sk "WP01 in_progress -> blocked with a note" -- agent tasks move-task WP01 --to blocked --mission "$M" --agent "$IMPL" --note "waiting on an operator decision"
sk "WP01 blocked -> for_review (skip the rest?)" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL"
sk "WP01 blocked -> in_progress" -- agent tasks move-task WP01 --to in_progress --mission "$M" --agent "$IMPL" --note "operator decided: continue"
snapshot 20-blocked2
back_repo
note "(d') WP01 approved; WP02 canceled with an OPERATOR identity and reason on the first move; then accept / consolidate / close"
clone_repo cancel1b
wp_deliver WP01 T001 greet.py 'def greet(name):\n    return f"Hello, {name}!"\n'
rm -rf "${W0}-stage-wp01-approved"; cp -a "$PWD" "${W0}-stage-wp01-approved"
sk "WP02 planned -> canceled, actor operator:human:olga, with reason" -- agent tasks move-task WP02 --to canceled --mission "$M" --agent "operator:human:olga" --note "Operator decision: CLI wrapper descoped, not needed"
snapshot 21-cancel1b-canceled
nx "next (query)" --mission "$M"
nx "next --result success" --agent "$IMPL" --mission "$M" --result success
sk "verdict FR-001 pass" -- agent mission acceptance-verdict --mission "$M" --criterion FR-001 --result pass --verification-method manual --actor "$REV" --evidence "greet.py reviewed"
sk "accept with FR-002 pending" -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason "fixture layout" --json
sk "verdict FR-002 deferred" -- agent mission acceptance-verdict --mission "$M" --criterion FR-002 --result deferred --reason "WP02 canceled by operator" --follow-up "operator-ruling-1" --actor "operator:human:olga"
contracts_none
sk "accept" -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason "fixture layout" --json
snapshot 22-cancel1b-after-accept
sk "consolidate" -- agent mission consolidate --mission "$M"
snapshot 23-cancel1b-after-consolidate
sk "review (post-merge)" -- review --mission "$M"
sk "mission-type close" -- mission-type close --mission "$M"
nx "next (query) at the end" --mission "$M"
sk "lifecycle at the end" -- agent status lifecycle --mission "$M" --json
sk "status board at the end" -- agent tasks status --mission "$M"
sh_ "meta.json, acceptance-matrix, files on main at the end" "git checkout -q main 2>&1; git branch -a; ls; cat kitty-specs/$M/meta.json; python3 -c \"import json;d=json.load(open('kitty-specs/$M/acceptance-matrix.json'));print(json.dumps(d)[:900])\""
snapshot 24-cancel1b-final
back_repo
note "(d'') same, but WP02 canceled by the IMPLEMENTER identity with a note (is 'operator-authored' judged on the asserted actor string?)"
rm -rf "${W0}-cancel1c"; cp -a "${W0}-stage-wp01-approved" "${W0}-cancel1c"; cd "${W0}-cancel1c"; note "experiment copy -> ${W0}-cancel1c"
sk "WP02 planned -> canceled, actor = implementer identity, with a note" -- agent tasks move-task WP02 --to canceled --mission "$M" --agent "$IMPL" --note "agent decided this is not needed"
sk "accept --diagnose" -- accept --mission "$M" --actor "$REV" --mode local --diagnose --json
sh_ "the cancel events in cancel1b vs cancel1c (verbatim)" "grep -h '\"to_lane\": \"canceled\"' '${W0}-cancel1b/kitty-specs/$M/status.events.jsonl' kitty-specs/$M/status.events.jsonl 2>/dev/null | cut -c1-900; cd '${W0}-cancel1b' && git show kitty/mission-$M:kitty-specs/$M/status.events.jsonl 2>/dev/null | grep '\"to_lane\": \"canceled\"' | cut -c1-900; git log --all --oneline | head -3"
back_repo
note "(e') all WPs canceled: the close command suggested --discard"
cd "${W0}-cancelall"; note "back in the cancelall copy"
sk "mission-type close --help" -- mission-type close --help
sk "mission-type close --discard" -- mission-type close --mission "$M" --discard
nx "next (query) after discard" --mission "$M"
sk "lifecycle after discard" -- agent status lifecycle --mission "$M" --json
sk "status board after discard" -- agent tasks status --mission "$M"
sk "archive create --help" -- archive create --help
sh_ "git state after discard" "git status --short | head; git branch -a; git log --oneline --all | head -6; (cat kitty-specs/$M/meta.json 2>/dev/null || git show kitty/mission-$M:kitty-specs/$M/meta.json 2>&1) | head -40; tail -n 3 kitty-specs/$M/status.events.jsonl 2>/dev/null | cut -c1-700"
snapshot 25-cancelall-after-discard
back_repo
jend
