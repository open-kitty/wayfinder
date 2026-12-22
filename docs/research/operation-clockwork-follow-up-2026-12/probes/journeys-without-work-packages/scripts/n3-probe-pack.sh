#!/usr/bin/env bash
# N3: Crossroads' probe pack crossroads-xdefs (unfamiliar definitions, lifecycles, asset-backed guards)
# served through the real provider (Charter rc.7), then driven by Core.
source "$(cd "$(dirname "$0")" && pwd)/lib-nw.sh"; jinit n3
PK="$NW/packs/xdefs-tar/crossroads-xdefs"
SRC=/home/user/wayfinder/docs/research/operation-crossroads-2026-12/probes/definitions/crossroads-xdefs.pack.tar.gz
note "A. the pack: Crossroads' crossroads-xdefs tarball, unmodified (extracted to $PK)"
sh_ "pack identity and contents" "sha256sum $SRC; cat $PK/pack.yaml; cd $PK && find . -type f | sort | grep -v '/steps/' ; ls missions/*/steps | head -40"
sh_ "pack-doctor 0.1.0-rc.7 (release asset; sha256 checked against the release SHA256SUMS)" "cd $NW && sha256sum --check --ignore-missing tools/SHA256SUMS 2>&1 | sed 's#^#tools/: #'; LC_ALL=C.UTF-8 java -jar tools/pack-doctor-0.1.0-rc.7.jar validate --pack packs/xdefs-tar/crossroads-xdefs --round-trip --full 2>&1 | grep -v 'Picked up'; echo pack-doctor-exit=\${PIPESTATUS[0]}"
note "B. registration in the LIVE shared service (127.0.0.1:18080)"
register_pack crossroads-xdefs "$SRC"
echo "live-registration: $REG_STATE" >> "$OUT/state/registration.txt"
if [ "$REG_STATE" != succeeded ]; then
  note "B2. live service did not register ($REG_STATE). Fallback: a second instance of the same released jar with registration on (own config root, port 18082). The shared instance is untouched."
  sh_ "start own Charter instance" "$NW/scripts/start-own-charter.sh"
  use_charter http://127.0.0.1:18082 "$NW/charter2.token"
  capi info-own GET /info
  capi offering-before GET /offering
  sh_ "offering before registration" "jq -c '[.packs[]|{packId,level,version}]' '$C_BODY'"
  register_pack crossroads-xdefs "$SRC"
  echo "own-instance-registration: $REG_STATE" >> "$OUT/state/registration.txt"
fi
note "C. what Charter holds of the pack"
capi pack GET /packs/crossroads-xdefs
capi pack-artifacts GET /packs/crossroads-xdefs/artifacts
sh_ "pack artifacts by kind" "jq -r '.items[] | \"\(.kind) \(.id // .artifactId)\"' '$C_BODY' | sort | uniq -c | awk '{print}' | head -80"
capi kinds GET /kinds
sh_ "kinds: lifecycle / guard / asset / mission_type rows" "jq -c '(.kinds // .items // .)[]? | select((.kind // .id // .name) as \$k | [\"lifecycle\",\"guard\",\"asset\",\"mission_type\",\"action\"] | index(\$k))' '$C_BODY' | cut -c1-600"
capi pack-lifecycle GET /packs/crossroads-xdefs/artifacts/lifecycle/research-inquiry
capi pack-guard GET /packs/crossroads-xdefs/artifacts/guard/opposed-review-recorded
note "D. activation nw-probe = built-in + crossroads-xdefs; select the mission types"
ACT=nw-probe
mk_activation "$ACT" '[{"packId":"built-in"},{"packId":"crossroads-xdefs"}]'
capi act-artifacts-all GET "/activations/$ACT/artifacts"
sh_ "activation artifacts from crossroads-xdefs, by kind/state/reason" "jq -r '.items[] | select(.packId==\"crossroads-xdefs\") | \"\(.kind) \(.artifactId) state=\(.state) reason=\(.reason)\"' '$C_BODY' | sort"
for k in lifecycle guard asset; do capi "act-artifacts-kind-$k" GET "/activations/$ACT/artifacts?kind=$k"; sh_ "activation artifacts kind=$k: count" "jq -c '{summary, n: (.items|length), ids: [.items[]|select(.packId==\"crossroads-xdefs\")|.artifactId]}' '$C_BODY' 2>&1 | cut -c1-600"; done
for mt in architectural-research retirement software-delivery; do select_art "$ACT" mission_type "$mt"; done
select_art "$ACT" lifecycle research-inquiry
select_art "$ACT" guard opposed-review-recorded
capi "activation-after-select" GET "/activations/$ACT"
sh_ "activation config after selections" "jq -c .config '$C_BODY'"
capi "effective-lifecycle" GET "/activations/$ACT/artifacts/lifecycle/research-inquiry"
capi "effective-guard" GET "/activations/$ACT/artifacts/guard/opposed-review-recorded"
for mt in architectural-research retirement; do
  capi "effective-mission-type-$mt" GET "/activations/$ACT/artifacts/mission_type/$mt"
  sh_ "effective Mission Type $mt: keys; any lifecycle/guard mention anywhere in the body?" "jq -c '{top: keys, missionType: (.missionType|keys), steps: [.missionType.steps[]|{id, keys: keys}]}' '$C_BODY'; echo; echo -n 'occurrences of lifecycle|guard|state in body: '; grep -o -i 'lifecycle\|guard\|research-inquiry\|liability' '$C_BODY' | sort | uniq -c | tr '\n' ' '; echo"
