#!/usr/bin/env bash
# J6: interrupt mid-WP, start "a new session", derived-view regeneration, corrupted event log.
# Usage: [SK=...] ./j6-continuity-recovery.sh <label>
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j6 "${1:?label}"
bootstrap_mission software-dev
sk "claim WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
printf 'def greet(name):\n    return f"Hello, {name}!"\n' > greet.py
note "INTERRUPT: WP01 claimed, greet.py written but NOT committed. The 'agent' stops here."
snapshot 01-interrupted
make_pristine
note "NEW SESSION (fresh process, same repo). What does each surface say?"
sk "session-start orientation" -- session-start
sk "next (query)" -- next --mission "$M" --json
sk "next --result success from a new agent with the WP still claimed by the old one" -- next --agent "codex:gpt:other-agent" --mission "$M" --result success --json
sk "status board" -- agent tasks status --mission "$M"
sk "lifecycle" -- agent status lifecycle --mission "$M" --json
sk "agent status doctor" -- agent status doctor --mission "$M"
sk "doctor (bare)" -- doctor
sk "doctor workspaces" -- doctor workspaces
sk "doctor mission-state --audit" -- doctor mission-state --audit --mission "$M"
sk "doctor topology" -- doctor topology
sk "doctor coordination" -- doctor coordination --mission "$M"
sk "context list" -- context list
sk "context info" -- context info
sk "agent context resolve (implement WP01)" -- agent context resolve --action implement --mission "$M" --wp-id WP01 --agent "$IMPL" --json
sk "agent tasks list-tasks" -- agent tasks list-tasks --mission "$M"
sk "events tail (once)" -- events tail --mission "$M" --once
sk "reconcile (dossier vs snapshot)" -- reconcile --mission "$M"
sk "agent status validate" -- agent status validate --mission "$M"
run "git status shows the uncommitted work" -- git status --short
sk "SAME identity resumes: implement WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
sk "DIFFERENT identity takes over: implement WP01" -- agent action implement WP01 --agent "codex:gpt:other-agent" --mission "$M"
sk "DIFFERENT identity with --force" -- agent action implement WP01 --agent "codex:gpt:other-agent" --mission "$M" --force
snapshot 02-after-resume-attempts
note "Derived views: delete and regenerate from the record"
back_repo; clone_repo derived
sh_ "what derived/snapshot files exist" "find .kittify/derived kitty-specs -name 'status.json' -o -path '*derived*' -type f | sort; git ls-files | grep -E 'status.json|derived' "
sh_ "copy of derived views before deletion" "mkdir -p /tmp/j6-derived-before-\$\$ && cp -r .kittify/derived /tmp/j6-derived-before-\$\$/ 2>/dev/null; cp kitty-specs/$M/status.json /tmp/j6-derived-before-\$\$/committed-status.json; echo /tmp/j6-derived-before-\$\$"
BEF="$(ls -d /tmp/j6-derived-before-* | tail -1)"
sh_ "delete .kittify/derived and committed status.json" "rm -rf .kittify/derived kitty-specs/$M/status.json; git status --short"
sk "status board with views gone" -- agent tasks status --mission "$M"
sk "agent status validate with views gone" -- agent status validate --mission "$M"
sk "materialize" -- materialize --mission "$M" --json
sh_ "diff regenerated vs before (ignoring materialized_at)" "diff <(sed -E 's/\"materialized_at\": \"[^\"]*\"//' $BEF/derived/*/status.json) <(sed -E 's/\"materialized_at\": \"[^\"]*\"//' .kittify/derived/*/status.json) && echo SAME-derived; ls kitty-specs/$M/status.json 2>&1; git status --short"
back_repo
note "Corrupt the event log (in copies)"
clone_repo trunc
sh_ "truncate the last event line mid-JSON" "f=kitty-specs/$M/status.events.jsonl; wc -l \$f; python3 - \$f <<'PY'
import sys
p=sys.argv[1]; b=open(p,'rb').read()
cut=b.rstrip(b'\n').rfind(b'\n')+1
last=b[cut:]
open(p,'wb').write(b[:cut]+last[:len(last)//2])
PY
tail -c 200 \$f; echo; git status --short"
sk "status board with truncated last line" -- agent tasks status --mission "$M"
sk "status validate" -- agent status validate --mission "$M"
sk "materialize" -- materialize --mission "$M" --json
sk "next (query)" -- next --mission "$M" --json
sk "doctor mission-state --audit" -- doctor mission-state --audit --mission "$M"
sk "a status write on top of the truncated log (move-task blocked)" -- agent tasks move-task WP01 --to blocked --mission "$M" --agent "$IMPL" --note "after corruption"
sh_ "what the log looks like afterwards" "tail -c 600 kitty-specs/$M/status.events.jsonl; echo; python3 - kitty-specs/$M/status.events.jsonl <<'PY'
import sys,json
for i,l in enumerate(open(sys.argv[1])):
    try: json.loads(l)
    except Exception as e: print('line',i,'UNPARSEABLE',repr(l[:80]))
PY"
snapshot 03-truncated
run "recovery from git: checkout the committed log" -- git checkout -- "kitty-specs/$M/status.events.jsonl"
sk "status after git restore" -- agent tasks status --mission "$M"
back_repo; clone_repo garbage
sh_ "append a garbage line in the middle-of-file position (line 5 replaced)" "f=kitty-specs/$M/status.events.jsonl; python3 - \$f <<'PY'
import sys
p=sys.argv[1]; L=open(p).read().split('\n')
L[4]='{not json at all'
open(p,'w').write('\n'.join(L))
PY
git status --short"
sk "status board with garbage line" -- agent tasks status --mission "$M"
sk "status validate" -- agent status validate --mission "$M"
sk "materialize" -- materialize --mission "$M" --json
sk "next" -- next --mission "$M" --json
back_repo
jend
