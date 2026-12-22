#!/usr/bin/env bash
# N1 (+N5 clone-travel): research Mission Type (foundation pack) served by the live Charter rc.7,
# driven by `next --result success`.  Usage: ./n1-research.sh
source "$(cd "$(dirname "$0")" && pwd)/lib-nw.sh"; jinit n1
ACT=nw-research; MT=research
note "A. Charter: activation $ACT over built-in, select mission_type $MT"
capi info GET /info
mk_activation "$ACT" '[{"packId":"built-in"}]'
capi "mission-types-on-offer" GET "/activations/$ACT/artifacts?kind=mission_type"
select_art "$ACT" mission_type "$MT"
capi "activation-after-select" GET "/activations/$ACT"
capi "effective-mission-type" GET "/activations/$ACT/artifacts/mission_type/$MT"
sh_ "keys and steps of the effective Mission Type Charter serves" "python3 - '$C_BODY' <<'PY'
import json,sys
d=json.load(open(sys.argv[1])); print('top-level keys:',sorted(d.keys()))
b=d.get('body') or d.get('artifact') or d
for k in ('body','artifact','content'):
    if isinstance(d.get(k),dict): print(k,'keys:',sorted(d[k].keys()))
def find_steps(o,p=''):
    if isinstance(o,dict):
        if 'steps' in o and isinstance(o['steps'],list):
            print('steps at',p or '/',':');
            for s in o['steps']: print('  ',s.get('id'),'| keys:',sorted(s.keys()))
            for k in o:
                if k!='steps': print('  sibling',k,'=',json.dumps(o[k])[:200])
            return
        for k,v in o.items(): find_steps(v,p+'/'+k)
find_steps(d)
PY"
note "B. project"
newrepo n1-research
sk "init project" -- init --ai claude --non-interactive
connect "$ACT"
sk "create research mission" -- agent mission create "study-$MT" --mission-type "$MT" --json
M="$(slug_of)"; echo "$M" > "$OUT/state/mission-slug.txt"
sh_ "what create recorded: definition copy + provenance" "find kitty-specs/$M -type f | sort; echo ==; cat kitty-specs/$M/mission-type/provenance.yaml; echo ==; cat kitty-specs/$M/mission-type/*.mission-type.yaml; echo == meta.json; cat kitty-specs/$M/meta.json"
sh_ "PERFORMER (fixed text): spec.md, commit scaffold" "printf '# Spec\n\nFixture question for the $MT mission.\n' > kitty-specs/$M/spec.md; git add -A; git commit -qm 'spec: $MT'; git status --short | head"
sk "next (query mode) at start" -- next --mission "$M" --json
snapshot 01-before-drive
note "C. drive (first leg: 5 calls), then N5 clone-travel check, then the rest"
drive_next "$M" 5
echo "$MT leg1: DRIVE_END=$DRIVE_END" >> "$OUT/state/drive-end.txt"
sh_ "commit everything tracked before cloning" "git add -A; git commit -qm 'mid-run state' 2>&1 | tail -1; git status --short --ignored | head -20"
sk "next (query) in the ORIGINAL repo mid-run" -- next --mission "$M" --json
snapshot 02-mid-run-original
ORIG="$WORK"
note "N5.a clone with the SAME HOME"
rm -rf "$NW/work/n1-clone-a"; sh_ "git clone to n1-clone-a" "git clone -q '$ORIG' '$NW/work/n1-clone-a' && cd '$NW/work/n1-clone-a' && git log --oneline | head -3 && ls -a .kittify && ls .kittify/runtime 2>&1"
cd "$NW/work/n1-clone-a"; git config user.email "journey@example.invalid"; git config user.name "Journey Runner"
sk "clone-a: next (query)" -- next --mission "$M" --json
sk "clone-a: status board" -- agent tasks status --mission "$M"
sk "clone-a: next --result success (what does an advancing call issue here?)" -- next --agent "$IMPL" --mission "$M" --result success --json
sh_ "clone-a: what that wrote" "git status --short --ignored | head -20; find .kittify/runtime -type f 2>/dev/null | sort"
WORK="$NW/work/n1-clone-a" snapshot 03-clone-a
note "N5.b clone with a DIFFERENT HOME (home-nw2)"
rm -rf "$NW/work/n1-clone-b"; sh_ "git clone to n1-clone-b" "git clone -q '$ORIG' '$NW/work/n1-clone-b' && cd '$NW/work/n1-clone-b' && git log --oneline | head -3"
cd "$NW/work/n1-clone-b"; git config user.email "journey@example.invalid"; git config user.name "Journey Runner"
OLDHOME="$HOME"; export HOME="$TR/home-nw2"
sk "clone-b (HOME=home-nw2): next (query)" -- next --mission "$M" --json
sk "clone-b (HOME=home-nw2): status board" -- agent tasks status --mission "$M"
sk "clone-b (HOME=home-nw2): next --result success" -- next --agent "$IMPL" --mission "$M" --result success --json
sh_ "clone-b: what that wrote" "git status --short --ignored | head -20; find .kittify/runtime -type f 2>/dev/null | sort; echo == HOME2; find $HOME -maxdepth 3 | head -30"
snapshot 04-clone-b
export HOME="$OLDHOME"
cd "$ORIG"; WORK="$ORIG"
note "D. back in the original: drive to the end"
drive_next "$M" 25
echo "$MT leg2: DRIVE_END=$DRIVE_END" >> "$OUT/state/drive-end.txt"
after_drive "$M"
snapshot 05-end
jend