done
capi "effective-step-investigate" GET "/activations/$ACT/artifacts/mission_type/architectural-research/steps/investigate"
capi "context-investigate" GET "/activations/$ACT/mission-types/architectural-research/actions/investigate/context"

run_type() {  # run_type <mission-type> <repo-name>
  local MT="$1"; NEXT_N=0; PROBE_SRC=""; PROBE_PUB=""
  note "CORE: Mission of type $MT"
  newrepo "$2"
  sk "init project" -- init --ai claude --non-interactive
  connect "$ACT"
  sk "create $MT mission" -- agent mission create "probe-$MT" --mission-type "$MT" --json
  M="$(slug_of)"
  [ -n "$M" ] || { echo "$MT: create refused" >> "$OUT/state/drive-end.txt"; return 0; }
  sh_ "what create recorded" "find kitty-specs/$M -type f | sort; echo == provenance; cat kitty-specs/$M/mission-type/provenance.yaml; echo == recorded definition; cat kitty-specs/$M/mission-type/*.mission-type.yaml; echo == lifecycle/guard anywhere in the recorded Mission or .kittify?; grep -rIl -i 'lifecycle\|guard\|research-inquiry\|liability' kitty-specs/$M .kittify/charter 2>/dev/null | head; echo '(end of grep)'"
  sh_ "field-by-field: pack source definition vs what Core recorded" "python3 - '$PK/missions/$MT/$MT.mission-type.yaml' kitty-specs/$M/mission-type/$MT.mission-type.yaml <<'PY'
import sys,yaml,json
a=yaml.safe_load(open(sys.argv[1])); b=yaml.safe_load(open(sys.argv[2]))
def walk(x,y,p=''):
    if isinstance(x,dict) and isinstance(y,dict):
        for k in sorted(set(x)|set(y)):
            if k not in y: print('ONLY IN PACK   ',p+'/'+k,'=',json.dumps(x[k])[:120])
            elif k not in x: print('ONLY IN RECORD ',p+'/'+k,'=',json.dumps(y[k])[:120])
            else: walk(x[k],y[k],p+'/'+k)
    elif isinstance(x,list) and isinstance(y,list) and len(x)==len(y):
        for i,(u,v) in enumerate(zip(x,y)): walk(u,v,p+'[%d]'%i)
    elif x!=y: print('DIFFERENT      ',p,':',json.dumps(x)[:100],'->',json.dumps(y)[:100])
walk(a,b); print('top-level keys pack  :',sorted(a)); print('top-level keys record:',sorted(b))
PY"
  sh_ "PERFORMER (fixed text): spec.md, commit scaffold" "printf '# Spec\n\nFixture question for the $MT mission.\n' > kitty-specs/$M/spec.md; git add -A; git commit -qm 'spec: $MT'; git status --short | head"
  sk "next (query mode) at start" -- next --mission "$M" --json
  drive_next "$M" 20
  echo "$MT: DRIVE_END=$DRIVE_END" >> "$OUT/state/drive-end.txt"
  after_drive "$M"
  sh_ "frozen run template: any lifecycle/guard? step ids" "f=\$(ls .kittify/runtime/runs/*/mission_template_frozen.yaml | head -1); grep -n -i 'lifecycle\|guard' \$f | head; grep -n '^- id:\|^  - id:\|^    id:' \$f | head -20; echo; wc -l \$f"
  snapshot "end-$MT"
}
run_type architectural-research n3-archresearch
run_type retirement n3-retirement
jend
