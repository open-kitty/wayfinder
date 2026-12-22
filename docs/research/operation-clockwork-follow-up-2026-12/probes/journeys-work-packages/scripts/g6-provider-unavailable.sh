#!/usr/bin/env bash
# G6: provider unavailable mid-journey, on a governed software-dev mission.
# DEVIATION FROM THE BRIEF (deliberate): the shared Charter service process is NOT stopped. The CLI under test is pointed at this
# journey's own pass-through proxy (SPEC_KITTY_CHARTER_URL=http://127.0.0.1:<port>); "unavailable" is produced by stopping that
# proxy, so the CLI gets connection-refused at its configured Charter URL, exactly as with a stopped service, while the other
# trial runner's service stays up. A second mode makes the proxy answer 503 to everything.
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit g6 "${1:?label}"
W0="$WORK"
grab_prompt() { local p; p="$(printf '%s' "$LAST_OUT" | grep -o 'cat /[^ ]*\.md' | head -1 | cut -c5-)"; [ -n "$p" ] && [ -f "$p" ] && { mkdir -p "$OUT/prompts"; cp "$p" "$OUT/prompts/$1-$(basename "$p")"; { printf '# prompt file %s (%s lines); governance lines:\n' "$p" "$(wc -l < "$p")"; grep -n -i -m 8 'governance\|UNAVAILABLE\|Charter activation' "$p" | cut -c1-260 | sed 's/^/#   /'; } >> "$T"; }; }
stage() { rm -rf "${W0}-$1"; cp -a "$W0" "${W0}-$1"; note "stage copy saved: ${W0##*/}-$1"; }
use() { rm -rf "${W0}-$2"; cp -a "${W0}-$1" "${W0}-$2"; cd "${W0}-$2"; WORK="${W0}-$2"; note "experiment copy of stage $1 -> ${W0##*/}-$2"; }
to_report() { sh_ "switch the project to on_unavailable: report and commit" "sed -i 's/\"refuse\"/\"report\"/' .kittify/charter/charter-service.json && cat .kittify/charter/charter-service.json && git add -A && git commit -qm 'on_unavailable: report' && git log --oneline -1"; }
down() { proxy_stop; sleep 1; note "CHARTER UNAVAILABLE from here: proxy stopped, nothing listens on $SPEC_KITTY_CHARTER_URL"; sh_ "probe the configured Charter URL" "curl -s -m 3 -o /dev/null -w 'http=%{http_code} exit=%{exitcode}\n' -H \"Authorization: Bearer \$(cat $SPEC_KITTY_CHARTER_TOKEN_FILE)\" $SPEC_KITTY_CHARTER_URL/api/v1/info; echo curl_rc=\$?"; }
up() { python3 "$SCRIPTS/charter-proxy.py" "$PPORT" "$CHARTER_UPSTREAM" "$ACCESS" ${1:-} >/dev/null 2>&1 & PROXY_PID=$!; sleep 1; note "proxy started again on $PPORT ${1:+(FAIL MODE: answers $1 to every request)}"; sh_ "probe the configured Charter URL" "curl -s -m 5 -o /dev/null -w 'http=%{http_code}\n' -H \"Authorization: Bearer \$(cat $SPEC_KITTY_CHARTER_TOKEN_FILE)\" $SPEC_KITTY_CHARTER_URL/api/v1/info"; }

note "BUILD three stages with Charter available"
bootstrap_mission software-dev
stage s1-planned
nx "next --result success (issues implement WP01)" --agent "$IMPL" --mission "$M" --result success
sk "claim WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
printf 'def greet(name):\n    return f"Hello, {name}!"\n' > greet.py
sk "safe-commit" -- safe-commit greet.py -m "feat(WP01): greet" --to-branch "kitty/mission-$M"
sk "mark T001" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "WP01 -> for_review" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note Ready
stage s2-for-review
sk "review claim WP01" -- agent action review WP01 --agent "$REV" --mission "$M"
sk "approve WP01" -- agent tasks move-task WP01 --to approved --mission "$M" --agent "$REV" --note ok
wp_deliver WP02 T002 cli.py 'import sys\nfrom greet import greet\nprint(greet(sys.argv[1]))\n'
sk "verdict FR-001" -- agent mission acceptance-verdict --mission "$M" --criterion FR-001 --result pass --verification-method manual --actor "$REV" --evidence reviewed
sk "verdict FR-002" -- agent mission acceptance-verdict --mission "$M" --criterion FR-002 --result pass --verification-method manual --actor "$REV" --evidence reviewed
contracts_none
stage s3-approved
snapshot 01-stages-built

