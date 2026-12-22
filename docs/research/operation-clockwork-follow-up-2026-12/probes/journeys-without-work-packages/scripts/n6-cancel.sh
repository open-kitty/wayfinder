#!/usr/bin/env bash
# N6: cancellation / abandonment of a Mission without work packages (research, live Charter activation nw-research).
source "$(cd "$(dirname "$0")" && pwd)/lib-nw.sh"; jinit n6
ACT=nw-research; MT=research
capi "activation-nw-research (made by n1)" GET "/activations/$ACT"
note "0. the command surface"
for h in "mission --help" "mission close --help" "mission reopen --help" "agent mission --help" "next --help" "archive --help" "archive create --help" "agent status emit --help"; do sk "help: $h" -- $h; done
start_mission() {  # start_mission <repo>: create a research Mission and issue two steps
  NEXT_N=0; newrepo "$1"
  sk "init project" -- init --ai claude --non-interactive
  connect "$ACT"
  sk "create research mission" -- agent mission create "drop-$MT" --mission-type "$MT" --json
  M="$(slug_of)"
  sh_ "PERFORMER (fixed text): spec.md, commit" "printf '# Spec\n\nFixture question.\n' > kitty-specs/$M/spec.md; git add -A; git commit -qm 'spec'"
  drive_next "$M" 2
  sh_ "commit" "git add -A; git commit -qm 'mid-run' 2>&1 | tail -1"
}
show_state() { sh_ "state: $1" "echo == mission-events tail; tail -3 kitty-specs/$M/mission-events.jsonl | cut -c1-400; echo == status.events.jsonl event types; python3 -c 'import json,sys
for l in open(sys.argv[1]):
    d=json.loads(l); print(\" \", d.get(\"event_type\") or d.get(\"kind\") or sorted(d)[:6])' kitty-specs/$M/status.events.jsonl; echo == run state.json; cat .kittify/runtime/runs/*/state.json 2>/dev/null | head -c 1500; echo; echo == run.events tail; tail -4 .kittify/runtime/runs/*/run.events.jsonl 2>/dev/null | cut -c1-330; echo == git; git status --short | head; git branch -a; git for-each-ref refs/spec-kitty 2>/dev/null"; }
note "A. next --result failed / blocked"
start_mission n6-result
show_state "before"
sk "next --result failed" -- next --agent "$IMPL" --mission "$M" --result failed --json
show_state "after --result failed"
sk "next (query) after failed" -- next --mission "$M" --json
sk "next --result blocked" -- next --agent "$IMPL" --mission "$M" --result blocked --json
show_state "after --result blocked"
sk "next (query) after blocked" -- next --mission "$M" --json
sk "next --result success after failed+blocked (does the run go on?)" -- next --agent "$IMPL" --mission "$M" --result success --json
sk "lifecycle" -- agent status lifecycle --mission "$M" --json
snapshot A-result-values
note "B. mission close, with and without --discard; archive"
start_mission n6-close
show_state "before"
sk "mission close (no --discard)" -- mission close --mission "$M" --json
sk "archive create (mid-flight)" -- archive create --mission "$M"
sk "mission close --discard --force" -- mission close --mission "$M" --discard --force --json
show_state "after close --discard --force"
sh_ "what is left of the Mission" "git status --short | head; git log --oneline -3; ls kitty-specs/ 2>&1; ls kitty-specs/$M 2>&1 | head -20; cat kitty-specs/$M/meta.json 2>&1 | head -40"
sk "next (query) after discard" -- next --mission "$M" --json
sk "next --result success after discard" -- next --agent "$IMPL" --mission "$M" --result success --json
sk "lifecycle after discard" -- agent status lifecycle --mission "$M" --json
sk "archive create after discard" -- archive create --mission "$M"
sk "archive list" -- archive list
sk "mission reopen after discard" -- mission reopen --mission "$M"
snapshot B-close
jend
