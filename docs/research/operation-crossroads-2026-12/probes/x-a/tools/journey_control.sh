#!/usr/bin/env bash
# X-A: the control (software-delivery, no work-unit/ folder supplied): the first moves of two
# work packages. Run on B1 and on the changed copy; the two transcripts should not differ.
# usage: journey_control.sh <spec-kitty binary> <project dir>
set -u
SK=$1; PROJ=$2
XA=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-a
M=$($XA/tools/setup_mission.sh "$SK" "$PROJ" software-delivery) || exit 1
cd "$PROJ"; D=kitty-specs/$M
show() { python3 -c "
import sys,json,re
t=sys.stdin.read()
try:
    d=json.loads(t[t.index('{'):])
    keys=('kind','mission_state','action','wp_id','reason','guard_failures','step_id','preview_step','result','error','old_lane','new_lane')
    print('   ', re.sub(r'01[0-9A-Z]{6,24}', '<id>', str({k:d[k] for k in keys if d.get(k) not in (None, [], '')})))
except Exception: print('    RAW', re.sub(r'01[0-9A-Z]{6,24}', '<id>', t.strip()[-500:]))"; }
nxt() { echo "\$ next ${1:+--result $1}"; $SK next --agent claude --mission $M ${1:+--result $1} --json 2>&1 | show; }
mv() { echo "\$ move-task $1 --to $2 ${4:-}"; $SK agent tasks move-task $1 --to $2 --mission $M --agent ${3:-claude} --json ${4:-} 2>&1 | show; }
nxt
echo "\$ finalize-tasks"; $SK agent mission finalize-tasks --mission $M --json 2>&1 | python3 -c "
import sys,json
t=sys.stdin.read().strip().splitlines()[-1]
try:
    d=json.loads(t); print('   ', {k:d[k] for k in ('result','error') if k in d} or 'ok')
except Exception: print('    RAW', t[-300:])"
git add -A >/dev/null; git commit -qm "finalized" >/dev/null
nxt
mv WP01 investigating
mv WP01 in_progress
mv WP01 claimed; mv WP01 in_progress
mv WP01 for_review
mv WP01 approved
mv WP02 claimed codex
mv WP02 in_progress claude
mv WP02 canceled codex
nxt
python3 - <<EOP
import json
for l in open("$D/status.events.jsonl"):
    d=json.loads(l)
    if 'to_lane' in d: print('   ', d['wp_id'], d['from_lane'], '->', d['to_lane'])
EOP