down
note "A1. on_unavailable: refuse, mission with WPs planned (stage s1)"
use s1-planned a1
nx "next (query)" --mission "$M"
nx "next --result success (advancing)" --agent "$IMPL" --mission "$M" --result success
lanes_now
nx "next --result success (advancing, again)" --agent "$IMPL" --mission "$M" --result success
sk "agent action implement WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
lanes_now
sk "agent tasks status" -- agent tasks status --mission "$M"
sk "move-task WP01 -> claimed" -- agent tasks move-task WP01 --to claimed --mission "$M" --agent "$IMPL"
sk "move-task WP01 -> in_progress" -- agent tasks move-task WP01 --to in_progress --mission "$M" --agent "$IMPL"
sk "charter context --action implement" -- charter context --action implement
sk "agent mission create (a second mission)" -- agent mission create second --mission-type software-dev --json
sk "orchestrator-api start-implementation WP01 (machine path)" -- orchestrator-api start-implementation --mission "$M" --wp WP01 --actor "$IMPL" --policy "$POLICY"
sk "doctor (bare)" -- doctor
sh_ "what the refused commands left behind" "git status --short; git log --oneline | head -6; tail -n 3 kitty-specs/$M/mission-events.jsonl 2>/dev/null | cut -c1-330"
snapshot 02-a1
note "A2. refuse, WP01 for_review (stage s2)"
use s2-for-review a2
nx "next --result success by the reviewer" --agent "$REV" --mission "$M" --result success
sk "agent action review WP01" -- agent action review WP01 --agent "$REV" --mission "$M"
lanes_now
sk "move-task WP01 -> in_review (plain lane move by the reviewer)" -- agent tasks move-task WP01 --to in_review --mission "$M" --agent "$REV"
sk "move-task WP01 -> approved" -- agent tasks move-task WP01 --to approved --mission "$M" --agent "$REV" --note ok
lanes_now
snapshot 03-a2
note "A3. refuse, all WPs approved + verdicts (stage s3)"
use s3-approved a3
nx "next --result success" --agent "$IMPL" --mission "$M" --result success
sk "accept" -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason "fixture layout" --json
sh_ "accept result in brief" "python3 -c \"import json;d=json.load(open('kitty-specs/$M/meta.json'));print({k:d.get(k) for k in ('accepted_at','accepted_by','acceptance_mode')})\"; git log --oneline | head -4"
sk "consolidate" -- agent mission consolidate --mission "$M"
sk "mission-type close" -- mission-type close --mission "$M"
nx "next (query) at the end" --mission "$M"
snapshot 04-a3

note "B. on_unavailable: report (transitional), Charter still unavailable"
use s1-planned b1; to_report
nx "next --result success (advancing) under report" --agent "$IMPL" --mission "$M" --result success
lanes_now
sk "agent action implement WP01 under report" -- agent action implement WP01 --agent "$IMPL" --mission "$M"; grab_prompt b1-implement
lanes_now
sk "agent mission create (a second mission) under report" -- agent mission create second --mission-type software-dev --json
snapshot 05-b1
use s2-for-review b2; to_report
nx "next --result success by the reviewer under report" --agent "$REV" --mission "$M" --result success
sk "agent action review WP01 under report" -- agent action review WP01 --agent "$REV" --mission "$M"; grab_prompt b2-review
lanes_now
snapshot 06-b2

note "C. Charter answers 503 to everything (proxy fail mode), on_unavailable: refuse"
up 503
use s1-planned c1
nx "next --result success with Charter answering 503" --agent "$IMPL" --mission "$M" --result success
sk "agent action implement WP01 with Charter answering 503" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
proxy_stop; sleep 1

note "D. Charter reachable again (proxy pass-through restarted); the commands refused in A1 are repeated in the same copy"
up
sh_ "the Charter service itself was never stopped: direct /api/v1/info" "curl -s -m 5 -H \"Authorization: Bearer \$(cat $SPEC_KITTY_CHARTER_TOKEN_FILE)\" http://$CHARTER_UPSTREAM/api/v1/info | cut -c1-90"
cd "${W0}-a1"; WORK="${W0}-a1"
nx "A1 copy: next --result success after recovery" --agent "$IMPL" --mission "$M" --result success
sk "A1 copy: agent action implement WP01 after recovery" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
lanes_now
snapshot 07-recovered
jend
