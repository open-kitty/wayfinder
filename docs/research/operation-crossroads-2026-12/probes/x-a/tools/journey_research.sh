#!/usr/bin/env bash
# X-A: the architectural-research journey: the definition's four steps through `next`,
# two lines of inquiry through the research-inquiry lifecycle via `move-task`.
# usage: journey_research.sh <spec-kitty binary> <project dir>
set -u
SK=$1; PROJ=$2
XA=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-a
M=$($XA/tools/setup_research.sh "$SK" "$PROJ") || exit 1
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
nxt; nxt success
echo "# step frame-question: write the question, open two lines of inquiry"
mkdir -p $D/research/inquiries; echo "# Q" > $D/research/question.md; for n in 1 2; do echo "# line $n" > $D/research/inquiries/WP0$n.md; done
echo "\$ finalize-tasks"; $SK agent mission finalize-tasks --mission $M --json 2>&1 | python3 -c "
import sys,json
t=sys.stdin.read().strip().splitlines()[-1]
try:
    d=json.loads(t); print('   ', {k:d[k] for k in ('result','error') if k in d} or 'ok (no result key)')
except Exception: print('    RAW', t[-400:])"
git add -A >/dev/null; git commit -qm "framed" >/dev/null
nxt success
echo "# step investigate"
mv WP01 investigating; mv WP02 investigating
mv WP01 challenged
mkdir -p $D/research/evidence; echo "source: core-b1 status/wp_state.py" > $D/research/evidence/WP01.md; echo "source: wayfinder D8" > $D/research/evidence/WP02.md
mv WP01 challenged; mv WP02 challenged
nxt success
echo "# step challenge-findings: WP01 sent back once, then accepted; WP02 refuted"
mv WP01 accepted
mv WP01 investigating; mv WP01 challenged
mkdir -p $D/research/challenges/WP01 $D/research/challenges/WP02
echo "stance: opposed" > $D/research/challenges/WP01/r1.review.md; echo "stance: opposed" > $D/research/challenges/WP02/r1.review.md
mv WP01 accepted codex; mv WP02 rejected codex
mv WP01 investigating; mv WP02 planned; mv WP02 done
nxt success
echo "# step publish-findings"
mkdir -p $D/research/findings; echo "# findings" > $D/research/findings/README.md
nxt success; nxt
echo "# record: lane rows in status.events.jsonl"
python3 - <<EOP
import json
for l in open("$D/status.events.jsonl"):
    d=json.loads(l)
    if 'to_lane' in d:
        a=d['actor']; print('   ', d['wp_id'], d['from_lane'], '->', d['to_lane'], '| by', a if isinstance(a,str) else (a.get('tool') or a.get('id') or a))
EOP
echo "# snapshot"; python3 -c "
import json; d=json.load(open('$D/status.json')); print('    lanes', {k:v.get('lane') for k,v in d['work_packages'].items()}); print('    summary', d.get('summary'))" 2>&1 | tail -3
echo "# board"; $SK agent tasks status --mission $M 2>&1 | sed -n '/Kanban/,/Summary/p' | head -12
echo "# agent status validate"; $SK agent status validate --mission $M 2>&1 | tail -4
