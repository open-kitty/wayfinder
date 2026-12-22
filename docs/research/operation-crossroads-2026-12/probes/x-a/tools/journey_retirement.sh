#!/usr/bin/env bash
# X-A: the retirement journey: four steps through `next`, two liabilities through the
# `liability` lifecycle (one removed and shown absent after residue is found once; one retained).
# usage: journey_retirement.sh <spec-kitty binary> <project dir>
set -u
SK=$1; PROJ=$2
XA=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-a
M=$($XA/tools/setup_mission.sh "$SK" "$PROJ" retirement) || exit 1
cd "$PROJ"; D=kitty-specs/$M
show() { python3 -c "
import sys,json
t=sys.stdin.read()
try:
    d=json.loads(t[t.index('{'):])
    keys=('kind','mission_state','action','wp_id','reason','guard_failures','step_id','preview_step','result','error','old_lane','new_lane')
    print('   ', {k:d[k] for k in keys if d.get(k) not in (None, [], '')})
except Exception: print('    RAW', t.strip()[-600:])"; }
nxt() { echo "\$ next ${1:+--result $1}"; $SK next --agent claude --mission $M ${1:+--result $1} --json 2>&1 | show; }
mv() { echo "\$ move-task $1 --to $2"; $SK agent tasks move-task $1 --to $2 --mission $M --agent ${3:-claude} --json 2>&1 | show; }
echo "## mission $M ($($SK --version 2>&1 | tail -1))"
nxt success
echo "# step inventory: two liabilities"
mkdir -p $D/retirement/liabilities $D/code
printf 'absent-pattern: legacy_shim_call\nguarantee: output order, keep\n' > $D/retirement/liabilities/WP01.md
printf 'absent-pattern: old_flag\nguarantee: flag parsing, drop\n' > $D/retirement/liabilities/WP02.md
echo "x = legacy_shim_call()" > $D/code/a.py
echo "\$ finalize-tasks"; $SK agent mission finalize-tasks --mission $M --json 2>&1 | python3 -c "
import sys,json
t=sys.stdin.read().strip().splitlines()[-1]
try:
    d=json.loads(t); print('   ', {k:d[k] for k in ('result','error') if k in d} or 'ok')
except Exception: print('    RAW', t[-400:])"
git add -A >/dev/null; git commit -qm "inventory" >/dev/null
nxt success
echo "# step characterise-guarantees"
echo "# guarantees" > $D/retirement/guarantees.md
mv WP01 characterised; mv WP02 characterised
mv WP01 absent
nxt success
echo "# step remove: WP01 has a kept guarantee without a check; WP02 is retained on purpose"
mv WP01 removed
printf 'absent-pattern: legacy_shim_call\nguarantee: output order, keep, check=tests/test_order.py\n' > $D/retirement/liabilities/WP01.md
mv WP01 removed; mv WP02 retained
nxt success
echo "# step qualify-absence: residue is found once, then removed"
mv WP01 absent
mv WP01 characterised; mv WP01 removed
rm $D/code/a.py
mv WP01 absent
mv WP02 removed
echo "# absence report" > $D/retirement/absence-report.md
nxt success; nxt
echo "# record"
python3 - <<EOP
import json
for l in open("$D/status.events.jsonl"):
    d=json.loads(l)
    if 'to_lane' in d: print('   ', d['wp_id'], d['from_lane'], '->', d['to_lane'])
EOP
